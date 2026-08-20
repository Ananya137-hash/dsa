class inventory:



    def __init__(self):
        pass


    def can_withdraw_greedy(self,amount,inventory):














bank_inventory = {2000: 5, 1000: 10, 500: 10, 100: 20, 50: 10, 20: 50}
requested_amount = 2500
sol=inventory()
success, result = sol.can_withdraw_greedy(requested_amount, bank_inventory)
print(f"Withdrawal of {requested_amount}: {success} -> {result}")