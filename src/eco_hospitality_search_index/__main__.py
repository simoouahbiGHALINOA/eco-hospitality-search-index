"""Run a synthetic guest-event ledger example."""

import gc
import os
from tempfile import mkstemp

from . import EcoHospitalitySearchIndexStore


def main() -> None:
    descriptor, database = mkstemp(suffix=".sqlite")
    os.close(descriptor)
    try:
        store = EcoHospitalitySearchIndexStore(database)
        record = store.append({"kind": "guest-event", "status": "active"})
        print(record)
        print(f"verified={store.verify()}")
    finally:
        gc.collect()
        if os.path.exists(database):
            os.unlink(database)


if __name__ == "__main__":
    main()
