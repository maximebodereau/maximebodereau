"""Run against the static demo with Playwright and local Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
import shutil

with ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(Path(__file__).parent))) as server, sync_playwright() as pw:
    Thread(target=server.serve_forever,daemon=True).start()
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in [320,768,1280]:
        p = browser.new_page(viewport={"width":width,"height":920})
        p.set_default_timeout(3000)
        errors = []
        p.on("pageerror",lambda e: errors.append(str(e)))
        p.goto(f"http://127.0.0.1:{server.server_port}/")
        for dark in [False,True]:
            if dark:
                p.click("#theme")
            assert p.get_attribute("html","data-theme") == ("dark" if dark else "light")
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
            assert p.locator("article").count() == 6 and p.is_disabled("#book2")
            p.click("#book0")
            assert p.evaluate("document.activeElement.id") == "cancel"
            p.keyboard.press("Escape")
            assert p.text_content("#book0") == "Borrow"
            p.click("[data-filter=available]")
            p.click("#book0")
            p.click("#confirm")
            assert not p.is_visible("#book0")
            assert p.evaluate("document.activeElement.dataset.filter") == "available"
            p.click("[data-filter=borrowed]")
            assert p.text_content("#book0") == "Return"
            p.click("#book0")
            p.click("#confirm")
            p.fill("#query","no matches")
            assert p.is_visible("#empty")
            p.click("#reset")
            p.click("#kit")
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth")
            p.click("#sample0")
            p.click("#confirm")
            p.click("#explore")
            assert p.text_content("#book0") == "Borrow"
        assert not errors,errors
        print(width,"passed")
    browser.close()
    server.shutdown()
