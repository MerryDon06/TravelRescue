-- view all reported cases
SELECT * FROM cases;

--total cases by priority
SELECT priority, COUNT (*) AS total_cases FROM cases GROUP BY priority ORDER BY total_cases DESC;

--most common disruption
SELECT disruption_type, COUNT (*) AS total_cases FROM cases GROUP BY disruption_type ORDER BY total_cases DESC;

--cases that require the attention
SELECT case_id,traveller_name,flight_no,origin, destination,priority,status FROM cases WHERE priority = "Critical" AND status NOT IN ("Resolved", "Closed");

--pending refunds
SELECT case_id, traveller_name, booking_ref,refund_status FROM cases WHERE refund_status = "Pending";

--average delay by disruption type
SELECT disruption_type, ROUND(AVG(delay_hours),2) AS average_delay FROM cases GROUP BY disruption_type;

--case status
SELECT status, COUNT(*) AS total_cases FROM cases GROUP BY status;

