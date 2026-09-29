from playwright.sync_api import Page, expect
from datetime import datetime


def test_register_user(page: Page):

    # --------------------------------------------------
    # 1. Launch browser
    # Playwright pytest fixture launches the browser
    # --------------------------------------------------

    # 2. Navigate to URL
    page.goto("https://www.automationexercise.com/")

    # 3. Verify that home page is visible successfully
    expect(page).to_have_title("Automation Exercise")
    expect(
        page.get_by_role("heading", name="AutomationExercise")
    ).to_be_visible()
    # 4. Click on 'Signup / Login'
    page.get_by_role("link", name="Signup / Login").click()

    # 5. Verify 'New User Signup!' is visible
    expect(page.get_by_text("New User Signup!")).to_be_visible()

    # 6. Enter name and email address
    name = "Pragati Test"

    # Generate a unique email for every test run
    unique_email = (
        f"pragati{datetime.now().strftime('%Y%m%d%H%M%S')}@example.com"
    )

    page.locator('input[data-qa="signup-name"]').fill(name)
    page.locator('input[data-qa="signup-email"]').fill(unique_email)

    # 7. Click 'Signup'
    page.get_by_role("button", name="Signup").click()

    # 8. Verify 'ENTER ACCOUNT INFORMATION' is visible
    expect(
        page.get_by_text("ENTER ACCOUNT INFORMATION")
    ).to_be_visible()

    # 9. Fill account information

    # Title
    page.locator("#id_gender1").check()

    # Name
    page.locator("#name").fill(name)

    # Email
    # Email is already populated by the website

    # Password
    password = "Test@12345"
    page.locator("#password").fill(password)

    # Date of birth
    page.locator("#days").select_option("10")
    page.locator("#months").select_option("5")
    page.locator("#years").select_option("1995")

    # 10. Select newsletter checkbox
    page.locator("#newsletter").check()

    # 11. Select special offers checkbox
    page.locator("#optin").check()

    # 12. Fill address details

    page.locator("#first_name").fill("Pragati")
    page.locator("#last_name").fill("Test")

    page.locator("#company").fill("Test Company")

    page.locator("#address1").fill("Kathmandu")
    page.locator("#address2").fill("Baneshwor")

    page.locator("#country").select_option(label="India")

    page.locator("#state").fill("Bagmati")
    page.locator("#city").fill("Kathmandu")
    page.locator("#zipcode").fill("44600")
    page.locator("#mobile_number").fill("9800000000")

    # 13. Click 'Create Account'
    page.get_by_role("button", name="Create Account").click()

    # 14. Verify 'ACCOUNT CREATED!' is visible
    expect(
        page.get_by_text("ACCOUNT CREATED!")
    ).to_be_visible()

    # 15. Click 'Continue'
    page.get_by_role("link", name="Continue").click()

    # 16. Verify 'Logged in as username' is visible
    expect(
        page.get_by_text(f"Logged in as {name}")
    ).to_be_visible()

