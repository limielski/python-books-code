from datetime import datetime, timedelta

start = datetime(2027, 12, 31, 23, 50)
end = start + timedelta(minutes=35)
print(end)
for span in (end - start, start - end, timedelta(seconds=-1)):
    print(span.days, span.seconds, span.microseconds)
    print(span.total_seconds())
