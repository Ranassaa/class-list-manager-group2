# Class List Manager - Group2
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====
# Written by: Weam alhawas (task 1)
def count_names(names):
    count = 0
    for name in names:
        count = count + 1
    return count

def main():
    print("Welcome to the Class List Manager!")
    print("Class list:", names)
    # Each student calls her function here, for example:
    print("Number of names:", count_names(names))
    print("Is Lama in the list?", search_name(names, "Lama"))
    print("Sorted names:", sort_names(names))
    print("Upper case:", to_upper(names))

‏# Written by: Ranassaa (task 2)
‏def search_name(names, name):
‏    for n in names:
‏        if n == name:
‏            return True
‏    return False

‏# Written by: Tala almuhana (task 3)
‏def sort_names(names):
‏    sorted_list = sorted(names)
‏    return sorted_list

‏# Written by: Jana aldawood (task 6)
‏def to_upper(names):
‏    result = []
‏    for name in names:
‏        result.append(name.upper())
‏    return result

‏main()
