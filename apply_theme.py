from pathlib import Path

from CTFd import create_app
from CTFd.cache import clear_config, clear_pages
from CTFd.models import Pages, db
from CTFd.utils import get_config, set_config

app = create_app()
folder = Path(__file__).parent / "custom-theme"


def read(name):
    return (folder / name).read_text(encoding="utf-8")


with app.app_context():
    if not get_config("setup"):
        raise SystemExit("Finish the setup page in the browser first, then run this again.")

    set_config("ctf_theme", "core")
    set_config("theme_header", read("theme-header.html"))
    set_config("theme_footer", read("theme-footer.html"))

    page = Pages.query.filter_by(route="index").first()
    if page is None:
        page = Pages(title=get_config("ctf_name"), route="index", draft=False)
        db.session.add(page)
    page.content = read("home-page.html")
    page.format = "html"
    db.session.commit()

    clear_config()
    clear_pages()
    print("Theme applied.")
