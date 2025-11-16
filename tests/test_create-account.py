import re, string, random
from playwright.sync_api import expect


email = ""

def generate_random_credentials():
    
    # Declare variable globally for use in other functions
    global email
    
    # Generate random email
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    domain = "gmail.com"
    email = f"{username}@{domain}"
    
def test_account_creation(page):
    
        page.goto("https://www.lovehoney.co.uk/")
        
        #Try to accept cookies if the banner appears
        try:
            page.get_by_role("button", name="Allow All").click()
        except:
            print("Cookie banner not found, continuing without accepting cookies.")
            
        page.get_by_role("link", name="Create account").click()
        expect(page).get_by_role("textbox", name="Email *").to_be_visible()
        page.get_by_role("textbox", name="Email *").fill(email)
        page.locator("#registration-form").get_by_role("button", name="Create account").click()
        expect(page).get_by_text("Thank you! Now check your email").to_be_visible()

    # Further testing step to navigate to email and complete registration,
    # create a password and store credentials in DB