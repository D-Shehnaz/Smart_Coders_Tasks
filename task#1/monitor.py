class DataStructureMonitor:

    def __enter__(self):
        print("\n===== Monitoring Started =====")
        return self

    def __exit__(
        self,
        exc_type,
        exc_val,
        exc_tb
    ):
        print("===== Monitoring Ended =====\n")

from contextlib import contextmanager


@contextmanager
def monitor():

    print("\n>>> Generator Context Start")

    yield

    print(">>> Generator Context End\n")