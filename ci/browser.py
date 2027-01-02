"""Run against a disposable, freshly seeded Compose deployment."""

import os
import shutil

from playwright.sync_api import expect, sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=os.getenv("BROWSER_PATH") or shutil.which("google-chrome"),
        headless=True,
    )
    page = browser.new_page()
    page.set_default_timeout(10000)
    page.on("dialog", lambda dialog: dialog.accept())
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(os.getenv("WEB_URL", "http://127.0.0.1:3000"))
    for width in (1280, 390):
        page.set_viewport_size({"width": width, "height": 820})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.locator("#password").fill(os.getenv("DEMO_PASSWORD", "campus-demo"))
        page.get_by_role("button", name="Sign in").click()
        page.get_by_role("button", name="Check availability").click()
        expect(page.locator("#capacity")).to_have_text("4 lockers available")
        expect(page.locator("#booking")).not_to_contain_text("L-")
        page.get_by_role("button", name="Confirm reservation").click()
        expect(page.locator("#message")).to_contain_text("Confirmed")
        expect(page.locator(".confirmed")).to_contain_text("L-")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.get_by_role("button", name="Cancel reservation").click()
        expect(page.locator("#message")).to_have_text("Reservation cancelled.")
        expect(page.locator(".confirmed")).to_have_count(0)
        page.get_by_role("button", name="Sign out").click()
        expect(page.locator("#welcome")).to_be_visible()
    assert not errors, errors
    browser.close()
    print("Student booking and cancellation passed at desktop and mobile widths.")
