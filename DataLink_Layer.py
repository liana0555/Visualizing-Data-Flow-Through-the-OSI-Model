import base64
import uuid


def print_student_info():
    print("Name: Liana")
    print("Matriculation Number: 43583189")
    print("Project Title: Visualizing Data Flow Through the OSI Model")
    print("Subject: IT Platform")
    print("Task: Mini project")
    print("-" * 60)


def application_layer(message: str) -> str:
    print("\n=== Application ===")

    request_line = "POST"
    headers = {
        "Host": "example.com",
        "User-Agent": "OSI-Visualizer1",
        "Content-Type": "text; charset=utf-8",
        "Content-Length": str(len(message))
    }

    headers_text = "\n".join(f"{k}: {v}" for k, v in headers.items())
    data = f"{request_line}\n{headers_text}\n\n{message}"

    print("Request ready")
    return data


def presentation_layer(data: str) -> str:
    print("\n=== Presentation ===")
    encoded = base64.b64encode(data.encode("utf-8")).decode("ascii")
    print("Encoded")
    return encoded


def session_layer(data: str) -> str:
    print("\n=== Session ===")
    sid = str(uuid.uuid4())
    out = f"SESSION_ID={sid}\n{data}"
    print("Session set")
    return out


def transport_layer(data: str, port: int = 5000, chunk_size: int = 10):
    print("\n=== Transport ===")

    segments = []
    for i in range(0, len(data), chunk_size):
        chunk = data[i:i + chunk_size]
        seg_no = i // chunk_size + 1
        checksum = sum(ord(c) for c in chunk)
        segments.append({
            "segment_no": seg_no,
            "port": port,
            "checksum": checksum,
            "data": chunk
        })

    print(f"Segments: {len(segments)}")
    return segments


def network_layer(segments, src_ip: str = "192.168.1.10", dst_ip: str = "192.168.1.20"):
    print("\n=== Network ===")

    packets = []
    for seg in segments:
        packets.append({
            "src_ip": src_ip,
            "dst_ip": dst_ip,
            "segment": seg
        })

    print(f"Packets: {len(packets)}")
    return packets


def data_link_layer(packets, src_mac: str = "AA:BB:CC:DD:EE:01", dst_mac: str = "AA:BB:CC:DD:EE:02"):
    print("\n=== Data Link ===")

    frames = []
    for p in packets:
        frames.append({
            "src_mac": src_mac,
            "dst_mac": dst_mac,
            "packet": p
        })

    print(f"Frames: {len(frames)}")
    return frames


def physical_layer(frames):
    print("\n=== Physical ===")

    bit_streams = []
    for f in frames:
        s = f["packet"]["segment"]
        raw = (
            f"{f['src_mac']}|{f['dst_mac']}|"
            f"{f['packet']['src_ip']}|{f['packet']['dst_ip']}|"
            f"{s['port']}|{s['checksum']}|{s['data']}"
        )
        bits = "".join(f"{b:08b}" for b in raw.encode("utf-8"))
        bit_streams.append(bits)

    print(f"Bit streams: {len(bit_streams)}")
    return bit_streams


def main():
    print_student_info()
    message = input("Enter your message: ")

    app = application_layer(message)
    pres = presentation_layer(app)
    sess = session_layer(pres)
    segs = transport_layer(sess)
    pkts = network_layer(segs)
    frms = data_link_layer(pkts)
    physical_layer(frms)


if __name__ == "__main__":
    main()
