distance = 490  # meters
time_minutes = 7
time_seconds = time_minutes * 60  # convert to seconds

speed = int(distance / time_seconds)  # no decimal
print("Speed in m/s:", speed)
