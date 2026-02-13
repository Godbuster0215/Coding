# Creating an contact book

cb = {"Police": 100, "Fire": 101, "Ambulance": 50}
def add(name: str, number: int):
    f = open("name.txt", "a")
    if name in cb:
        print("Name already exists")
    else:
        cb[name] = number
        f.write(f"{name} : {number} \n")
        print(f"\n{name} added succesful")


def update(name : str, newnumber : int):
    if name in cb:
        cb[name] = newnumber
        print(f"\n{name} Update successfully\n")
    else:
        print("Name not found")


def delete(name: str):
    if name in cb:
        del cb[name]
        print(f"\n {name} Deleted ssuccessfully \n")
    else:
        print("Name not found")


def search(name: str):
    if name in cb:
        print(f"\n {name} : {cb[name]} \n")
    else:
        print("Name not found")


def display():
    for k,v in cb.items():
        print(k, ":", v)




while True:
    print("\n 1.Add \n 2.Update \n 3.Delete \n 4.Search \n 5.Display \n 6.Exit")
    choise = int(input("Enter your choise :"))
    match choise:
        case 1:
            name = input("Enter the name :")
            number = int(input("Enter the number :"))
            add(name, number)
        case 2:
            name = input("Enter the name :")
            newnumber = int(input("Enter the new number :"))
            update(name, number)
        case 3:
            name = input("Enter the name :")
            delete(name)
        case 4:
            name = input("Enter the name")
            search(name)
        case 5:
            display()
        case 6:
            print("Exiting...")
            break
        case _:
            print("Invalid Choise")



