# need to insert member details into member and instrument

import pymysql
from pymysql.connections import Connection

DUPLICATE_ENTRY = 1062


def create_new_member(conn: Connection) -> None:
    # ask for parameters from user inside function
    first = input("First name: ").strip()
    last = input("Last name: ").strip()
    phone = input("Phone (blank for none): ").strip() or None
    email = input("Email: ").strip()
    instruments_raw = input("Instruments, separated by commas (blank for none): ")

    if not 1 <= len(first) <= 50 or not 1 <= len(last) <= 50:
        print("First and last name must be 1-50 characters. Member not created.\n")
        return
    if phone is not None and len(phone) > 20:
        print("Phone must be at most 20 characters. Member not created.\n")
        return
    if "@" not in email or len(email) > 100:
        print(
            "Email must contain @ and be at most 100 characters. Member not created.\n"
        )
        return

    # drop blanks and repeats ("Drums, drums" is one instrument)
    instruments: dict[str, str] = {}
    for name in instruments_raw.split(","):
        name = name.strip()
        if name and name.lower() not in instruments:
            instruments[name.lower()] = name
    if any(len(name) > 50 for name in instruments.values()):
        print("Each instrument must be at most 50 characters. Member not created.\n")
        return

    try:
        with conn.cursor() as cur:
            _ = cur.execute(
                """
                INSERT INTO Member (First_Name, Last_Name, Phone, Email)
                VALUES (%s, %s, %s, %s)
                """,
                (first, last, phone, email),
            )
            member_id = cur.lastrowid

            if instruments:
                _ = cur.executemany(
                    "INSERT INTO Member_Instruments (Member_ID, Instrument) VALUES (%s, %s)",
                    [(member_id, name) for name in instruments.values()],
                )
        conn.commit()
        print(f"Created member {member_id}: {first} {last}.")
        print(f"{len(instruments)} instrument(s) added.\n")
    except pymysql.IntegrityError as e:
        conn.rollback()
        if e.args[0] == DUPLICATE_ENTRY:
            print(f"A member with email {email} already exists. Member not created.\n")
        else:
            print(f"Database error, nothing saved: {e}\n")
    except pymysql.MySQLError as e:
        conn.rollback()
        print(f"Database error, nothing saved: {e}\n")
