import re
from playwright.sync_api import Page, expect
def test_rent_equipment(page: Page):
    page.goto("http://127.0.0.1:5000/ui/renters")

    page.get_by_label('Name').fill('James Parker')
    page.get_by_label('Email').fill('j.parker@gmail.com')
    page.get_by_role("button", name= "Add Renter").click()

    page.goto("http://127.0.0.1:5000/ui/equipment")

    page.get_by_label("Name").fill("Kayak")
    page.get_by_label("Category").fill("Boats")
    page.get_by_label("Total Units").fill("15")
    page.get_by_role("button", name="Add Equipment").click()

    page.goto("http://127.0.0.1:5000/ui/rentals")

    page.get_by_label("Equipment ID").fill("1")
    page.get_by_label("Renter ID").fill("1")
    page.get_by_role("button", name= "Check Out").click()

    expect(page.get_by_role("listitem").filter(has_text="1"))

def test_rent_equipment_with_nonex_renter(page: Page):
    page.goto("http://127.0.0.1:5000/ui/equipment")

    page.get_by_label("Name").fill("Kayak")
    page.get_by_label("Category").fill("Boats")
    page.get_by_label("Total Units").fill("15")
    page.get_by_role("button", name="Add Equipment").click()

    page.goto("http://127.0.0.1:5000/ui/rentals")

    page.get_by_label("Equipment ID").fill("1")
    page.get_by_label("Renter ID").fill("1")
    page.get_by_role("button", name= "Check Out").click()

    expect(page.get_by_role("listitem").filter(has_not_text="1"))

