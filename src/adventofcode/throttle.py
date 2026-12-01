import json
import os
from datetime import datetime, timedelta

from adventofcode.error import ThrottleError
from adventofcode.storage import get_storage_file

THROTTLE_STORAGE_FILE = "throttle.json"
THROTTLE_PERIOD_SECONDS = 600
THROTTLE_PERIOD_MAX_REQUESTS = 10


class Throttle:
    def __init__(self):
        self._storage_file = get_storage_file(THROTTLE_STORAGE_FILE)
        self._throttle_data = self._read()

    def verify(self, url):
        dt_threshold, dt_now = self._stopwatch()
        if self._count_after_dt(dt_threshold) > THROTTLE_PERIOD_MAX_REQUESTS:
            raise ThrottleError("You have been sending too many requests recently! Try again later.")

        self._throttle_data.append({"dt": dt_now.isoformat(), "url": url})
        self._store()

    def _count_after_dt(self, dt) -> int:
        return len([item for item in self._throttle_data if self._is_after(item.get("dt"), dt)])

    def _store(self):
        dt_threshold, _ = self._stopwatch()
        selected_data = [item for item in self._throttle_data if self._is_after(item.get("dt"), dt_threshold)]
        with open(self._storage_file, "w") as fp:
            json.dump(selected_data, fp)

    def _read(self) -> list[dict[str, str]]:
        if not os.path.exists(self._storage_file):
            return []
        with open(self._storage_file, "r") as fp:
            data = json.load(fp)

        if not isinstance(data, list):
            return []

        parsed_data: list[dict[str, str]] = []
        for item in data:
            dt = item.get("dt")
            url = item.get("url")
            if dt is None or url is None or not isinstance(dt, str) or not isinstance(url, str):
                continue
            parsed_data.append({"dt": dt, "url": url})

        return parsed_data

    @staticmethod
    def _stopwatch() -> tuple[datetime, datetime]:
        dt = datetime.now()
        return dt - timedelta(seconds=THROTTLE_PERIOD_SECONDS), dt

    @staticmethod
    def _is_after(dt_str: str | None, dt_threshold: datetime) -> bool:
        if dt_str is None:
            return False
        return datetime.fromisoformat(dt_str) > dt_threshold
