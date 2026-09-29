from playwright.sync_api import Page, expect


def test_register_with_existing_email(page: Page):

    # 1. Launch browser
    # 2. Navigate to URL
    page.goto("https://www.automationexercise.com/")

    # 3. Verify that home page is visible successfully
    expect(page).to_have_title("Automation Exercise")
    expect(
        page.get_by_role("heading", name="AutomationExercise")
    ).to_be_visible()

    # 4. Click on 'Signup / Login' button
    page.get_by_role("link", name="Signup / Login").click()

    # 5. Verify 'New User Signup!' is visible
    expect(
        page.get_by_text("New User Signup!", exact=True)
    ).to_be_visible()

    # 6. Enter name and already registered email address
    page.locator('[data-qa="signup-name"]').fill("Pragati Test")
    page.locator('[data-qa="signup-email"]').fill("your_existing_email@example.com")

    # 7. Click 'Signup' button
    page.locator('[data-qa="signup-button"]').click()

    # 8. Verify error message
    expect(
        page.get_by_text(
            "Email Address already exist!",
            exact=True
        )
    ).to_be_visible()
