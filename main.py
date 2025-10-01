from js import document

restaurant_name = "Yumamochi"
location = "Maginhawa, Quezon City"
opening_hours = "10:00 AM – 9:00 PM"

document.getElementById("restaurant-name").innerText = restaurant_name
document.getElementById("welcome-text").innerText = f"🍡 Welcome to {restaurant_name}!"
document.getElementById("location").innerText = f"📍 Location: {location}"
document.getElementById("hours").innerText = f"⏰ Opening Hours: {opening_hours}"

mochi_items = [
    ("Matchi", "Matcha", "₱50"),
    ("Sakura Delight", "Cherry Blossom", "₱60"),
    ("Choco Mochi", "Chocolate", "₱55")
]

tbody = document.getElementById("mochi-body")
tbody.innerHTML = "".join(
    f"<tr><td>{n}</td><td>{f}</td><td>{p}</td></tr>"
    for n, f, p in mochi_items
)

food_select = document.getElementById("food")
food_select.innerHTML = "".join(
    f"<option value='{n} - {f} ({p})'>{n} - {f} ({p})</option>"
    for n, f, p in mochi_items
)

def open_tab(tab_id):
    for tab in document.getElementsByClassName("tabcontent"):
        tab.style.display = "none"
    document.getElementById(tab_id).style.display = "block"

document.getElementById("menu-btn").onclick = lambda e: open_tab("menu")
document.getElementById("order-btn").onclick = lambda e: open_tab("order")
document.getElementById("details-btn").onclick = lambda e: open_tab("details")

open_tab("menu")

def submit_order(event):
    event.preventDefault()
    food = document.getElementById("food").value
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contact = document.getElementById("contact").value

    summary = f"""
    <p><b>Food:</b> {food}</p>
    <p><b>Name:</b> {name}</p>
    <p><b>Address:</b> {address}</p>
    <p><b>Contact:</b> {contact}</p>
    """
    document.getElementById("order-summary").innerHTML = summary
    open_tab("details")

document.getElementById("order-form").onsubmit = submit_order
