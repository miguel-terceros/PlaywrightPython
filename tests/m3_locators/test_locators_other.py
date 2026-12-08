from playwright.sync_api import Page

from tests.utils.constants import BASE_URL


def test_multiple_matches_fails(page: Page):

    page.goto(BASE_URL)
    page.check('#heard-about')      # quietly acts on the 1st match
    page.fill('#textarea', 'So I was thinking the other day...')
