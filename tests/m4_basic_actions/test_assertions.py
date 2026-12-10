from playwright.sync_api import Page, expect

from tests.utils.constants import BASE_URL


def test_assertions_cheatsheet(page: Page):
    page.goto(BASE_URL)

    textarea = page.locator('#textarea')
    expect(textarea).to_have_value('')      # text inputs and text areas

    expect(page.locator('h4')).to_have_text('...')
    expect(page.locator('h4')).to_contain_text('...')   # for substrings

    # presence in HTML
    expect(page.locator('.invalid-feedback')).to_have_count(3)

    # soft assertions
    expect.soft(page).to_have_title('SOFT page')
