from pathlib import Path

from CTFd import create_app
from CTFd.utils import get_config
from CTFd.utils.exports import import_ctf

backup = Path(__file__).parent / "seed" / "backup.zip"
app = create_app()

with app.app_context():
    if backup.exists() and not get_config("setup"):
        print("Loading the SCSS CTF...")
        import_ctf(str(backup))
