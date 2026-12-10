from playwright.sync_api import Page, expect

from tests.utils.constants import BASE_URL


def check_console_event(event):
    if event.type == 'error':
        raise AssertionError(f'Console error found: {event.text}')

def test_check_console(page: Page):

    print('\n')
    page.on('console', lambda msg: print(msg.text))     # console errors
    page.on('pageerror',  lambda msg: print(msg))       # page errors

    # Task: test for console.error()
    # page.on('console', lambda msg: expect(msg.text).not_have_text('...'))
    # page.on('console', lambda msg: assert msg.type != 'error')

    # page.on('console', check_console_event)
    console_errors = []
    page.on('console', lambda msg: console_errors.append(msg.text) if msg.type == 'error' else None)

    page.goto(BASE_URL)

    page.get_by_role('button', name='Register').click()

    assert len(console_errors) == 0, 'Expected 0 console errors'

    # page.on('console', lambda msg: print(msg.text))     # this should be before to enter to the Page


def test_check_console_error(page: Page):

    page.goto('')
    page.get_by_role('button', name='Register').click()
