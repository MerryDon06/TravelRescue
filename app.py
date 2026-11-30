
from flask import Flask, render_template, request, redirect, url_for
from database import get_connection, initialize_database

app = Flask(__name__)

# Create database if it does not exist
initialize_database()


# BUSINESS RULE: Calculate case priority
def calculate_priority(disruption_type, delay_hours, connecting_journey):

    if disruption_type in ["Cancellation", "Missed Connection"] and connecting_journey == "Yes":
        return "Critical"

    if delay_hours >= 3 or disruption_type == "Cancellation":
        return "High"

    if delay_hours >= 1 or disruption_type == "Baggage":
        return "Medium"

    return "Low"


# HOME PAGE / DASHBOARD
@app.route("/")
def home():

    connection = get_connection()
    cursor = connection.cursor()

    # KPI metrics
    total_cases = cursor.execute(
        "SELECT COUNT(*) FROM cases"
    ).fetchone()[0]

    open_cases = cursor.execute(
        "SELECT COUNT(*) FROM cases WHERE status IN ('Open', 'In Progress')"
    ).fetchone()[0]

    critical_cases = cursor.execute(
        "SELECT COUNT(*) FROM cases WHERE priority = 'Critical'"
    ).fetchone()[0]

    pending_refunds = cursor.execute(
        "SELECT COUNT(*) FROM cases WHERE refund_status = 'Pending'"
    ).fetchone()[0]

    # Cases grouped by priority
    priority_data = cursor.execute("""
        SELECT priority, COUNT(*) AS count
        FROM cases
        GROUP BY priority
    """).fetchall()

    # Cases grouped by disruption type
    disruption_data = cursor.execute("""
        SELECT disruption_type, COUNT(*) AS count
        FROM cases
        GROUP BY disruption_type
    """).fetchall()

    # Recent cases
    recent_cases = cursor.execute("""
        SELECT * FROM cases
        ORDER BY case_id DESC
        LIMIT 5
    """).fetchall()

    connection.close()

    return render_template(
        "index.html",
        total_cases=total_cases,
        open_cases=open_cases,
        critical_cases=critical_cases,
        pending_refunds=pending_refunds,
        priority_data=priority_data,
        disruption_data=disruption_data,
        recent_cases=recent_cases
    )

# REPORT A DISRUPTION
@app.route("/report", methods=["GET", "POST"])
def report():

    if request.method == "POST":

        traveller_name = request.form["traveller_name"].strip()
        booking_ref = request.form["booking_ref"].strip()
        flight_no = request.form["flight_no"].strip()
        origin = request.form["origin"].strip()
        destination = request.form["destination"].strip()
        disruption_type = request.form["disruption_type"]
        delay_hours = float(request.form["delay_hours"])
        connecting_journey = request.form["connecting_journey"]

        if not all([
            traveller_name, booking_ref, flight_no,
            origin, destination
        ]) or delay_hours < 0:
            return "Please provide valid details.", 400

        priority = calculate_priority(
            disruption_type,
            delay_hours,
            connecting_journey
        )

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO cases (
                traveller_name, booking_ref, flight_no,
                origin, destination, disruption_type,
                delay_hours, connecting_journey, priority
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            traveller_name, booking_ref, flight_no,
            origin, destination, disruption_type,
            delay_hours, connecting_journey, priority
        ))

        connection.commit()
        connection.close()

        return redirect(url_for("cases"))

    return render_template("report.html")


# VIEW ALL CASES
@app.route("/cases")
def cases():

    connection = get_connection()

    all_cases = connection.execute(
        "SELECT * FROM cases ORDER BY case_id DESC"
    ).fetchall()

    connection.close()

    return render_template("cases.html", cases=all_cases)


# VIEW AND UPDATE AN INDIVIDUAL CASE
@app.route("/case/<int:case_id>", methods=["GET", "POST"])
def case_detail(case_id):

    connection = get_connection()
    cursor = connection.cursor()

    if request.method == "POST":

        status = request.form["status"]
        recovery_option = request.form["recovery_option"]
        refund_status = request.form["refund_status"]

        cursor.execute("""
            UPDATE cases
            SET status = ?,
                recovery_option = ?,
                refund_status = ?
            WHERE case_id = ?
        """, (
            status,
            recovery_option,
            refund_status,
            case_id
        ))

        connection.commit()

    case = cursor.execute(
        "SELECT * FROM cases WHERE case_id = ?",
        (case_id,)
    ).fetchone()

    connection.close()

    if case is None:
        return "Case not found", 404

    return render_template("case_detail.html", case=case)

if __name__ == "__main__":
    app.run(debug=True)
