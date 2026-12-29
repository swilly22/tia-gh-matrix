import os
import time


def wait():
    secs = float(os.environ.get("TIA_SLOW", "0") or 0)
    time.sleep(secs * 1)
    return secs  # push A
# 2
