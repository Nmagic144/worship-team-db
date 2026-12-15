from fake_email import send_email

from typing import Any
from pymysql.connections import Connection

def email_service_members(connection: Connection):

    while True:

        cmd = input("input service id (or q to quit):\n")

        if cmd == "q":
            return 0

        try:
            service_id = int(cmd)
            assert type(service_id) is int

        except (ValueError, AssertionError) as e:
            print("service id not valid. try again.\n")
            continue

        try:
            member_ids = get_member_ids_from_service(connection, service_id)

            if len(member_ids) == 0:
                raise ValueError
        except:
            print("no members for listed service id or connection failed\n")
            continue

        send_emails(connection, service_id, member_ids)


def get_member_ids_from_service(connection: Connection, service_id: int):

    with connection.cursor() as cursor:
        sql = f"SELECT DISTINCT Member_ID FROM Serves_As WHERE Service_ID = {service_id}"
        cursor.execute(sql)

        connection.commit()

        member_table = cursor.fetchall()
        member_ids = tuple(row[0] for row in member_table)

    return member_ids

def send_emails(connection: Connection, service_id: int, member_ids: tuple):
    for member_id in member_ids:
        try:
            compose_and_send_email(connection, service_id, member_id)
        except:
            print("while trying to send an email, an error occurred")

def compose_and_send_email(connection: Connection, service_id: int, member_id: int):

    with connection.cursor() as cursor:

        # get member email
        cursor.execute(
            f"SELECT First_name, Email \
            FROM Member \
            WHERE Member_id = {member_id}"
        )
        connection.commit()
        member_tuple = cursor.fetchone()
        assert member_tuple is not None
        member_fname, email_addr = member_tuple

        # get rehearsal location details
        cursor.execute(
            f"SELECT r.Rehearsal_Number AS Rno, r.Room AS Room, r.Rehearsal_Date AS Date \
            FROM Attends AS a \
                JOIN Rehearsal AS r \
                ON a.Service_ID = r.Service_ID \
                AND a.Rehearsal_Number = r.Rehearsal_Number \
            WHERE a.Member_id = {member_id} \
            AND a.Service_id = {service_id}"
        )
        connection.commit()
        location_details_tuple: tuple[tuple[Any, ...], ...] = cursor.fetchall()
        
    body = f"Hello {member_fname}, you're in the next service!"
    for r_no, room, date in location_details_tuple:
        body += f"\n\nRehearsal Number {r_no} is in {room} on {date}."
    body += "\n\nThank you!"

    send_email(
        to = email_addr, 
        subject = "Service Requested",
        body = body
    )
