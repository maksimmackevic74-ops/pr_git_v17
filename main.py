def is_valid_email(email: str) -> bool:
    return "@" in email and "." in email.split("@")[-1]


def mask_email(email: str) -> str:
    login, domain = email.split("@", 1)
    if len(login) <= 2:
        masked = "*" * len(login)
    else:
        masked = login[0] + "*" * (len(login) - 2) + login[-1]
    return f"{masked}@{domain}"


if __name__ == "__main__":
    sample_email = "student@example.com"
    res = is_valid_email(sample_email)
    print(f"[INFO] Результат проверки {sample_email}: {res}")
    masked = mask_email(sample_email)
    print(f"Masked email: {masked}")
