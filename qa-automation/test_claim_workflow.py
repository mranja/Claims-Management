from playwright.sync_api import Page, expect


def test_claim_submission(page: Page):

    # Open application
    page.goto("http://localhost:5173/")

    # Patient login
    page.get_by_role("navigation").get_by_role(
        "link", name="Sign In"
    ).click()

    page.get_by_role(
        "textbox", name="name@healthcare.com"
    ).fill("patient1@test.com")

    page.get_by_role(
        "textbox", name="••••••••"
    ).fill("Test@123")

    page.get_by_role(
        "button", name="Log In"
    ).click()

    # Open claim submission form
    page.get_by_role(
        "link", name="Submit New Claim"
    ).click()

    # Enter patient details
    page.get_by_role(
        "textbox", name="Patient legal name"
    ).fill("Automation Test Patient")

    page.get_by_role(
        "textbox", name="e.g. City General Medical"
    ).fill("LIC")

    page.get_by_role(
        "textbox", name="e.g. POL-COMP-PLATINUM"
    ).fill("11332005LIC2026")

    page.get_by_role(
        "spinbutton", name="0.00"
    ).fill("1000")

    page.get_by_role(
        "textbox", name="Provide diagnosis, symptom"
    ).fill("Heart bypass surgery")

    # Upload supporting document
    page.get_by_role(
        "button", name="Choose File"
    ).set_input_files("QA intern.pdf")

    # Submit claim
    page.get_by_role(
        "button", name="Submit Claim for AI Review"
    ).click()

    # Validate successful submission
    expect(
        page.get_by_role(
            "heading",
            name="Claim Processed & Registered!"
        )
    ).to_be_visible(timeout=60000)

    # Verify navigation to claims
    page.get_by_role(
        "link", name="View My Claims"
    ).click()