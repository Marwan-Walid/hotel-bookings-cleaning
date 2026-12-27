import pandas as pd


def clean_data(df):
    df = df.drop_duplicates().copy()

    df["children"] = df["children"].fillna(0).astype(int)
    df["country"] = df["country"].fillna("Unknown")

    date_parts = df[["arrival_date_year", "arrival_date_month",
                     "arrival_date_day_of_month"]].copy()
    date_parts.columns = ["year", "month", "day"]
    df["arrival_date"] = pd.to_datetime(date_parts, errors="coerce")

    df["total_nights"] = df["stays_in_weekend_nights"] + df["stays_in_week_nights"]
    df["guests"] = df["adults"] + df["children"] + df["babies"]

    # rows that don't make sense go to a separate file
    bad = (df["adr"] <= 0) | (df["adults"] == 0) | (df["total_nights"] == 0)
    rejected = df[bad]
    df = df[~bad].copy()

    df["total_price"] = (df["adr"] * df["total_nights"]).round(2)
    return df, rejected


def show_summary(df):
    print("\nCancellation rate by hotel type")
    rate = df.groupby("hotel")["is_canceled"].mean() * 100
    print(rate.round(1).astype(str) + "%")

    print("\nAverage price per night (adr)")
    print(df.groupby("hotel")["adr"].mean().round(2))

    print("\nTop guest countries")
    print(df["country"].value_counts().head(10))

    print("\nAverage lead time in days")
    print(df.groupby("is_canceled")["lead_time"].mean().round(1))


def main():
    bookings = pd.read_csv("hotel_bookings.csv")
    clean, rejected = clean_data(bookings)

    clean.to_csv("hotel_bookings_clean.csv", index=False)
    rejected.to_csv("hotel_bookings_rejected.csv", index=False)

    duplicates = len(bookings) - len(clean) - len(rejected)
    print(f"Rows: {len(bookings)} raw, {duplicates} duplicates removed, "
          f"{len(clean)} clean, {len(rejected)} rejected")
    show_summary(clean)


if __name__ == "__main__":
    main()
