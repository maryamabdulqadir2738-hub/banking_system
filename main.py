from account import create_account, get_account_details
from transaction import deposit, withdraw

# Create an account
my_account = create_account("Alice", 1000)
print(get_account_details(my_account))  # Output: Account: Alice, Balance: 1000

# Perform transactions
deposit(my_account, 500)
print(get_account_details(my_account))  # Output: Account: Alice, Balance: 1500

withdraw(my_account, 200)
print(get_account_details(my_account))  # Output: Account: Alice, Balance: 1300