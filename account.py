def create_account(name, balance):
    return {"name": name, "balance": balance}

def get_account_details(account):
    return f"Account: {account['name']}, Balance: {account['balance']}"