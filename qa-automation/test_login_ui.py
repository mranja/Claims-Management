from playwright.sync_api import Page, expect


def test_patient_login(page: Page):

    # Open the application
    page.goto("http://localhost:5173/")

    # Click Sign In
    page.get_by_role("navigation").get_by_role(
        "link", name="Sign In"
    ).click()

    # Enter email
    page.get_by_role(
        "textbox", name="name@healthcare.com"
    ).fill("patient1@test.com")

    # Enter password
    page.get_by_role(
        "textbox", name="••••••••"
    ).fill("Test@123")

    # Click Login
    page.get_by_role(
        "button", name="Log In"
    ).click()

    # Verify successful login
    expect(
        page.get_by_role("button", name="Sign Out")
    ).to_be_visible()


def test_invalid_password(page: Page):

    page.goto("http://localhost:5173/")

    page.get_by_role("navigation").get_by_role(
        "link", name="Sign In"
    ).click()

    page.get_by_role(
        "textbox", name="name@healthcare.com"
    ).fill("patient1@test.com")

    page.get_by_role(
        "textbox", name="••••••••"
    ).fill("wrongpassword")

    page.get_by_role(
        "button", name="Log In"
    ).click()

    expect(
        page.get_by_role("button", name="Log In")
    ).to_be_visible()