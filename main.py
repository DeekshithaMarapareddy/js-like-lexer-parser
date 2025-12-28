from parser import parser

print("Enter JavaScript-like code (type 'exit' to quit):\n")

while True:
    code = input(">>> ")
    if code.strip().lower() == "exit":
        break
    parser.parse(code)
