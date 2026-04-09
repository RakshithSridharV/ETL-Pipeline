from apscheduler.schedulers.blocking import BlockingScheduler
from scripts.pipeline import run_pipeline
import os

scheduler = BlockingScheduler()
minutes = int(os.getenv("SCHEDULE_INTERVAL", 10))
scheduler.add_job(run_pipeline, 'interval', minutes=minutes)
print("Scheduler started...")


if __name__ == "__main__":
    run_pipeline() 
    scheduler.start()