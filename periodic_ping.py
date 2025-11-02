import time, subprocess

while True:
    subprocess.run(["python", "send_ping.py"])
    time.sleep(60)  # run every 60 seconds
