def send_email(
    to: str, subject: str, body: str
):
    print("sent (fake) email like the following:\n\n")

    print(
        f"TO: {to}\n" \
        f"SUBJECT:\n{subject}\n\n" \
        f"BODY:\n{body}"
    )