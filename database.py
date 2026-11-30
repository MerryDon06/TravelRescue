
import sqlite3

DATABASE_NAME = "travelrescue.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cases (
            case_id INTEGER PRIMARY KEY AUTOINCREMENT,
            traveller_name TEXT NOT NULL,
            booking_ref TEXT NOT NULL,
            flight_no TEXT NOT NULL,
            origin TEXT NOT NULL,
            destination TEXT NOT NULL,
            disruption_type TEXT NOT NULL,
            delay_hours REAL DEFAULT 0,
            connecting_journey TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT DEFAULT 'Open',
            recovery_option TEXT DEFAULT 'Not Assigned',
            refund_status TEXT DEFAULT 'Not Applicable'
        )
    """)

    connection.commit()
    connection.close()


if __name__ == "__main__":
    initialize_database()
    print("TravelRescue database created successfully!")
