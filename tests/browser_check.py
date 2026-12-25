import functools
import os
import http.server
import pathlib
import threading
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[1]
handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(ROOT))
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f"http://127.0.0.1:{server.server_address[1]}"
with sync_playwright() as p:
    options={"headless":True}
    if os.environ.get("CHROMIUM_PATH"):
        options["executable_path"]=os.environ["CHROMIUM_PATH"]
    browser=p.chromium.launch(**options)
    for width,height in [(1280,800),(375,812)]:
        page=browser.new_page(viewport={"width":width,"height":height},accept_downloads=True)
        errors=[]
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        requests=[]
        page.on("request",lambda req: requests.append(req.url))
        page.goto(base+"/index.html")
        assert page.get_by_role("heading",level=1).is_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.goto(base+"/business-site/index.html")
        assert page.get_by_role("heading",level=1).is_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if width<760:
            menu=page.get_by_role("button",name="Menu")
            menu.click()
            assert menu.get_attribute("aria-expanded")=="true"
            assert page.get_by_role("link",name="Services",exact=True).is_visible()
            page.get_by_role("link",name="Services",exact=True).click()
            assert menu.get_attribute("aria-expanded")=="false"
        page.get_by_text("Is this a real event business?",exact=True).click()
        assert page.locator("details").first.get_attribute("open") is not None
        page.goto(base+"/brief-builder/index.html")
        assert page.get_by_role("heading",level=1).is_visible()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.get_by_label("Business or project name").fill("Aster Studio")
        page.get_by_label("Website type").select_option("Business services")
        page.get_by_label("Primary goal").fill("Make it easy to request a quote")
        page.get_by_label("Enquiry form").check()
        page.get_by_label("Additional context").fill("<img src=x onerror=alert(1)>")
        page.get_by_role("button",name="Generate brief").click()
        assert "Project: Aster Studio" in page.locator("#output").inner_text()
        assert "<img src=x onerror=alert(1)>" in page.locator("#output").inner_text()
        assert page.locator("#output img").count()==0
        with page.expect_download() as event:
            page.get_by_role("button",name="Download .txt").click()
        download=event.value
        assert download.suggested_filename=="aster-studio-brief.txt"
        assert "Enquiry form" in pathlib.Path(download.path()).read_text()
        page.get_by_label("Primary goal").fill("Changed")
        assert page.get_by_role("button",name="Download .txt").is_disabled()
        page.get_by_role("button",name="Reset").click()
        assert page.locator("#business").input_value()==""
        assert not errors,errors
        assert all(u.startswith(base) or u.startswith("blob:") or u.startswith("data:") for u in requests),requests
        print(f"{width}x{height}: landing, responsive navigation, FAQ, brief generation, injection-safe text, download, reset, no external fetch: PASS")
        page.close()
    browser.close()
server.shutdown()
