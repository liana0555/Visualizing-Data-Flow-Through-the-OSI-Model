import base64
import uuid
import json


def print_student_info():
    print("Name: Liana")
    print("Matriculation Number: 43583189")
    print("Project Title: Visualizing Data Flow Through the OSI Model")
    print("Subject: IT Platform")
    print("Task: Mini project")
    print("-" * 60)


# ====== OSI layers: forward (encapsulation) ======

def application_layer(message: str) -> str:
    print("\n=== Application Layer ===")
    data = f"POST\n{message}"   
    print("OK")
    print("=" * 60)
    return data


def presentation_layer(data: str) -> str:
    print("\n=== Presentation Layer ===")
    b64_text = base64.b64encode(data.encode("utf-8")).decode("ascii")
    print("Encoded")
    print("=" * 60)
    return b64_text


def session_layer(data: str) -> str:
    print("\n=== Session Layer ===")
    sid = str(uuid.uuid4())
    out = f"SESSION_ID={sid}\n{data}"
    print("Session OK")
    print("=" * 60)
    return out


def transport_layer(data: str, port: int = 5000, chunk_size: int = 10):
    print("\n=== Transport Layer ===")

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
    print("=" * 60)
    return segments


def network_layer(segments, src_ip: str = "192.168.1.10", dst_ip: str = "192.168.1.20"):
    print("\n=== Network Layer ===")

    packets = []
    for s in segments:
        packets.append({
            "src_ip": src_ip,
            "dst_ip": dst_ip,
            "segment": s
        })

    print(f"Packets: {len(packets)}")
    print("=" * 60)
    return packets


def data_link_layer(packets, src_mac: str = "AA:BB:CC:DD:EE:01", dst_mac: str = "AA:BB:CC:DD:EE:02"):
    print("\n=== Data Link Layer ===")

    frames = []
    for p in packets:
        frames.append({
            "src_mac": src_mac,
            "dst_mac": dst_mac,
            "packet": p
        })

    print(f"Frames: {len(frames)}")
    print("=" * 60)
    return frames


def physical_layer(frames) -> str:
    print("\n=== Physical Layer ===")

    json_text = json.dumps(frames, ensure_ascii=False, separators=(",", ":"))
    b64_payload = base64.b64encode(json_text.encode("utf-8")).decode("ascii")
    bit_stream = "".join(format(b, "08b") for b in b64_payload.encode("ascii"))

    print(f"Bits: {len(bit_stream)}")
    print("=" * 60)
    return bit_stream


# ====== OSI layers: backward (decapsulation) ======

def bits_to_bytes(bit_stream: str) -> bytes:
    if len(bit_stream) % 8 != 0:
        raise ValueError("Bad bit stream")
    return bytes(int(bit_stream[i:i + 8], 2) for i in range(0, len(bit_stream), 8))


def physical_to_data_link(binary_stream: str):
    print("\n=== Physical -> Data Link ===")

    b64_text = bits_to_bytes(binary_stream).decode("ascii")
    json_text = base64.b64decode(b64_text.encode("ascii")).decode("utf-8")
    frames = json.loads(json_text)

    print(f"Frames recovered: {len(frames)}")
    print("=" * 60)
    return frames


def data_link_to_network(frames):
    print("\n=== Data Link -> Network ===")
    packets = [f["packet"] for f in frames]
    print(f"Packets recovered: {len(packets)}")
    print("=" * 60)
    return packets


def network_to_transport(packets):
    print("\n=== Network -> Transport ===")
    segments = [p["segment"] for p in packets]
    print(f"Segments recovered: {len(segments)}")
    print("=" * 60)
    return segments


def transport_to_session(segments) -> str:
    print("\n=== Transport -> Session ===")

    for s in segments:
        if sum(ord(c) for c in s["data"]) != s["checksum"]:
            raise ValueError("Checksum error")

    segments.sort(key=lambda s: s["segment_no"])
    session_message = "".join(s["data"] for s in segments)

    print("Checksum OK")
    print("=" * 60)
    return session_message


def session_to_presentation(data: str) -> str:
    print("\n=== Session -> Presentation ===")

    header, b64_text = data.split("\n", 1)
    if not header.startswith("SESSION_ID="):
        raise ValueError("Bad session header")

    print("Session OK")
    print("=" * 60)
    return b64_text


def presentation_to_application(data: str) -> str:
    print("\n=== Presentation -> Application ===")
    app_text = base64.b64decode(data.encode("ascii")).decode("utf-8")
    print("Decoded")
    print("=" * 60)
    return app_text


def extract_message(app_data: str) -> str:
    print("\n=== Final Message ===")
    if "\n" not in app_data:
        raise ValueError("Bad app data")
    _, msg = app_data.split("\n", 1)
    print(msg)
    print("=" * 60)
    return msg


def main():
    print_student_info()
    message = input("Enter your message: ")
    print("Original message (Application input):", message)

    # ---------- Encapsulation ----------
    app = application_layer(message)
    pres = presentation_layer(app)
    sess = session_layer(pres)
    segs = transport_layer(sess)
    pkts = network_layer(segs)
    frms = data_link_layer(pkts)
    bits = physical_layer(frms)

    # ---------- Decapsulation ----------
    frms2 = physical_to_data_link(bits)
    pkts2 = data_link_to_network(frms2)
    segs2 = network_to_transport(pkts2)
    sess2 = transport_to_session(segs2)
    pres2 = session_to_presentation(sess2)
    app2 = presentation_to_application(pres2)
    extract_message(app2)


if __name__ == "__main__":
    main()
