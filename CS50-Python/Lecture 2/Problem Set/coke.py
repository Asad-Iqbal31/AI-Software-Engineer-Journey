PRICE = 50
VALID_COINS = [5, 10, 25]
amount_due = PRICE


print("Amount due", amount_due)
while True:
    inserted_coin = int(input("Insert Coin: "))

    if inserted_coin not in VALID_COINS:
        print("Amount due:", amount_due)
        continue

    # amount due and change owed logic

    amount_due -= inserted_coin

    if amount_due > 0:
        print("Amount due:", amount_due)
        continue
    else:
        print("Change Owed:", abs(amount_due))
        break














# amount_due = 50

# while True:

#     # checking coin denomination constraint 
#     while True:
#         coin = int(input("Insert Coin: "))
#         if coin in [5,10,25]:
#             break
#         else:
#             print("Amount due:",amount_due)

#     # amount due and change owed logic

#     amount_due = amount_due - coin

#     if amount_due > 0:
#         print("Amount due:",amount_due)
#         continue
#     else:
#         print("Change Owed:",abs(amount_due))
#         break