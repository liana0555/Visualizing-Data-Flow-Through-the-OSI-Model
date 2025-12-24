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

    print("Request line:", request_line)
    print("Body:", message)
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

    session_id = str(uuid.uuid4())
    out = f"SESSION_ID={session_id}\n{data}"

    print("Session ID:", session_id)
    print("=" * 60)
    return out


def main():
    print_student_info()

    message = input("Enter your message: ")

    app_output = application_layer(message)
    pres_output = presentation_layer(app_output)
    session_layer(pres_output)


if __name__ == "__main__":
    main()
