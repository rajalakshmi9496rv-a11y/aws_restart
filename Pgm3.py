first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")



full_name = first_name + " " + last_name


print(f"\nHello, {}! Welcome to Python Programming".format(full_name)


greeting = "It's nice to meet you, {}!".format(full_name)
print(greeting)


print("Your name in uppercase:", full_name.upper())
print("Your name in lowercase:", full_name.lower())
print("Number of characters in your name:", len(full_name))