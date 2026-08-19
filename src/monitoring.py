from collections import defaultdict
from threading import Lock

class PerformanceMonitor:
    def __init__(self):
        self._lock = Lock()
        self.requests = 0
        self.total_seconds = 0.0
        self.errors = 0
        self.by_endpoint = defaultdict(lambda: {"count": 0, "seconds": 0.0})

    def record(self, endpoint, seconds, error=False):
        with self._lock:
            self.requests += 1
            self.total_seconds += seconds
            self.errors += int(error)
            item = self.by_endpoint[endpoint]
            item["count"] += 1
            item["seconds"] += seconds

    def snapshot(self):
        with self._lock:
            avg = self.total_seconds / self.requests if self.requests else 0.0
            return {
                "requests": self.requests,
                "errors": self.errors,
                "average_latency_seconds": round(avg, 6),
                "endpoints": {
                    k: {
                        "count": v["count"],
                        "average_latency_seconds": round(v["seconds"] / v["count"], 6)
                    }
                    for k, v in self.by_endpoint.items()
                },
            }

monitor = PerformanceMonitor()
