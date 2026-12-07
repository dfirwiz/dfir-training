@load base/frameworks/notice
@load base/protocols/conn/thresholds

module TrainingVolume;

export {
    redef enum Log::ID += { LOG };
    redef enum Notice::Type += { Training_IP_Volume };
    const threshold_ip_bytes = 1200 &redef;

    type Observation: record {
        ts: time &log;
        uid: string &log;
        client_port: port &log;
        kind: string &log;
        direction: string &log &optional;
        threshold: count &log &optional;
        ip_bytes_at_event: count &log &optional;
    };
}

function is_training_flow(c: connection): bool
    {
    return c$id$orig_h == 192.0.2.10 && c$id$resp_h == 198.51.100.60 &&
           c$id$resp_p == 9000/tcp;
    }

event zeek_init()
    {
    Log::create_stream(LOG, [$columns=Observation, $path="volume_timeline"]);
    }

event new_connection(c: connection)
    {
    if ( ! is_training_flow(c) )
        return;

    ConnThreshold::set_bytes_threshold(c, threshold_ip_bytes, T);
    ConnThreshold::set_bytes_threshold(c, threshold_ip_bytes, F);
    }

event ConnThreshold::bytes_threshold_crossed(c: connection, threshold: count, is_orig: bool)
    {
    if ( ! is_training_flow(c) || threshold != threshold_ip_bytes )
        return;

    local direction = "resp";
    local amount = c$resp$num_bytes_ip;
    if ( is_orig )
        {
        direction = "orig";
        amount = c$orig$num_bytes_ip;
        }

    Log::write(LOG, [$ts=network_time(), $uid=c$uid, $client_port=c$id$orig_p,
                    $kind="threshold", $direction=direction, $threshold=threshold,
                    $ip_bytes_at_event=amount]);
    NOTICE([$note=Training_IP_Volume, $conn=c,
            $msg=fmt("Lab IP byte threshold %d crossed (%s)", threshold, direction),
            $identifier=cat(c$uid, "-", direction)]);
    }

event connection_finished(c: connection)
    {
    if ( ! is_training_flow(c) )
        return;

    Log::write(LOG, [$ts=network_time(), $uid=c$uid, $client_port=c$id$orig_p,
                    $kind="finished"]);
    }
