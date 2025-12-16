from lark_auth import get_tenant_access_token
from lark_users import get_all_users
from lark_notification import send_lark_message
from db import get_connection
from datetime import date

WELCOME_MESSAGE = "👋 Welcome to LALCO!\nThis message was sent automatically."

def process_welcome_messages(token):

    users = get_all_users(token)
    conn = get_connection()

    with conn.cursor() as cursor:
        print(users)
        for user in users:
            open_id = user["open_id"]
            name = user.get("name", "")
            email = user.get("email", "")

            print("email:", email)

            cursor.execute(
                "SELECT 1 FROM lark_users WHERE open_id=%s",
                (open_id,)
            )
            exists = cursor.fetchone()

            if not exists:
                print(f"New user found: {name}")

                cursor.execute(
                    """
                    INSERT INTO lark_users (name, email, open_id, welcomed)
                    VALUES (%s, %s, %s, 1)
                    """,
                    (name, email, open_id)
                )

                response = send_lark_message(token, open_id, WELCOME_MESSAGE)
                print("Welcome sent:", response)

    conn.commit()
    conn.close()


def process_reminder_notifications(token):

    conn = get_connection()

    with conn.cursor() as cursor:
        cursor.execute("""
            SELECT
                r.id, r.name, r.due_date, u.open_id
            FROM reminder_test r
            JOIN lark_users u ON u.email = r.email
            WHERE r.due_date <= CURDATE()
            AND r.notified = 0;
        """)
        rows = cursor.fetchall()

        print("Reminders found:", rows)

        for row in rows:
            message = (
                f"⏰ REMINDER\n\n"
                f"Name: {row['name']}\n"
                f"Due Date: {row['due_date']}"
            )

            send_lark_message(token, row["open_id"], message)

            cursor.execute(
                "UPDATE reminder_test SET notified = 1 WHERE id = %s",
                (row["id"],)
            )

    conn.commit()
    conn.close()


def main():
    token = get_tenant_access_token()
    print(f"Token: {token}")

    process_welcome_messages(token)

    process_reminder_notifications(token)

if __name__ == "__main__":
    main()
