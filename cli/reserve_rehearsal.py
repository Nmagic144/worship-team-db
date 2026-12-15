# verify service exists, insert into rehearsal row with new rehearsal number, insert into attends per member

from datetime import date
from typing import cast

import pymysql
from pymysql.connections import Connection


def reserve_rehearsal(conn: Connection) -> None:
    # ask for parameters from user inside function
    try:
        service_id = int(input("Service ID: "))
        rehearsal_date = date.fromisoformat(input("Rehearsal date (YYYY-MM-DD): "))
    except ValueError:
        print("Invalid input. Rehearsal not reserved.\n")
        return
    room = input("Room: ").strip()
    if not 1 <= len(room) <= 50:
        print("Room must be 1-50 characters. Rehearsal not reserved.\n")
        return

    try:
        with conn.cursor() as cur:
            # lock the service row so two people can't take the same rehearsal number
            _ = cur.execute(
                "SELECT Service_Date FROM Service WHERE Service_ID = %s FOR UPDATE",
                (service_id,),
            )
            row = cur.fetchone()
            if row is None:
                conn.rollback()
                print(f"No service with ID {service_id}. Rehearsal not reserved.\n")
                return
            if rehearsal_date > row[0]:
                conn.rollback()
                print(
                    f"Rehearsal can't be after the service ({row[0]}). Rehearsal not reserved.\n"
                )
                return

            _ = cur.execute(
                "SELECT COALESCE(MAX(Rehearsal_Number), 0) + 1 FROM Rehearsal WHERE Service_ID = %s",
                (service_id,),
            )
            result = cur.fetchone()
            assert result is not None  # an aggregate always returns one row
            number = cast(int, result[0])

            _ = cur.execute(
                """
                INSERT INTO Rehearsal (Service_ID, Rehearsal_Number, Room, Rehearsal_Date)
                VALUES (%s, %s, %s, %s)
                """,
                (service_id, number, room, rehearsal_date),
            )

            # everyone serving at this service is expected; Present stays NULL until it happens
            _ = cur.execute(
                """
                INSERT INTO Attends (Member_ID, Service_ID, Rehearsal_Number, Present)
                SELECT DISTINCT Member_ID, Service_ID, %s, NULL
                FROM Serves_As
                WHERE Service_ID = %s
                """,
                (number, service_id),
            )
            added = cur.rowcount
        conn.commit()
        print(
            f"Reserved rehearsal {number} for service {service_id} in {room} on {rehearsal_date}."
        )
        print(f"{added} member(s) added to attendance.\n")
    except pymysql.MySQLError as e:
        conn.rollback()
        print(f"Database error, nothing saved: {e}\n")
