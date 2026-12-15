PROMPT = \
"""Which function would you like to test?
0 - Exit
1 - Email members in server
2 - Reserve rehearsal
3 - Create New Member
"""

from create_new_member import create_new_member
from email_service_members import email_service_members
from reserve_rehearsal import reserve_rehearsal

def main():
    while True:

        cmd = input(PROMPT)
        
        try:
            cmd_i = int(cmd)
            assert (0 <= cmd_i <= 3)
        except (ValueError, AssertionError) as e:
            print("cmd not valid. try again.\n")
            continue

        match cmd_i:
            case 0:
                return 0
            case 1:
                email_service_members()
            case 2:
                reserve_rehearsal()
            case 3:
                create_new_member()