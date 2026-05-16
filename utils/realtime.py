import time
def show_updates():
    steps = [
        "Planning started",
        "Venue booked",
        "Vendors confirmed",
        "Guests arriving",
        "Event completed"
    ]

    for step in steps:
        print("➡️", step)
        time.sleep(1)