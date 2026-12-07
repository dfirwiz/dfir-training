@load base/protocols/conn
@load base/protocols/dns

module TrainingDNS;

export {
    redef enum Log::ID += { LOG };
    const protected_net = 192.0.2.0/24 &redef;
    const example_remote_net = 198.51.100.0/24 &redef;
    const trusted_resolver = 192.0.2.53 &redef;
    const max_observation_age = 10min &redef;

    type Observation: record {
        ts: time &log;
        uid: string &log;
        client: addr &log;
        remote: addr &log;
        client_port: port &log;
        result: string &log;
        seen_at: time &log &optional;
        valid_until: time &log &optional;
    };
}

type Answer: record {
    seen_at: time;
    valid_until: time;
};

global requests: table[string, count] of count &write_expire=30secs;
global answers: table[addr, addr] of Answer &write_expire=15min;

event zeek_init()
    {
    Log::create_stream(LOG, [$columns=Observation, $path="dns_before_connection"]);
    }

event dns_request(c: connection, msg: dns_msg, query: string, qtype: count, qclass: count)
    {
    if ( c$id$orig_h !in protected_net || c$id$resp_h != trusted_resolver ||
         c$id$resp_p != 53/udp || msg$QR || qclass != 1 ||
         (qtype != 1 && qtype != 28) )
        return;

    requests[c$uid, msg$id] = qtype;
    }

function remember(c: connection, msg: dns_msg, ans: dns_answer, address: addr)
    {
    if ( ! msg$QR || msg$TC || msg$rcode != 0 || ans$answer_type != DNS_ANS ||
         ans$qclass != 1 || [c$uid, msg$id] !in requests ||
         requests[c$uid, msg$id] != ans$qtype )
        return;

    local ttl = ans$TTL;
    if ( ttl > max_observation_age )
        ttl = max_observation_age;

    local now = network_time();
    answers[c$id$orig_h, address] = [$seen_at=now, $valid_until=now+ttl];
    }

event dns_A_reply(c: connection, msg: dns_msg, ans: dns_answer, address: addr)
    {
    remember(c, msg, ans, address);
    }

event dns_AAAA_reply(c: connection, msg: dns_msg, ans: dns_answer, address: addr)
    {
    remember(c, msg, ans, address);
    }

event new_connection(c: connection)
    {
    if ( c$id$orig_h !in protected_net || c$id$resp_h !in example_remote_net ||
         c$id$resp_p != 443/tcp )
        return;

    local row: Observation = [$ts=network_time(), $uid=c$uid,
                              $client=c$id$orig_h, $remote=c$id$resp_h,
                              $client_port=c$id$orig_p, $result="no_prior_answer"];
    if ( [row$client, row$remote] in answers )
        {
        local old = answers[row$client, row$remote];
        row$seen_at = old$seen_at;
        row$valid_until = old$valid_until;
        if ( row$ts < old$valid_until )
            row$result = "answer_in_window";
        else
            row$result = "answer_expired";
        }

    Log::write(LOG, row);
    }
