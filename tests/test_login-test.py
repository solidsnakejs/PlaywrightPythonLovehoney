import re
from playwright.sync_api import expect

email = ""
password = ""

def test_login_page(page):

        page.goto("https://www.lovehoney.co.uk/")
        
        #Try to accept cookies if the banner appears
        try:
            page.get_by_role("button", name="Allow All").click()
        except:
            print("Cookie banner not found, continuing without accepting cookies.")
            
        # Open sign in pop up and assert before entering credentials
        page.get_by_role("link", name="Sign in").click()
        expect(page).get_by_role("button", name="Sign in").to_be_visible()
        page.get_by_role("textbox", name="Email *").fill(email)
        page.get_by_role("textbox", name="Password *").fill(password)