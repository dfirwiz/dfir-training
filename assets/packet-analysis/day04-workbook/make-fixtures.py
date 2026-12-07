#!/usr/bin/env python3
"""Build the three offline training fixtures using only Python and OpenSSL."""

import argparse
from contextlib import contextmanager
from ipaddress import IPv4Address
import os
from pathlib import Path
import ssl
import struct
import subprocess
import tempfile


CLIENT = '192.0.2.10'
OTHER_CLIENT = '192.0.2.11'
RESOLVER = '192.0.2.53'
SERVER = '198.51.100.60'
TLS_HOST = 'status.example.test'
EPOCH = 1796601600
CLIENT_MAC = bytes.fromhex('020000000010')
SERVER_MAC = bytes.fromhex('020000000060')


def checksum(data):
    if len(data) % 2:
        data += b'\0'
    value = sum(struct.unpack(f'!{len(data) // 2}H', data))
    while value >> 16:
        value = (value & 0xFFFF) + (value >> 16)
    return (~value) & 0xFFFF


class Capture:
    def __init__(self, file):
        self.file = file
        self.packet_id = 0
        file.write(struct.pack('<IHHIIII', 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))

    def write(self, at, source, destination, protocol, segment, checksum_offset):
        source_ip = IPv4Address(source).packed
        destination_ip = IPv4Address(destination).packed
        addresses = source_ip + destination_ip
        pseudo_header = addresses + struct.pack('!BBH', 0, protocol, len(segment))
        value = checksum(pseudo_header + segment)
        if protocol == 17 and value == 0:
            value = 0xFFFF
        segment = bytearray(segment)
        struct.pack_into('!H', segment, checksum_offset, value)

        self.packet_id += 1
        header = bytearray(struct.pack(
            '!BBHHHBBH4s4s', 0x45, 0, 20 + len(segment), self.packet_id,
            0x4000, 64, protocol, 0, source_ip, destination_ip,
        ))
        struct.pack_into('!H', header, 10, checksum(header))
        reverse = source_ip[:3] == IPv4Address(SERVER).packed[:3] or source == RESOLVER
        ethernet = (CLIENT_MAC + SERVER_MAC if reverse else SERVER_MAC + CLIENT_MAC) + b'\x08\x00'
        frame = ethernet + header + segment
        seconds, microseconds = divmod(round(at * 1_000_000), 1_000_000)
        self.file.write(struct.pack('<IIII', EPOCH + seconds, microseconds, len(frame), len(frame)))
        self.file.write(frame)

    def udp(self, at, source, destination, sport, dport, data):
        segment = struct.pack('!HHHH', sport, dport, 8 + len(data), 0) + data
        self.write(at, source, destination, 17, segment, 6)


@contextmanager
def new_capture(path):
    with path.open('xb') as file:
        yield Capture(file)


class Connection:
    def __init__(self, capture, at, client, server, sport, dport):
        self.capture = capture
        self.addresses = [client, server]
        self.ports = [sport, dport]
        self.sequence = [100_000 + sport, 300_000 + dport]
        self.packet(at, 0, 0x02)
        self.packet(at + .001, 1, 0x12)
        self.packet(at + .002, 0, 0x10)

    def packet(self, at, side, flags, data=b''):
        peer = 1 - side
        ack = self.sequence[peer] if flags & 0x10 else 0
        header = struct.pack('!HHIIBBHHH', self.ports[side], self.ports[peer],
                             self.sequence[side], ack, 0x50, flags, 32768, 0, 0)
        self.capture.write(at, self.addresses[side], self.addresses[peer], 6, header + data, 16)
        self.sequence[side] += len(data) + int(bool(flags & 0x02)) + int(bool(flags & 0x01))

    def data(self, at, side, data):
        for index in range(0, len(data), 1200):
            moment = at + index / 1200 * .002
            self.packet(moment, side, 0x18, data[index:index + 1200])
            self.packet(moment + .001, 1 - side, 0x10)

    def close(self, at):
        self.packet(at, 0, 0x11)
        self.packet(at + .001, 1, 0x11)
        self.packet(at + .002, 0, 0x10)


def dns_exchange(capture, at, client, port, name, address=None, ttl=4):
    query_id = port - 54000
    labels = b''.join(bytes([len(part)]) + part for part in name.encode('ascii').split(b'.'))
    question = labels + b'\0' + struct.pack('!HH', 1, 1)
    query = struct.pack('!6H', query_id, 0x0100, 1, 0, 0, 0) + question
    capture.udp(at, client, RESOLVER, port, 53, query)
    if address is None:
        reply = struct.pack('!6H', query_id, 0x8183, 1, 0, 0, 0) + question
    else:
        answer = b'\xc0\x0c' + struct.pack('!HHIH', 1, 1, ttl, 4) + IPv4Address(address).packed
        reply = struct.pack('!6H', query_id, 0x8180, 1, 1, 0, 0) + question + answer
    capture.udp(at + .020, RESOLVER, client, 53, port, reply)


def make_dns(directory):
    def connect(capture, at, client, last_octet, sport):
        flow = Connection(capture, at, client, f'198.51.100.{last_octet}', sport, 443)
        flow.close(at + .010)

    with new_capture(directory / 'dns-before-connection.pcap') as capture:
        connect(capture, 0, CLIENT, 70, 53001)
        dns_exchange(capture, 1, CLIENT, 54001, 'report.example.test', '198.51.100.80')
        connect(capture, 2, CLIENT, 80, 53002)
        connect(capture, 3, OTHER_CLIENT, 80, 53003)
        connect(capture, 6, CLIENT, 80, 53004)
        connect(capture, 7, CLIENT, 81, 53005)
        dns_exchange(capture, 8, CLIENT, 54002, 'ready.example.test', '198.51.100.81')
        connect(capture, 9, CLIENT, 81, 53006)
        dns_exchange(capture, 10, CLIENT, 54003, 'absent.example.test')
        connect(capture, 11, CLIENT, 82, 53007)


def make_threshold(directory):
    with new_capture(directory / 'connection-threshold.pcap') as capture:
        upload = Connection(capture, 0, CLIENT, SERVER, 53011, 9000)
        for at in (1, 2, 3):
            upload.data(at, 0, b'C' * 500)
        upload.close(8)
        short = Connection(capture, 10, CLIENT, SERVER, 53012, 9000)
        short.data(11, 0, b'S' * 400)
        short.close(14)
        download = Connection(capture, 16, CLIENT, SERVER, 53013, 9000)
        for at in (17, 18, 19):
            download.data(at, 1, b'R' * 500)
        download.close(23)


def h2_frame(kind, flags, stream, payload=b''):
    return len(payload).to_bytes(3, 'big') + bytes([kind, flags]) + struct.pack('!I', stream) + payload


def make_tls(directory):
    pcap = directory / 'tls-http2.pcap'
    secrets = directory / 'tls-session-local.keys'
    if pcap.exists() or secrets.exists():
        raise FileExistsError('Choose a fresh directory for each TLS session')

    with tempfile.TemporaryDirectory(prefix='day4-local-cert-') as tmp:
        cert = Path(tmp) / 'cert.pem'
        private_key = Path(tmp) / 'private.pem'
        subprocess.run(['openssl', 'req', '-x509', '-newkey', 'ec',
                        '-pkeyopt', 'ec_paramgen_curve:prime256v1', '-nodes',
                        '-subj', f'/CN={TLS_HOST}', '-addext', f'subjectAltName=DNS:{TLS_HOST}',
                        '-days', '1', '-out', str(cert), '-keyout', str(private_key)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

        client_ctx = ssl.create_default_context(cafile=str(cert))
        server_ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        server_ctx.load_cert_chain(str(cert), str(private_key))
        server_ctx.num_tickets = 0
        for ctx in (client_ctx, server_ctx):
            ctx.minimum_version = ssl.TLSVersion.TLSv1_3
            ctx.set_alpn_protocols(['h2'])
        # Create a private key log before OpenSSL appends the synthetic session data.
        with open(secrets, 'x', opener=lambda name, flags: os.open(name, flags, 0o600)):
            pass
        client_ctx.keylog_filename = str(secrets)

        incoming = [ssl.MemoryBIO(), ssl.MemoryBIO()]
        outgoing = [ssl.MemoryBIO(), ssl.MemoryBIO()]
        peers = [client_ctx.wrap_bio(incoming[0], outgoing[0], server_hostname=TLS_HOST),
                 server_ctx.wrap_bio(incoming[1], outgoing[1], server_side=True)]

        with new_capture(pcap) as capture:
            connection = Connection(capture, 0, CLIENT, SERVER, 53021, 443)
            clock = .010

            def deliver(side):
                nonlocal clock
                data = outgoing[side].read()
                if data:
                    connection.data(clock, side, data)
                    incoming[1 - side].write(data)
                    clock += .010 + len(data) / 1200 * .002

            completed = [False, False]
            for _ in range(12):
                for side, peer in enumerate(peers):
                    try:
                        peer.do_handshake()
                        completed[side] = True
                    except ssl.SSLWantReadError:
                        pass
                    deliver(side)
                if all(completed):
                    break
            if not all(completed) or any(peer.selected_alpn_protocol() != 'h2' for peer in peers):
                raise RuntimeError('The synthetic HTTP/2 handshake did not complete')

            def send(side, plain):
                peers[side].write(plain)
                deliver(side)
                if peers[1 - side].read(4096) != plain:
                    raise RuntimeError('The synthetic TLS exchange was incomplete')

            settings = h2_frame(4, 0, 0)
            settings_ack = h2_frame(4, 1, 0)
            send(0, b'PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n' + settings)
            send(1, settings + settings_ack)
            send(0, settings_ack)
            # HPACK static entries: GET (2), https (7), authority (1), path (4).
            name = TLS_HOST.encode()
            route = b'/status'
            headers = b'\x82\x87\x01' + bytes([len(name)]) + name + b'\x04' + bytes([len(route)]) + route
            send(0, h2_frame(1, 0x05, 1, headers))
            # HPACK static status 200 (8), then the response DATA with END_STREAM.
            send(1, h2_frame(1, 0x04, 1, b'\x88') + h2_frame(0, 0x01, 1, b'LAB OK\n'))
            connection.close(clock)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fixture', choices=['dns', 'threshold', 'tls'])
    parser.add_argument('output_directory', type=Path)
    args = parser.parse_args()
    args.output_directory.mkdir(parents=True, exist_ok=True)
    builders = {'dns': make_dns, 'threshold': make_threshold, 'tls': make_tls}
    builders[args.fixture](args.output_directory)


if __name__ == '__main__':
    main()
