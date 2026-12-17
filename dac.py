import random
import sys

variant = 1

sizes = [(5, 5), (4, 4), (5, 4), (6, 5), (7, 6), (8, 3), (9, 4), (10, 4), (3, 5), (4, 6),
         (5, 3), (6, 4), (7, 4), (8, 5), (9, 6), (10, 3), (3, 4), (4, 4), (5, 5), (6, 6),
         (7, 3), (8, 4), (9, 4), (10, 5), (3, 6), (4, 3), (5, 4), (6, 4), (6, 5), (8, 6)]

names = ["Admin", "Ivanov", "Petrenko", "Akhmetov", "Serikova",
         "Omarov", "Kim", "Nurlanov", "Abenova", "Sadykov"]

values = {"read": 4, "write": 2, "grant": 1}

revoke_right = "write"

free_grant = False


def has_right(code, right):
    if right == "read":
        return code >= 4
    if right == "write":
        return code % 4 >= 2
    return code % 2 == 1


def make_table(users, obj_count):
    table = {}
    for user in users:
        row = []
        for i in range(obj_count):
            if user == "Admin":
                row.append(7)
            else:
                row.append(random.randint(0, 7))
        table[user] = row
    return table


def right_names(code):
    if code == 0:
        return "no access"
    if code == 7:
        return "full access"
    result = []
    if has_right(code, "read"):
        result.append("read")
    if has_right(code, "write"):
        result.append("write")
    if has_right(code, "grant"):
        result.append("grant")
    return ", ".join(result)


def show_table(table, obj_count):
    print("access matrix:")
    print("user".ljust(10), end="")
    for i in range(1, obj_count + 1):
        print(("obj" + str(i)).rjust(6), end="")
    print()
    for user in table:
        print(user.ljust(10), end="")
        for code in table[user]:
            print(str(code).rjust(6), end="")
        print()
    print()


def get_input(text):
    answer = input(text).strip()
    if not sys.stdin.isatty():
        print(answer)
    return answer


def get_object(obj_count):
    n = get_input("which object? ")
    if n.isdigit() and 1 <= int(n) <= obj_count:
        return int(n) - 1
    print("there is no such object")
    return -1


def do_grant(table, user, obj_count):
    obj = get_object(obj_count)
    if obj == -1:
        return
    right = get_input("which right do you want to give? (read/write/grant) ").lower()
    other = get_input("to which user? ")
    if right not in values or other not in table:
        print("wrong right or user")
        return
    my_code = table[user][obj]
    if free_grant or (has_right(my_code, "grant") and has_right(my_code, right)):
        if not has_right(table[other][obj], right):
            table[other][obj] += values[right]
        print("operation done")
        show_table(table, obj_count)
    else:
        print("operation denied, you have no permission")


def do_revoke(table, user, obj_count):
    obj = get_object(obj_count)
    if obj == -1:
        return
    right = get_input("which right do you want to remove? (read/write/grant) ").lower()
    other = get_input("from which user? ")
    if right not in values or other not in table:
        print("wrong right or user")
        return
    if other == "Admin" and user != "Admin":
        print("operation denied, only admin can remove admin rights")
        return
    if not has_right(table[user][obj], revoke_right):
        print("operation denied, you have no permission")
        return
    if has_right(table[other][obj], right):
        table[other][obj] -= values[right]
    print("operation done")
    show_table(table, obj_count)


def work(table, user, obj_count):
    print("login ok, welcome")
    print("your rights:")
    for i in range(obj_count):
        print("  object" + str(i + 1) + ": " + right_names(table[user][i]))
    while True:
        cmd = get_input("command> ").lower()
        if cmd == "quit":
            print("bye " + user + "\n")
            return
        elif cmd == "read" or cmd == "write":
            obj = get_object(obj_count)
            if obj == -1:
                continue
            if has_right(table[user][obj], cmd):
                print("operation done")
            else:
                print("operation denied, you have no permission")
        elif cmd == "grant":
            do_grant(table, user, obj_count)
        elif cmd == "revoke":
            do_revoke(table, user, obj_count)
        elif cmd == "matrix":
            show_table(table, obj_count)
        else:
            print("use: read, write, grant, revoke, matrix or quit")


def main():
    if len(sys.argv) > 1:
        random.seed(int(sys.argv[1]))
    user_count, obj_count = sizes[variant - 1]
    table = make_table(names[:user_count], obj_count)
    show_table(table, obj_count)
    while True:
        try:
            user = get_input("user (or exit): ")
        except EOFError:
            break
        if user == "exit":
            break
        if user in table:
            work(table, user, obj_count)
        else:
            print("unknown user\n")


if __name__ == "__main__":
    main()
