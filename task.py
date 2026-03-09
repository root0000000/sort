# def kwadrat(a):
#     for i in range(a):
#         for j in range(a):
#             if i == 0 or i == a - 1 or j == 0 or j == a - 1:
#                 print("*", end="")
#             else:
#                 print(" ", end="")
#         print()

def trojkat(n):
    for i in range(n):
        for j in range(i):
            if i == 0 or i == j - 1 or j == 0 or j == i - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()


a = int(input("Enter a: "))

# kwadrat(a)
trojkat(a)
def prostokat():
    c = int(input("Enter c"))