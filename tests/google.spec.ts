import { test, expect } from '@playwright/test';

test('Search Playwright on Google', async ({ page }) => {

    // Open website
    await page.goto('https://www.google.com');

    // Type into search box
    await page.locator('textarea[name="q"]').fill('Playwright');

    // Press Enter
    await page.keyboard.press('Enter');

    // Verify title contains Playwright
    await expect(page).toHaveTitle(/Playwright/);

});