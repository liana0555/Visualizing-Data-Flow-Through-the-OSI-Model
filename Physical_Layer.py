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
    print("\n=== Application Layer ===")

    request_line = "POST"
    headers = {
        "Host": "example.com",
        "User-Agent": "OSI-Visualizer1",
        "Content-Type": "text; charset=utf-8",
        "Content-Length": str(len(message))
    }

    headers_text = "\n".join(f"{k}: {v}" for k, v in headers.items())
    application_data = f"{request_line}\n{headers_text}\n\n{message}"

    print("Request line:", request_line)
    print("Body:", message)
    print("=" * 60)

    return application_data


def presentation_layer(data: str) -> str:
    print("\n=== Presentation Layer ===")

    utf8_bytes = data.encode("utf-8")
    base64_text = base64.b64encode(utf8_bytes).decode("ascii")

    print("Encoded")
    print("=" * 60)

    return base64_text


def session_layer(data: str) -> str:
    print("\n=== Session Layer ===")

    session_id = str(uuid.uuid4())
    session_message = f"SESSION_ID={session_id}\n{data}"

    print("Session ID:", session_id)
    print("=" * 60)

    return session_message


def transport_layer(data: str, port: int = 5000, chunk_size: int = 10):
    print(f"Port: {port}")
    print(f"Chunk size: {chunk_size}")


    segments = []
    for i in range(0, len(data), chunk_size):
        chunk = data[i:i + chunk_size]
        segment_no = i // chunk_size + 1
        checksum = sum(ord(ch) for ch in chunk)

        segments.append({
            "segment_no": segment_no,
            "port": port,
            "checksum": checksum,
            "data": chunk
        })

    print("Segments:", len(segments))
    print("=" * 60)
    return segments


def network_layer(segments, src_ip: str = "192.168.1.10", dst_ip: str = "192.168.1.20"):
    print("\n=== Network Layer ===")
    print(src_ip, "->", dst_ip)

    packets = []
    for seg in segments:
        packets.append({
            "src_ip": src_ip,
            "dst_ip": dst_ip,
            "segment": seg
        })

    print("Packets:", len(packets))
    print("=" * 60)
    return packets


def data_link_layer(packets, src_mac: str = "AA:BB:CC:DD:EE:01", dst_mac: str = "AA:BB:CC:DD:EE:02"):
    print("\n=== Data Link Layer ===")
    print(src_mac, "->", dst_mac)

    frames = []
    for p in packets:
        frames.append({
            "src_mac": src_mac,
            "dst_mac": dst_mac,
            "packet": p
        })

    print("Frames:", len(frames))
    print("=" * 60)
    return frames


def physical_layer(frames) -> str:
    print("\n=== Physical Layer ===")

    text = "\n".join(str(f) for f in frames)
    frame_bytes = text.encode("utf-8")
    bit_stream = "".join(f"{b:08b}" for b in frame_bytes)

    print("Bits:", len(bit_stream))
    print("First bits:", bit_stream[:256] + "...")
    print("=" * 60)

    return bit_stream


def main():
    print_student_info()
    message = input("Enter your message: ")

    app_output = application_layer(message)
    pres_output = presentation_layer(app_output)
    sess_output = session_layer(pres_output)
    segments = transport_layer(sess_output)
    packets = network_layer(segments)
    frames = data_link_layer(packets)
    physical_layer(frames)


if __name__ == "__main__":
    main()
