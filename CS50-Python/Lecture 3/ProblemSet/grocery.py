def main():
    grocery = grocery_list()
    print_grocery(grocery)


def grocery_list():
    grocery = {}
    while True:
        try:
            item = input("Item: ").strip().lower()
            # if item in grocery:
            #     grocery[item] += 1
            # else:
            #     grocery[item] = 1
            grocery[item] = grocery.get(item,0) + 1
        
        except EOFError:
            return grocery
        
def print_grocery(grocery):
    for item in sorted(grocery):
        print(grocery[item],item.upper())

main()