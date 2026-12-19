
# Guest House Booking Risk Score

Project Description:

This project is developed for Hilltop Guest House.
The purpose is to generate sample hotel booking data
and identify bookings that may result in no-shows
or late cancellations.

All records are generated sample data.
No real guest information is used.

Dataset Information:

- Total Records: 2000
- Total Columns: 10
- File Name: guest_house_bookings.csv
- Technology: Python and Pandas

Data Dictionary:

| Column | Description | Allowed Values |
|---|---|---|
| Booking ID | Unique booking number | 1-2000 |
| Guests | Number of guests | 1-5 |
| Nights | Number of stay nights | 1-7 |
| Room type | Room category | Single, Double, Family |
| Lead time | Days before arrival | 0-60 |
| Deposit paid | Deposit payment status | Yes, No |
| Channel | Booking source | Website, Phone, Booking.com |
| Season | Booking season | Peak, Normal, Off season |
| Previous stays | Previous stays count | 0-5 |
| No-show or late cancellation | Booking outcome | 0 or 1 |

Target Variable

- 0 = Normal booking
- 1 = No-show or late cancellation

Tools Used:

- Python
- Pandas
- Jupyter Notebook
- Git
- GitHub

Data Notice:

This dataset contains randomly generated sample
records for educational and machine learning purposes.
It does not contain real customer or guest records.
