from playwright.sync_api import Page, expect
import uuid


base_url = "http://127.0.0.1:5000"


def test_return_existing_rental(page: Page):

        page.goto(base_url + "/ui/rentals")

        renter_response = page.request.post( base_url + "/renters", data = {
            "name": "John Smith",
            "email": "testeremail@test.com"
        })

        assert renter_response.status == 201
        renter = renter_response.json()

        equipment_response = page.request.post( base_url + "/equipment", data = {
            "name": "Skis",
            "category": "Winter Sports",
            "total_units": 4
        })

        assert equipment_response.status == 201
        equipment = equipment_response.json()

       


        page.get_by_label("Equipment ID").fill(str(equipment["id"]))
        page.get_by_label("Renter ID").fill(str(renter["id"]))

        page.get_by_role("button", name="Check Out").click()

        rental_list = page.get_by_role("row").filter(
            has_text= str(equipment["id"])
        ).filter(
            has_text = str(renter["id"])
        )


        expect(rental_list).to_be_visible()

        rental_list.get_by_role("button", name = "Return").click()

        
        return_date = rental_list.locator("td").nth(5)

        expect(return_date).not_to_have_text("-")


        avail_response = page.request.get( base_url + f"/equipment/{equipment['id']}/availability")

        assert avail_response.status == 200


        assert avail_response.json()["available_units"] == 4


def test_return_nonexistent_rental(page: Page):
    
    page.goto(base_url + "/ui/rentals")

    
    rental_rows = page.locator("table tr").all()

    past_rental_id = []

    for row in rental_rows:
        unit = row.locator("td")

        if unit.count() >= 6:
            past_rental_id.append( unit.nth(0).inner_text().strip())
            
    nonexistent_id = 999999999

    with page.expect_navigation():
        page.evaluate(
        """(rentalID) => {
        const form = document.createElement("form");
        form.method = "POST";
        form.action = "/ui/rentals/" + rentalID + "/return";

        document.body.appendChild(form);
        form.submit();
        }""",
        nonexistent_id

    )

    expect( page.get_by_role("heading", name = "Rentals")).to_be_visible()

    rental_rows = page.locator("table tr").all()

    current_rental_id = []

    for row in rental_rows:
        unit = row.locator("td")

        if unit.count() >= 6:
            current_rental_id.append(unit.nth(0).inner_text().strip())

    assert past_rental_id == current_rental_id

        