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
    data = f"{request_line}\n{headers_text}\n\n{message}"

    print("Request:", request_line)
    print("Body:", message)
    print("=" * 60)
    return data


def presentation_layer(data: str) -> str:
    print("\n=== Presentation Layer ===")

    b64_text = base64.b64encode(data.encode("utf-8")).decode("ascii")

    print("Encoded (Base64)")
    print("=" * 60)
    return b64_text


def session_layer(data: str) -> str:
    print("\n=== Session Layer ===")

    sid = str(uuid.uuid4())
    out = f"SESSION_ID={sid}\n{data}"

    print("Session ID:", sid)
    print("=" * 60)
    return out


def transport_layer(data: str, port: int = 5000, chunk_size: int = 10):
    print("\n=== Transport Layer ===")
    print("Port:", port)
    print("Chunk:", chunk_size)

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

    print("Segments:", len(segments))
    print("=" * 60)
    return segments


def main():
    print_student_info()
    message = input("Enter your message: ")

    app_output = application_layer(message)
    pres_output = presentation_layer(app_output)
    sess_output = session_layer(pres_output)
    transport_layer(sess_output)


if __name__ == "__main__":
    main()
