PROMPT = """Which function would you like to test?
0 - Exit
1 - Email members in server
2 - Reserve rehearsal
3 - Create New Member
"""

import os

import pymysql
from pymysql.connections import Connection

from create_new_member import create_new_member  # pyright: ignore[reportImplicitRelativeImport]
from email_service_members import email_service_members  # pyright: ignore[reportImplicitRelativeImport]
from reserve_rehearsal import reserve_rehearsal  # pyright: ignore[reportImplicitRelativeImport]


def connect() -> Connection:
    return pymysql.connect(
        host=os.environ.get("WORSHIP_DB_HOST", "localhost"),
        user=os.environ.get("WORSHIP_DB_USER", "worship_app"),
        password=os.environ.get("WORSHIP_DB_PASSWORD", "TEMPORARY"),
        database=os.environ.get("WORSHIP_DB_NAME", "worship_team"),
        unix_socket=os.environ.get("WORSHIP_DB_SOCKET"),
        autocommit=False,
    )


def main():
    try:
        conn = connect()
    except pymysql.MySQLError as e:
        print(f"Could not connect to the database: {e}")
        return 1

    try:
        while True:
            cmd = input(PROMPT)

            try:
                cmd_i = int(cmd)
                assert 0 <= cmd_i <= 3
            except (ValueError, AssertionError) as e:
                print("cmd not valid. try again.\n")
                continue

            match cmd_i:
                case 0:
                    return 0
                case 1:
                    email_service_members(conn)
                case 2:
                    reserve_rehearsal(conn)
                case 3:
                    create_new_member(conn)
                case _:
                    pass
    finally:
        conn.close()


if __name__ == "__main__":
    raise SystemExit(main())
