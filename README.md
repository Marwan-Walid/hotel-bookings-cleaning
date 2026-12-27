# Hotel Bookings Cleaning

Cleans a sample of real hotel bookings with pandas: removes duplicates,
fills missing values and separates rows with invalid prices or guests.
Then prints cancellation rates, average prices and top guest countries.

Data: Hotel Booking Demand dataset (Antonio, Almeida and Nunes, 2019),
2,500 rows sample with only the columns used here.
https://www.sciencedirect.com/science/article/pii/S2352340918315191

## Run
pip install pandas
python clean_bookings.py

## Output
- hotel_bookings_clean.csv
- hotel_bookings_rejected.csv
