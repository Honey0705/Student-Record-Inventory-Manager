                           print("=== Student & Lab Inventory Manager ===")

data = []

while True:
    print("\n1. Nayi Entry Add Karein")
    print("2. Saare Records Dekhein")
    print("3. Exit")
    
    opt = input("Option chunein (1/2/3): ")
    
    if opt == "1":
        item = input("Student ya Lab Item ka naam: ")
        info = input("Class ya Quantity likhein: ")
        entry = item + " (" + info + ")"
        data.append(entry)
        print("Entry save ho gayi!")
        
    elif opt == "2":
        print("\n--- Saved List ---")
        if len(data) == 0:
            print("Abhi koi entry nahi hai.")
        else:
            count = 1
            for x in data:
                print(count, ".", x)
                count = count + 1
                
    elif opt == "3":
        print("Thank you! Program closed.")
        break
        
    else:
        print("Sahi option (1, 2 ya 3) dalein.")                       
