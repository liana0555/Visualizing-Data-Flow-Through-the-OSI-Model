import base64
import uuid
import json
import random


VERBOSE = True


KEY = "liana-key"

def line():
    print("-" * 60)


def show_info():
    print("Name: Liana")
    print("Matriculation Number: 43583189")
    print("Project Title: Visualizing Data Flow Through the OSI Model")
    print("Subject: IT Platform")
    print("Task: Mini project")
    line()


def xor_encrypt(text: str, key: str) -> str:
    """Encrypt UTF-8 text with XOR, return Base64 string (printable)."""
    data = text.encode("utf-8")
    k = key.encode("utf-8")
    enc = bytes([data[i] ^ k[i % len(k)] for i in range(len(data))])
    return base64.b64encode(enc).decode("ascii")


def xor_decrypt(b64_cipher: str, key: str) -> str:
    """Decrypt Base64(XOR(bytes)) back to UTF-8 text."""
    enc = base64.b64decode(b64_cipher.encode("ascii"))
    k = key.encode("utf-8")
    dec = bytes([enc[i] ^ k[i % len(k)] for i in range(len(enc))])
    return dec.decode("utf-8")


# OSI Layers 

def application_layer(message: str) -> str:
    print("\n=== Application Layer ===")
    print("Simulating a chat app: adding application metadata (sender, receiver, type).")


    app_name = "ChatApp"
    action = "SendMessage"
    headers = {
        "App": app_name,
        "Action": action,
        "From": "Liana",
        "To": "Receiver",
        "Message-Type": "text",
        "Content-Length": str(len(message))
    }

    headers_text = "\n".join(f"{k}: {v}" for k, v in headers.items())
    app_data = f"{headers_text}\n\n{message}"

    print("Application:", app_name)
    print("Action:", action)
    print("Headers:")
    for k, v in headers.items():
        print(f"  {k}: {v}")
    print("Body:", message)

    if VERBOSE:
        print("\nApplication Layer Output:")
        print(app_data)

    line()
    return app_data


def presentation_layer(data: str) -> str:
    print("\n=== Presentation Layer ===")
    print("Encrypting data (XOR) and encoding it (Base64) for safe transmission.")


    # Encrypt (XOR) then Encode (Base64)
    encrypted = xor_encrypt(data, KEY)  # encrypt
    encoded = base64.b64encode(encrypted.encode("utf-8")).decode("ascii")  # encode

    if VERBOSE:
        print("Encrypted (Encoded (Base64 of encrypted text)):")
        print(encrypted)
        print("\nEncoded (Base64 of encrypted text):")
        print(encoded)

    line()
    return encoded


def session_layer(data: str) -> str:
    print("\n=== Session Layer ===")
    print("Creating a session identifier to maintain communication context.")


    session_id = str(uuid.uuid4())
    session_msg = f"SESSION_ID={session_id}\n{data}"

    print("Session ID:", session_id)

    if VERBOSE:
        print("\nSession Layer Output:")
        print(session_msg)

    line()
    return session_msg


def transport_layer(data: str, port: int, chunk_size: int = 10):
    print("\n=== Transport Layer ===")
    print("Splitting data into segments and adding port + checksum for ordering and reliability.")
    print("Port:", port)
    print("Chunk size:", chunk_size)

    segments = []
    for i in range(0, len(data), chunk_size):
        chunk = data[i:i + chunk_size]
        seg_no = i // chunk_size + 1
        checksum = sum(ord(ch) for ch in chunk)  # checksum

        segments.append({
            "segment_no": seg_no,
            "port": port,
            "checksum": checksum,
            "data": chunk
        })

    print("Segments created:", len(segments))

    if VERBOSE:
        for s in segments[:12]:
            print(f"Segment {s['segment_no']} | Port: {s['port']} | Checksum: {s['checksum']} | Data: {s['data']}")
        if len(segments) > 12:
            print("...")

    line()
    return segments


def network_layer(segments, src_ip="192.168.1.2", dst_ip="192.168.1.10"):
    print("\n=== Network Layer ===")
    print("Adding IP addresses for routing between networks.")
    print("IP:", src_ip, "->", dst_ip)

    packets = [{"src_ip": src_ip, "dst_ip": dst_ip, "segment": s} for s in segments]
    print("Packets created:", len(packets))

    if VERBOSE:
        for p in packets[:6]:
            s = p["segment"]
            print("Packet", s["segment_no"], "|", p["src_ip"], "->", p["dst_ip"], "| data:", s["data"])
        if len(packets) > 6:
            print("...")

    line()
    return packets


def data_link_layer(packets, src_mac="AA:BB:CC:DD:EE:01", dst_mac="FF:GG:HH:II:JJ:02"):
    print("\n=== Data Link Layer ===")
    print("Adding MAC addresses for local delivery and framing.")
    print("MAC:", src_mac, "->", dst_mac)

    frames = [{"src_mac": src_mac, "dst_mac": dst_mac, "packet": p} for p in packets]
    print("Frames created:", len(frames))

    if VERBOSE:
        for f in frames[:4]:
            p = f["packet"]
            s = p["segment"]
            print("Frame", s["segment_no"], "|", f["src_mac"], "->", f["dst_mac"], "| data:", s["data"])
        if len(frames) > 4:
            print("...")

    line()
    return frames


def physical_layer(frames) -> str:
    print("\n=== Physical Layer ===")
    print("Converting data to bits to simulate transmission over the medium.")

    # frames -> JSON -> Base64 -> bit stream
    json_text = json.dumps(frames, ensure_ascii=False, separators=(",", ":"))
    b64_payload = base64.b64encode(json_text.encode("utf-8")).decode("ascii")
    bit_stream = "".join(format(b, "08b") for b in b64_payload.encode("ascii"))

    print("Total bits:", len(bit_stream))
    if VERBOSE:
        print("First 128 bits:")
        print(bit_stream[:128] + " ...")

    line()
    return bit_stream


# Decapsulation (Reverse) 

def bits_to_bytes(bit_stream: str) -> bytes:
    if len(bit_stream) % 8 != 0:
        raise ValueError("Bad bit stream (length must be multiple of 8).")
    return bytes(int(bit_stream[i:i + 8], 2) for i in range(0, len(bit_stream), 8))


def physical_to_data_link(bit_stream: str):
    print("\n=== Back: Physical -> Data Link ===")

    b64_text = bits_to_bytes(bit_stream).decode("ascii")
    json_text = base64.b64decode(b64_text.encode("ascii")).decode("utf-8")
    frames = json.loads(json_text)

    print("Recovered frames:", len(frames))
    line()
    return frames


def data_link_to_network(frames):
    print("\n=== Back: Data Link -> Network ===")
    packets = [f["packet"] for f in frames]
    print("Recovered packets:", len(packets))
    line()
    return packets


def network_to_transport(packets):
    print("\n=== Back: Network -> Transport ===")
    segments = [p["segment"] for p in packets]
    print("Recovered segments:", len(segments))
    line()
    return segments


def transport_to_session(segments):
    print("\n=== Back: Transport -> Session ===")

    for s in segments:
        if sum(ord(ch) for ch in s["data"]) != s["checksum"]:
            raise ValueError(f"Checksum error in segment {s['segment_no']}")

    segments.sort(key=lambda x: x["segment_no"])
    session_msg = "".join(s["data"] for s in segments)

    print("Checksum OK (all segments)")
    line()
    return session_msg


def session_to_presentation(session_msg: str):
    print("\n=== Back: Session -> Presentation ===")

    header, b64_text = session_msg.split("\n", 1)
    if not header.startswith("SESSION_ID="):
        raise ValueError("Bad session header")

    session_id = header.split("=", 1)[1]
    print("Recovered session ID:", session_id)

    line()
    return b64_text


def presentation_to_application(b64_text: str):
    print("\n=== Back: Presentation -> Application ===")

    # decode
    encrypted = base64.b64decode(b64_text.encode("ascii")).decode("utf-8")
    # decrypt
    app_data = xor_decrypt(encrypted, KEY)

    if VERBOSE:
        print("Recovered request (first 120 chars):")
        print(app_data[:120] + ("..." if len(app_data) > 120 else ""))

    line()
    return app_data


def extract_body(app_data: str):
    print("\n=== Final ===")

    if "\n\n" not in app_data:
        raise ValueError("No body found in application data")

    body = app_data.split("\n\n", 1)[1]
    print("Recovered original message:", body)

    line()
    return body


def main():
    show_info()

    message = input("Enter your message: ")

    # Forward (encapsulation)
    app = application_layer(message)
    pres = presentation_layer(app)
    sess = session_layer(pres)

    port = random.randint(1024, 65535)  # like random port
    segs = transport_layer(sess, port=port)

    packets = network_layer(segs)
    frames = data_link_layer(packets)
    bits = physical_layer(frames)

    print("\nSummary:",
          f"segments={len(segs)}, packets={len(packets)}, frames={len(frames)}, bits={len(bits)}")
    line()

    # Backward (decapsulation)
    r_frames = physical_to_data_link(bits)
    r_packets = data_link_to_network(r_frames)
    r_segs = network_to_transport(r_packets)
    r_sess = transport_to_session(r_segs)
    r_b64 = session_to_presentation(r_sess)
    r_app = presentation_to_application(r_b64)
    extract_body(r_app)


if __name__ == "__main__":
    main()
