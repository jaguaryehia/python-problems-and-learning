# Personalized Greeting Application
def personalized_greeting(name):
    return f"Hello, {name}! Welcome to our application."
     
# Input from user
user_name = input("Enter your name: ")
     
# Generate and display greeting
greeting = personalized_greeting(user_name)
print(greeting)