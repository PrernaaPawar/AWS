import schedule
import time

def job():
    print("Reminder: Check intern tasks!")

def start_scheduler():
    schedule.every(1).minutes.do(job)
    import threading
    threading.Thread(target=run).start()

def run():
    while True:
        schedule.run_pending()
        time.sleep(1)

