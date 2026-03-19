"""Vercel ASGI entrypoint."""

from pathlib import Path
import sys

# Ensure backend root is importable for sibling modules like database.py.
BACKEND_ROOT = Path(__file__).resolve().parent.parent
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from api.main import app
