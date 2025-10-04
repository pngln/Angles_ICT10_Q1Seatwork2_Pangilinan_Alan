from pyscript import display, document

restaurant_name = "Gab's Cuisine"
owner = "Gab PangilinanT"
year_since = 2025

delivery = True
dine_in = True
take_out = False

product_names = [
    "Classic Burger", "Cheese Burger", "Bacon Cheesy Burger", "Steak", "BBQ Chicken", "Fried Chicken", "Chicken Adoobo", "Pork Adobo",
    "Pork Sinigang", "Lechon", "Lechon Sinigang", "Shrimp", "Shrimp Sinigang", "Tortang Giniling",
]

menu = {
"Classic Burger": 130, "Cheese Burger": 150, "Bacon Cheesy Burger": 170, "Steak": 200, "BBQ Chicken": 190, "Fried Chicken": 180, "Chicken Adoobo": 175, "Pork Adobo": 170,
  "Pork Sinigang": 150, "Lechon": 130, "Lechon Sinigang": 150, "Shrimp": 120, "Shrimp Sinigang": 150, "Tortang Giniling": 150,
}


display(restaurant_name, target="name1")
display(f"Owner: {owner}", target="owner")
display(f"Since: {year_since}", target="since")


for i in range(14):
    display(product_names[i], target=f"prod{i+1}")
    display(f"₱{menu[product_names[i]]:.2f}", target=f"price{i+1}")


display("Open: 12:00PM - 11:00PM", target="openingHours")
order_types = []
if dine_in: order_types.append("Dine-In")
if take_out: order_types.append("Take-Out")
if delivery: order_types.append("Delivery")
display("Available: " + ", ".join(order_types), target="orderType")


def create_order(e):
    item1 = document.getElementById("item1")
    item2 = document.getElementById("item2")
    item3 = document.getElementById("item3")
    item4 = document.getElementById("item4")
    item5 = document.getElementById("item5")
    item6 = document.getElementById("item6")
    item7 = document.getElementById("item7")
    item8 = document.getElementById("item8")
    item9 = document.getElementById("item9")
    item10 = document.getElementById("item10")
    item11 = document.getElementById("item11")
    item12 = document.getElementById("item12")
    item13 = document.getElementById("item13")
    item14 = document.getElementById("item14")

    total = (
        float(item1.value) * item1.checked +
        float(item2.value) * item2.checked +
        float(item3.value) * item3.checked +
        float(item4.value) * item4.checked +
        float(item5.value) * item5.checked +
        float(item6.value) * item6.checked +
        float(item7.value) * item7.checked +
        float(item8.value) * item8.checked +
        float(item9.value) * item9.checked +
        float(item10.value) * item10.checked +
        float(item11.value) * item11.checked +
        float(item12.value) * item12.checked +
        float(item13.value) * item13.checked +
        float(item14.value) * item14.checked 
    )

    customer_name = document.getElementById("customer").value
    customer_address = document.getElementById("address").value
    contact_number = document.getElementById("contact_number").value

    display(f"Order for: {customer_name}", target="order_output1")
    display(f"Address: {customer_address}", target="order_output2")
    display(f"Contact number: {contact_number}", target="order_output3")
    display(f"Total: ₱ {total:.2f}", target="show")