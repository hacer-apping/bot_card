#!/usr/bin/env python3
"""
Keep Alive - يمنع البوت من النوم على Render
"""

import time
import threading
import logging
import urllib.request

logger = logging.getLogger(__name__)


def start_keep_alive(url: str, interval_minutes: int = 10):
    """تشغيل ping تلقائي في خلفية"""

    def ping():
        while True:
            try:
                urllib.request.urlopen(url, timeout=10)
                logger.info("✅ Keep-alive ping sent")
            except Exception as e:
                logger.warning(f"⚠️ Ping failed: {e}")
            time.sleep(interval_minutes * 60)

    thread = threading.Thread(target=ping, daemon=True)
    thread.start()
    logger.info(f"🔄 Keep-alive started (every {interval_minutes} min)")
