# --- ნაწილი 1: კლასები ---
class Product:
    def __init__(self, name, price, product_id):
        self.name = name
        self.price = float(price)
        self.product_id = product_id

    def __str__(self):
        return f"ID: {self.product_id} | {self.name} - ${self.price}"


# --- ნაწილი 2: ფუნქციები ---
def load_products(filename):
    """ კითხულობს ფაილს და აბრუნებს პროდუქტების სიას """
    products_list = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                data = line.strip().split(',')
                if len(data) == 3:
                    new_product = Product(data[0], data[1], data[2])
                    products_list.append(new_product)
    except FileNotFoundError:
        print("შეცდომა: ფაილი ვერ მოიძებნა!")
    return products_list


def admin_menu():
    """ ადმინის მენიუ: დამატება/ჩასწორება/ნახვა """
    while True:
        print("\n--- 🛠️ ადმინის მენიუ ---")
        print("1. პროდუქტების ნახვა")
        print("2. პროდუქტის დამატება")
        print("3. პროდუქტის ჩასწორება")
        print("4. გამოსვლა")

        choice = input("აირჩიეთ მოქმედება (1-4): ")

        if choice == "1":
            print(">> ვნახულობთ პროდუქტებს...")
            items = load_products("products.txt")
            for item in items:
                print(item)

        elif choice == "2":
            print(">> ვამატებთ პროდუქტს...")
            name = input("შეიყვანეთ სახელი: ")
            price = input("შეიყვანეთ ფასი: ")
            p_id = input("შეიყვანეთ ID: ")

            with open("products.txt", "a") as file:
                new_line = f"\n{name},{price},{p_id}"
                file.write(new_line)
            print("✅ პროდუქტი დაემატა!")

        elif choice == "3":
            print(">> ვასწორებთ პროდუქტს...")
            target_id = input("შეიყვანეთ შესაცვლელი პროდუქტის ID: ")
            
            all_lines = []
            with open("products.txt", "r") as file:
                all_lines = file.readlines()
            
            with open("products.txt", "w") as file:
                found = False
                for line in all_lines:
                    data = line.strip().split(',')
                    if len(data) == 3 and data[2] == target_id:
                        print(f"ნაპოვნია: {data[0]}")
                        new_name = input("ახალი სახელი: ")
                        new_price = input("ახალი ფასი: ")
                        new_line = f"{new_name},{new_price},{target_id}\n"
                        file.write(new_line)
                        found = True
                        print("✅ ჩასწორდა!")
                    else:
                        file.write(line)
                
                if not found:
                    print("❌ ამ ID-ით პროდუქტი ვერ მოიძებნა.")

        elif choice == "4":
            print("კარგად იყავით! 👋")
            break
        else:
            print("❌ არასწორი არჩევანი.")


def client_menu():
    """ კლიენტის მენიუ: ყიდვა/კალათა """
    cart = []  # კალათა
    
    while True:
        print("\n--- 🛍️ კლიენტის მენიუ ---")
        print("1. პროდუქტების ნახვა")
        print("2. კალათაში დამატება")
        print("3. კალათის ნახვა და ყიდვა")
        print("4. გამოსვლა")

        choice = input("აირჩიეთ მოქმედება (1-4): ")

        if choice == "1":
            products = load_products("products.txt")
            for p in products:
                print(p)

        elif choice == "2":
            print(">> კალათაში დამატება...")
            p_id = input("შეიყვანეთ პროდუქტის ID: ")
            products = load_products("products.txt")
            
            found = False
            for p in products:
                if p.product_id == p_id:
                    cart.append(p)
                    print(f"✅ {p.name} დაემატა კალათაში!")
                    found = True
                    break
            
            if not found:
                print("❌ ამ ID-ით პროდუქტი ვერ მოიძებნა.")

        elif choice == "3":
            print(">> კალათის ნახვა...")
            if not cart:
                print("კალათა ცარიელია! 🗑️")
            else:
                total = 0
                print("\n--- თქვენი ნივთები ---")
                for item in cart:
                    print(item)
                    total += item.price
                print(f"----------------------")
                print(f"სულ გადასახდელი: ${total}")
                
                answer = input("გსურთ ყიდვა? (yes/no): ")
                if answer == "yes":
                    print("გმადლობთ შენაძენისთვის! 🎉")
                    cart = []
                else:
                    print("ყიდვა გაუქმებულია.")

        elif choice == "4":
            print("მადლობა, რომ გვესტუმრეთ! 💖")
            break
        else:
            print("❌ არასწორი არჩევანი.")


# --- ნაწილი 3: პროგრამის გაშვება ---
if __name__ == "__main__":
    role = input("ხართ Admin თუ Client? ")

    if role == "admin":
        print("გამარჯობა ადმინ! 🛠️")
        admin_menu()
    else:
        print("გამარჯობა კლიენტო! 🛍️")
        client_menu()