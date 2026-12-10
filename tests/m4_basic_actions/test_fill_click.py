from playwright.sync_api import Page

from tests.utils.constants import BASE_URL


def test_fill(page: Page):
    page.goto(BASE_URL)

    page.get_by_label('First name').fill('Mike')

    page.get_by_label('Date of birth').fill('2026-12-10')   # international standar YYYY/MM/DD



def test_click_demo(page: Page):
    page.goto(BASE_URL)
    btn = page.get_by_role('button', name='Register')

    # scenario: incluye 5 times the same element
    
    btn.click()
    btn.click()
    btn.click()
    btn.click()
    btn.click()

    for _ in range(5):
        btn.click()

    btn.click(click_count=5)
    btn.click(button='right')

    btn.dblclick()