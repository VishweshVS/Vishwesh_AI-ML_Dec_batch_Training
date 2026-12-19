"""
Online Shopping Discount Eligibility
An online shopping platform offers discounts based on the order amount and customer membership. Apply the following business rules:
Orders of ₹5,000 or more qualify for a 15% discount.
Members qualify for a 10% discount when the order amount is ₹2,000 or more but less than ₹5,000.
All other orders receive no discount.
Orders below ₹0 or above ₹1,00,000 are invalid.
Tasks:
Accept the order amount and membership status ("yes" or "no") from the user.
Use string operations to handle membership input without case sensitivity.
Use comparison operators and Boolean expressions to validate the order amount.
Use conditional statements to determine the applicable discount percentage.
Display the original amount, discount amount, final payable amount, and eligibility status.
Test scenarios:
Order amount ₹6,000; membership: no
Order amount ₹3,000; membership: yes
Order amount ₹1,500; membership: no
Order amount ₹1,00,001; membership: yes
"""
##For the given test cases
# orderamountsandmemberships=[(6000,"no"),(3000,"yes"),(1500,"no"),(100001,"yes")]
# for i,j in orderamountsandmemberships:
#     order_amount,membership_status=i,j
order_amount,membership_status=input("Enter the Order amount and the Membership status(yes/no):").split(",")

if order_amount and order_amount.isdigit() :
    order_amount=int(order_amount)
    membership_status=membership_status.strip().lower()
    
    if order_amount < 0 or order_amount > 100000:
        print("Invalid order amount.")
    else:
        discount_percentage = 0
        
        if order_amount >= 5000 :
            discount_percentage = 15
        elif membership_status == "yes" and 2000 <= order_amount < 5000:
            discount_percentage = 10
        
        discount_amount = (discount_percentage / 100) * order_amount
        final_amount = order_amount - discount_amount
        
        print(f"Original Amount: ₹{order_amount}")
        print(f"Discount Percentage: {discount_percentage}%")
        print(f"Discount Amount: ₹{discount_amount}")
        print(f"Final Payable Amount: ₹{final_amount}")

