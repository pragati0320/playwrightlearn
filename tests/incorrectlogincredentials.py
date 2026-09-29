from playwright.sync_api import Page, expect


def test_login_with_incorrect_credentials(page: Page):

    # 1. Launch browser
    # 2. Navigate to URL
    page.goto("https://www.automationexercise.com/")
    
    page.screenshot(path="screenshot.png")
    
    # 3. Verify that home page is visible successfully
    expect(page).to_have_title("Automation Exercise")
    expect(
        page.get_by_role("heading", name="AutomationExercise")
    ).to_be_visible()

    # 4. Click on 'Signup / Login' button
    page.get_by_role("link", name="Signup / Login").click()

    # 5. Verify 'Login to your account' is visible
    expect(
        page.get_by_text("Login to your account", exact=True)
    ).to_be_visible()

    # 6. Enter incorrect email address and password
    page.locator('[data-qa="login-email"]').fill("incorrect@example.com")
    page.locator('[data-qa="login-password"]').fill("WrongPassword123")

    # 7. Click 'login' button
    page.locator('[data-qa="login-button"]').click()
 
    # 8. Verify error message
    expect(
        page.get_by_text(
            "Your email or password is incorrect!",
            exact=True
        )
    ).to_be_visible()

    page.screenshot(path="screenshots/tc04_existing_email.png")