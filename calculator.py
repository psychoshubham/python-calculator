import os
import colorama 
from colorama import Fore, Back, Style
colorama.init(autoreset=True)

# CLEAR TERMINAL FOR WINDOWS AND LINUX BASED OS
def clear_func():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

# TAKING TWO NUMBER INPUT        
def input_num():
    global num1, num2
    num1 = int(input(f"{Fore.GREEN}Enter First Number :"))
    num2 = int(input(f"{Fore.GREEN} Enter second Number :"))

#  ADDITION FUNCTION    
def addition():
    input_num()
    result = num1 + num2
    print(f"{Fore.YELLOW}Sum of {Fore.RED}{num1} {Fore.YELLOW}and {Fore.RED}{num2} {Fore.YELLOW}is {Fore.CYAN}{result}")

#  SUBTRACTION FUNCTION    
def subtraction():
    input_num()
    result = num1 - num2
    print(f"{Fore.YELLOW}Difference of {Fore.RED}{num1} {Fore.YELLOW}and {Fore.RED}{num2} {Fore.YELLOW}is {Fore.CYAN}{result}")

#  MULTIPLICATION FUNCTION
def multiplication():
    input_num()
    result = num1 * num2
    print(f"{Fore.YELLOW}Multiplication of {Fore.RED}{num1} {Fore.YELLOW}and {Fore.RED}{num2} {Fore.YELLOW}is {Fore.CYAN}{result}")

#  DIVISION FUNCTION
def Division():
    input_num()
    result = num1 / num2
    print(f"{Fore.YELLOW}Division of {Fore.RED}{num1} {Fore.YELLOW}and {Fore.RED}{num2} {Fore.YELLOW}is {Fore.CYAN}{result}")

clear_func()

LOGO = (
    Fore.GREEN + """
.----.  .--.  .-.   .----..-. .-..-.     .--. .-----. .---. .---. 
| }`-' / {} \ } |   | }`-'| } { |} |    / {} \`-' '-'/ {-. \} }}_}
| },-./  /\  \} '--.| },-.\ `-' /} '--./  /\  \ } {  \ '-} /| } \ 
`----'`-'  `-'`----'`----' `---' `----'`-'  `-' `-'   `---' `-'-' """ + Style.RESET_ALL)

print(LOGO)

print(F"""{Fore.CYAN}
_____________________________________________
|           SIMPLE CALCULATOR               |
|-------------------------------------------|
| AUTHOR    : SHUBHAM YADAV                 |
| GITHUB    : SHUBHUSHUBHU99                |
| INSTAGRAM : SHUBHUSHUBHU99                |
|___________________________________________|    
      """)

# MAIN MENU
print(f"""
{Fore.RED}[{Fore.YELLOW}1{Fore.RED}] {Fore.GREEN}ADDITION
{Fore.RED}[{Fore.YELLOW}2{Fore.RED}] {Fore.GREEN}SUBTRACTION
{Fore.RED}[{Fore.YELLOW}3{Fore.RED}] {Fore.GREEN}MULTIPLICATION
{Fore.RED}[{Fore.YELLOW}4{Fore.RED}] {Fore.GREEN}DIVISION
{Fore.RED}[{Fore.YELLOW}5{Fore.RED}] {Fore.GREEN}EXIT
      """)

choice = int(input(f"{Fore.YELLOW}Enter Your Choice :")) # ASKING FOR CHOICE

if choice == 1:
    addition() # calling addition function
elif choice == 2:
    subtraction() # calling subtraction function
elif choice == 3:
    multiplication() # calling subtraction function
elif choice == 4:
    Division() # calling division function
elif choice == 5:
    os.system("exit") # exit from the code
else:
    print(f"{Fore.RED}You have entered invalid parameter")
