from datetime import datetime

def parse_date(date_str):
    formats = ["%Y-%m-%d", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"]
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            pass
    raise ValueError("Use format YYYY-MM-DD or YYYY-MM-DD HH:MM[:SS]")

def main():
    print("== Age in Seconds Calculator ==")
    dob_str = input("Enter your date of birth (YYYY-MM-DD or YYYY-MM-DD HH:MM[:SS]): ")

    if not dob_str:
        print("Date of birth is required.")
        return

    try:
        dob = parse_date(dob_str)
    except ValueError as e:
        print(e)
        return

    now = datetime.now()
    age_seconds = int((now - dob).total_seconds())
    print(f"Your age in seconds: {age_seconds}")

if __name__ == "__main__":
    main()
