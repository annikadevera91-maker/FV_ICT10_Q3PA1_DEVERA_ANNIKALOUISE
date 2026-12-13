from pyscript import document

def calculate_total(event):
    # Get the output div element to display messages
    output_div = document.querySelector("#output")
    
    # Retrieve raw string values from the HTML input fields
    price_input = document.querySelector("#price").value
    quantity_input = document.querySelector("#quantity").value

    try:
        # Convert price to float and quantity to integer
        price = float(price_input)
        quantity = int(quantity_input)

        # Check if quantity is 0 or less
        if quantity <= 0:
            output_div.innerText = "Quantity must be at least 1."
            return

        # Calculate initial total before discounts
        total = price * quantity

        # Apply discount rules based on total amount
        if total >= 200:
            # 10% discount if total is 200 or more
            total = total - (total * 0.10)
            discount_msg = " (10% discount applied)"
        elif total >= 100:
            # 5% discount if total is 100 or more (but less than 200)
            total = total - (total * 0.05)
            discount_msg = " (5% discount applied)"
        else:
            # No discount if total is below 100
            discount_msg = " (No discount)"

        # Round the final total to 2 decimal places
        final_total = round(total, 2)

        # Display the final formatted result on the webpage
        output_div.innerText = f"Final Total: ₱{final_total}{discount_msg}"

    except ValueError:
        # Handle non-numeric inputs/or decimal values entered in quantity
        output_div.innerText = "Please enter numbers only."