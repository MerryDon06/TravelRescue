# TravelRescue Database Schema

## Database
SQLite

## Table: cases

| Column | Data Type | Description |
|---|---|---|
| case_id | INTEGER | Unique case identifier |
| traveller_name | TEXT | Traveller's name |
| booking_ref | TEXT | Booking reference |
| flight_no | TEXT | Flight number |
| origin | TEXT | Journey origin |
| destination | TEXT | Journey destination |
| disruption_type | TEXT | Type of disruption |
| delay_hours | REAL | Delay duration |
| connecting_journey | TEXT | Connecting journey indicator |
| priority | TEXT | Case priority |
| status | TEXT | Case status |
| recovery_option | TEXT | Selected recovery action |
| refund_status | TEXT | Refund processing status |