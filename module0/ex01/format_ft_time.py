import time
from datetime import datetime

epoch_time = time.time()

formatted_seconds = f"{epoch_time:,.4f}"

scientific = f"{epoch_time:.2e}"

print(f"Seconds since January 1, 1970: {formatted_seconds} or {scientific} in scientific notation")

now = datetime.now()
print(now.strftime("%b %d %Y"))
