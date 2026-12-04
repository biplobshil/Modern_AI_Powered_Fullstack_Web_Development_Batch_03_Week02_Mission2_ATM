
# ATM Machine

balance = 25000
correct_pin = "1234"

attempts = 0
max_attempts = 3

# Step 1: PIN Verification

while attempts < max_attempts:

    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("\nLogin Successful! Welcome to ATM.")
        break

    else:
        attempts += 1
        remaining = max_attempts - attempts

        if remaining > 0:
            print(f"Wrong PIN! {remaining} attempts remaining.")
        else:
            print("Your card has been blocked! 🔒")

# Step 2: ATM Transactions

if attempts < max_attempts:

    while True:

        print(f"\nAvailable Balance: Tk {balance}")

        amount = int(input("Enter withdrawal amount: "))

        # Cancel transaction
        if amount == 0:
            print("Transaction Cancelled!")
            
        # Validate withdrawal amount
        elif amount % 500 != 0:
            print("Please enter a multiple of Tk 500.")

        elif amount > 20000:
            print("Maximum withdrawal limit is Tk 20,000.")

        elif amount > balance:
            print("Insufficient Balance!")

        else:

            # Calculate notes
            note_1000 = amount // 1000
            remaining_amount = amount % 1000

            note_500 = remaining_amount // 500

            # Update balance
            balance -= amount

            # Print Receipt
            print("\n" + "=" * 35)
            print("          ATM RECEIPT")
            print("=" * 35)

            print(f"Withdraw Amount : Tk {amount}")
            print(f"Tk 1000 Notes   : {note_1000}")
            print(f"Tk 500 Notes    : {note_500}")
            print("-" * 35)
            print(f"Remaining Balance: Tk {balance}")

            print("=" * 35)

        # Bonus: Another transaction?
        choice = input("\nAnother transaction? (y/n): ").lower()

        if choice != "y":
            print("\nThank you for using our ATM!")
            break
