import random, string
length = 16
chars = string.ascii_letters + string.digits + "!@#$%^&*"
password = "".join(random.choice(chars) for i in range(length))
print("Your strong password is:", password)
