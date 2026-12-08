from playwright.sync_api import BrowserType, Page, expect

from tests.utils.constants import BASE_URL


# to slow things down
def test_headless_and_slow_mo(browser_type: BrowserType):
    page = browser_type.launch(headless=False, slow_mo=2000).new_page()
    page.goto('')


def test_recommended_locators(page: Page):
    page.goto(BASE_URL)
    first_name = page.get_by_label('First name')

    first_name.fill('sofia')
    first_name.clear()

    page.get_by_label('First name').fill('Andre')

    page.get_by_role('button', name='Register', exact=True).click()

    warning = page.get_by_text('Valid last name is required')
    expect(warning).to_be_visible()