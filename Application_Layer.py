def application_layer(message: str) -> str:
    print("\n=== Application Layer ===")

    request_line = "POST /chat HTTP/1.1"

    headers = {
        "Host": "example.com",
        "User-Agent": "OSI-Visualizer/1.0",
        "Content-Type": "text/plain; charset=utf-8",
        "Content-Length": str(len(message))
    }

    headers_text = "\n".join(f"{k}: {v}" for k, v in headers.items())
    application_data = f"{request_line}\n{headers_text}\n\n{message}"

    print("Request line:", request_line)
    print("Headers:")
    for k, v in headers.items():
        print(f"  {k}: {v}")
    print("Body:", message)

    print("\nApplication Layer Output:")
    print(application_data)
    print("-" * 60)

    return application_data


def main():
    message = input("Enter your message: ")
    _ = application_layer(message)


if __name__ == "__main__":
    main()
