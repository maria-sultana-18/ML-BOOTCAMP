# -------------------- Question 1(a) --------------------
full_name = "Mst Maria Sultana"
years = 23
cgpa = 3.0
is_student = True

print(type(full_name))
print(type(years))
print(type(cgpa))
print(type(is_student))


# -------------------- Question 1(b) --------------------
num_text = int("123")
print(num_text)

num_string = str(456)
print(num_string)

decimal_num = int(3.99)
print(decimal_num) 

flag1 = bool(0)
flag2 = bool(1)
print(flag1)
print(flag2)


# -------------------- Question 2 --------------------
x, y = 17, 5

print(f"Addition : {x + y}")
print(f"Subtraction : {x - y}")
print(f"Multiplication : {x * y}")
print(f"Division : {x / y}")
print(f"Floor Division : {x // y}")
print(f"Modulus : {x % y}")
print(f"{x} raised to the power of {y} : {x ** y}")
print(f"{x} > {y} : {x > y}")
print(f"{x} == {y} : {x == y}")
print(f"{x} != {y} : {x != y}")


# -------------------- Question 3(a) --------------------
sentence = "python programming"

print(sentence.upper())
print(sentence.title())

sentence = sentence.replace("programming", "language")
print(sentence)
print(len(sentence))


# -------------------- Question 3(b) --------------------
print(f"My name is [{full_name}], I am [{years}] years old, and my GPA is [{cgpa}]")


# -------------------- Question 4(a) --------------------
age_input = int(input("Enter Your Age : "))

if age_input < 0:
    print("Invalid age")
elif age_input >= 18:
    print("You are an adult")
elif age_input < 13:
    print("You are a child")
else:
    print("You are a teenager")


# -------------------- Question 4(b) --------------------
number = int(input())
print("Even" if number % 2 == 0 else "Odd")


# -------------------- Question 4(c) --------------------
score = int(input())

if score < 0 or score > 100:
    print("Invalid mark")
elif score >= 90:
    print("A+")
elif score >= 80:
    print("A")
elif score >= 70:
    print("B")
elif score >= 60:
    print("C")
elif score >= 50:
    print("D")
else:
    print("F")


# -------------------- Question 4(d) --------------------
saved_user = "10viranik"
saved_pass = "12345"

for attempt in range(3):
    u = input("Username : ")
    p = input("Password : ")

    if u == saved_user and p == saved_pass:
        print(f"Login successful! Welcome, [{u}].")
        break
    elif u == saved_user:
        print("Incorrect password. Try again.")
    else:
        print("User not found.")

    if attempt == 2:
        print("Account locked!")


# -------------------- Question 5 --------------------
main_user = "10viranik"
main_pass = "12345"

u_name = input("Username : ")
u_pass = input("Password : ")

active = (u_name == main_user and u_pass == main_pass)

if active:
    print("Login Successful!")
    pin_code = "12345"
    balance = 1000
    tries = 3

    while tries > 0:
        pin_input = input("PIN : ")
        if pin_input == pin_code:
            amount = int(input("Amount : "))
            if amount > balance:
                print("Insufficient balance!")
            elif amount < 500:
                print("Minimum Limit is 500")
            else:
                print("Withdrawal successful!")
            break
        else:
            tries -= 1
            print("Wrong PIN!")
            print(f"Attempts remaining : {tries}")
            if tries == 0:
                print("Card blocked!")
else:
    print("Account is disabled!")


# -------------------- Question 6(a) --------------------
for n in range(1, 21):
    print(n)

for i in range(1, 11):
    print(f"7 x {i} = {7 * i}")

total = 0
for i in range(1, 101):
    total += i
print(total)

for even in range(0, 52, 2):
    print(even)

fruit_list = ['apple', 'banana', 'cherry', 'mango', 'grape']
for index, item in enumerate(fruit_list, start=1):
    print(f"{index}. {item}")


# -------------------- Question 6(b) --------------------
count = 10
while count > 0:
    print(count)
    count -= 1

sum_value = 0
while True:
    val = int(input("Enter a number : "))
    if val <= 0:
        print(f"Sum : {sum_value}")
        break
    sum_value += val

countdown = 10
while countdown >= 0:
    print("Blast off!" if countdown == 0 else countdown)
    countdown -= 1

num = 6
times = 1
while times <= 10:
    print(num)
    num += 6
    times += 1