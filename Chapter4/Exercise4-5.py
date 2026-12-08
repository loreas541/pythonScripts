from datetime import date, timedelta
today = date.today()
next_date = today + timedelta(weeks=1)
before_date = today - timedelta(days=5)
print(f"Future date: {next_date}\nBefore date: {before_date}")