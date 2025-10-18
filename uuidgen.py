import uuid
import pyperclip

choice = input("Do you want to copy the uuid to clipboard or create a file? (clipboard/file): ").lower()

if choice == 'clipboard':
    def generate_uuid():
        uuid1 = uuid.uuid4()
        print(uuid1)
        pyperclip.copy(str(uuid1))
        print("uuid copied to clipboard")

    while True:
        generate_uuid()
        again = input("Do you want to generate another uuid? (yes/no): ").lower()
        if again != 'yes':
            print("end")
            break
elif choice == 'file':
    amount = input("How many uuids do you want to generate? (default is 1): ")
    if amount.isdigit():
        amount = int(amount)
    else:
        amount = 1

    with open("uuids.txt", "a") as f:
        for _ in range(amount):
            uuid1 = uuid.uuid4()
            print(uuid1)
            f.write(str(uuid1) + "\n")

    print(f"{amount} UUIDs saved to uuids.txt")
    # if amount.isdigit():
    #     amount = int(amount)
    # else:
    #     amount = 1
    # def generate_uuid_file():
    #     uuid1 = uuid.uuid4()
    #     print(uuid1)
    #     with open("uuids.txt", "a") as f:
    #         f.write(str(uuid1) + "\n")
    #     print("uuid saved to uuids.txt")

    # while True:
    #     generate_uuid_file()
    #     again = input("Do you want to generate another uuid? (yes/no): ").lower()
    #     if again != 'yes':
    #         print("end")
    #         break

# def generate_uuid():
#     uuid1 = uuid.uuid4()
#     print(uuid1)
#     pyperclip.copy(str(uuid1))
#     print("uuid copied to clipboard")

# while True:
#     generate_uuid()
#     again = input("Do you want to generate another uuid? (yes/no): ").lower()
#     if again != 'yes':
#         print("end")
#         break