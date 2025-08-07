import pyfiglet
message = input("Enter your message: ")
# Generate ASCII art using pyfiglet
ascii_art = pyfiglet.figlet_format(message)
print(ascii_art)
