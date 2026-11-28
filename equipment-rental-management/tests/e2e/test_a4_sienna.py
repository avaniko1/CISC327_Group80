import re
from playwright.sync_api import Page, expect
def rent_equipment(page: Page):
    page.goto('http://127.0.0.1:5000/')

    rentals = page.get_by_role("link",  name= "Rentals")
    renters = page.get_by_role("link",  name= "Renters")
    equipment = page.get_by_role("link",  name= "Equipment")

    renters.click()
    page.get_by_label('Name').fill('James Parker')
    page.get_by_label('Email').fill('j.parker@gmail.com')
    page.get_by_lole("button", name= "Add Renter").click()

    equipment.click()

    page.get_by_label("Name").fill("Kayak")
    page.get_by_label("Category").fill("Boats")
    page.get_by_label("Total Units").fill(15)
    page.get_by_role("button", name="Add Equipment").click()

    rentals.click()

    page.get_by_label("Equipment ID").fill(1)
    page.get_by_label("Renter ID").fill(1)
    page.get_by_role("button", name= "Check Out").click()

    rental_list = page.get_by_role("list", name= "Rentals")
    expect(rental_list).toHaveCount(1)

def rent_equipment_with_nonex_renter(page: Page):
    page.goto('http://127.0.0.1:5000/')

    rentals = page.get_by_role("link",  name= "Rentals")
    equipment = page.get_by_role("link",  name= "Equipment")

    equipment.click()

    page.get_by_label("Name").fill("Kayak")
    page.get_by_label("Category").fill("Boats")
    page.get_by_label("Total Units").fill(15)
    page.get_by_role("button", name="Add Equipment").click()

    rentals.click()

    page.get_by_label("Equipment ID").fill(1)
    page.get_by_label("Renter ID").fill(1)
    page.get_by_role("button", name= "Check Out").click()

    rental_list = page.get_by_role("list", name= "Rentals")
    expect(rental_list).toHaveCount(0)

