# bank_balance.py
import sys

if len(sys.argv) != 3:
    print("Usage: python bank_balance.py <initial_balance> <deposit_amount>")
    sys.exit(1)

# Read command line arguments
initial_balance = float(sys.argv[1])
deposit_amount = float(sys.argv[2])

# Calculate updated balance
updated_balance = initial_balance + deposit_amount

# Display result
print(f"Initial Balance: {initial_balance}")
print(f"Deposit Amount: {deposit_amount}")
print(f"Updated Balance: {updated_balance}")
