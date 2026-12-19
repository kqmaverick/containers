"""Confirm that the entire Xvfb display contains page pixels."""
import logging
import os
import subprocess
import sys
import time

from nextcloud.talk.recording.Participant import SeleniumHelper

size = sys.argv[1]
width, height = map(int, size.split("x"))
helper = SeleniumHelper(logging.getLogger("probe"), False)
helper.startFirefox(width, height, dict(os.environ), "/usr/bin/geckodriver", "/usr/bin/firefox", "")
driver = helper.driver
try:
    driver.get('data:text/html,<body style="background:lime"></body>')
    time.sleep(1)
    print("Viewport and offset:", driver.execute_script(
        "return [innerWidth, innerHeight, mozInnerScreenY]"
    ))
    frame = subprocess.check_output([
        "ffmpeg", "-loglevel", "error", "-f", "x11grab", "-draw_mouse", "0",
        "-video_size", size, "-i", os.environ["DISPLAY"], "-frames:v", "1",
        "-pix_fmt", "rgb24", "-f", "rawvideo", "-",
    ])
    if frame != bytes([0, 255, 0]) * width * height:
        raise SystemExit(f"Unexpected pixels in {size} capture")
    print(f"PASS: entire {size} frame matches the page")
finally:
    driver.quit()
