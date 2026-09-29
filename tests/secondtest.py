
from playwright.sync_api import Page, expect


def test_automation_exercise_homepage(page: Page):
    # Open website
    page.goto("https://www.automationexercise.com/")

    # Verify page title
    expect(page).to_have_title("Automation Exercise")
    
    # Verify that the home page is visible
    expect(page.locator("body")).to_contain_text("Automation Exercise")