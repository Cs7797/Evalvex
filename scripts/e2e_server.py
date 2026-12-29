"""An isolated test server; this is not a production reset endpoint."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess
import sys

import uvicorn

from evalvex.main import create_app

with TemporaryDirectory(prefix='evalvex-e2e-') as directory:
    app = create_app(f'sqlite:///{Path(directory) / "evalvex.db"}', 'e2e-owner-key-not-for-production-use-1234')
    worker = subprocess.Popen([sys.executable, '-m', 'evalvex.worker'],
        env={**os.environ, 'EVALVEX_DATA_DIR': directory}, stdout=subprocess.DEVNULL,
        creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
    try:
        uvicorn.run(app, host='127.0.0.1', port=8001, log_level='warning')
    finally:
        worker.terminate()
        worker.wait(timeout=5)
