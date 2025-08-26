import re
from playwright.sync_api import sync_playwright, expect

def run_verification(playwright):
    """
    This script logs in as a maintenance manager and verifies that the breakdown report list is displayed.
    """
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()

    try:
        # 1. Navigate to the login page
        page.goto("http://localhost:3000/login")

        # 2. Log in as the maintenance manager
        page.get_by_label("Username").fill("maint_manager")
        page.get_by_label("Password").fill("password123")
        page.get_by_role("button", name="Login").click()

        # 3. Wait for dashboard and verify content
        # Wait for the main header of the dashboard
        expect(page.get_by_role("heading", name="Easy-Maintenance")).to_be_visible(timeout=10000)

        # Verify the welcome message
        expect(page.get_by_text(re.compile(r"Welcome, maint_manager"))).to_be_visible()

        # Wait for the table to be populated
        report_table = page.get_by_role("table")
        expect(report_table).to_be_visible()

        # Assert that there's at least one data row in the table
        # The first row is the header, so we expect more than 1 row total.
        expect(report_table.locator("tr")).to_have_count(4, timeout=10000) # 1 header + 3 seeded reports

        # 4. Take a screenshot for visual confirmation
        page.screenshot(path="jules-scratch/verification/dashboard_view.png")
        print("Screenshot saved to jules-scratch/verification/dashboard_view.png")

    except Exception as e:
        print(f"An error occurred: {e}")
        # Take a screenshot on error for debugging
        page.screenshot(path="jules-scratch/verification/error_screenshot.png")
        print("Error screenshot saved to jules-scratch/verification/error_screenshot.png")
    finally:
        browser.close()

if __name__ == "__main__":
    with sync_playwright() as playwright:
        run_verification(playwright)
