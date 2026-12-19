import os

print("\n===== WELCOME TO PYTHON =====\n")
ask = input("What is your name? -->  ").title()
print("Good day,", ask, "! Come and learn python with me!")


def act1():
    print("Gabrielle R. Laguerta\nGabrielle R. Laguerta\nGabrielle R. Laguerta\nGabrielle R. Laguerta\nGabrielle R. Laguerta\nGabrielle R. Laguerta\nGabrielle R. Laguerta\nGabrielle R. Laguerta\nGabrielle R. Laguerta\nGabrielle R. Laguerta\nBachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n")

def act2():
    print("Hello World and Hello Madlang People Mabuhay")

def act3():    
    # integer variable 
    birthYear = 2008

    # float variable
    myHeight = 149.86

        # string variable 
    myGender = "female"

    # boolean variable 
    isFemale = True

    print("I was born in", birthYear)
    print("My bheight in centimeters is", myHeight)
    print(myHeight, "is my height in centimeters")
    print("I am a", myGender, "student")

def act4():
    # escape sequence
    #\n - new line
    #\t - tabs space
    #\r - carriage return 
    #\\ - insert slash
    #\b - back space
    #\ is different from /

    motto = "The quick brown \rfox jumps over the \b\b\b\blazy dog. \n\t\t\t\t\"A negative mind will never give you a positive life.\""

    print(motto)

def act5():   
    # escape sequence
    #\n - new line
    #\t - tabs space
    #\r - carriage return 
    #\\ - insert slash
    #\b - back space
    #\ is different from /

    motto = "The quick brown \rfox jumps over the \b\b\b\blazy dog. \n\t\t\t\t\"A negative mind will never give you a positive life.\""

    print(motto) 

def act6():
    name = input("What is your name?: ")

    print("Hello,",name, ", how are you doing today?")

def act7():
    #Assignment Operator
    # eval = determine if it's a float or integer 

    total = 0

    n1 = eval(input("Enter a number --> "))
    total += n1

    n2 = eval(input("Enter a number --> "))
    total -= n2

    n3 = eval(input("Enter a number --> "))
    total *= n3

    n4 = eval(input("Enter a number --> "))
    total /= n4

    n5 = eval(input("Enter a number --> "))
    total += n5

    n6 = eval(input("Enter a number --> "))
    total += n6

    n7 = eval(input("Enter a number --> "))
    total *= n7

    n8 = eval(input("Enter a number --> "))
    total /= n8

    n9 = eval(input("Enter a number --> "))
    total += n9

    n10 = eval(input("Enter a number --> "))
    total -= n10

    print("The total is --> ", total)

def act8():
    hobbies = " "

    h = input("What are your hobbies? --> ")
    hobbies += h + ", "

    h = input("What else? --> ")
    hobbies += h + ", "

    h = input("What else? --> ")
    hobbies += h + ", "

    print("My hobbies are", hobbies)

def act9():
    x = 15
    y = 10

    text1 = "python" 
    text2 = "Python"

    #1
    print( x > y )
    #2
    print( x == y )
    #3 
    print( x != y )
    #4
    print( x <= y )
    #5
    print( x > y )
    #6
    print( text1 == text2 )
    #7
    print( text1 != text2 )

def act10():
    #Logical Operators
    a = 15
    b = 30
    c = 5

    print( a < b or c < a )
    print( c < a and a > b )
    print( b < a and c < b )
    print( b < a and c < b )
    print( a == c or c < b and b < a )
    print( b > a or c < a and a > c )

def act11():
    username = "gabo"
    password = "gabby08"

    user = input("Enter username --> ")
    p = input("Enter password --> ")

    if user == username and p == password :
	    print("ACCESS GRANTED")
    else:
	    print("ACCESS DENIED")

def act12():
    import getpass

    username = "gabo"
    password = "gabby08"

    user = input("Enter username --> ")
    p = getpass.getpass("Enter password --> ")

    if user == username and p == password :
	    print("ACCESS GRANTED")
    else:
	    print("ACCESS DENIED")

def act13():
    #if elif else
    age = int(input("Input age --> "))

    if age >= 1 and age <= 5 :
	    print("INFANT")

    elif age >= 6 and age <= 12 :
	    print("KID")

    elif age >= 13 and age <= 19 :
	    print("TEENAGER")

    elif age >= 20 and age <= 29 :
	    print("EARLY ADULTHOOD")

    elif age >= 30 and age <= 45 :
	    print("ADULT")

    elif age >= 46 and age <= 59 :
	    print("ADVANCE ADULT")

    elif age >= 60 and age <= 150 :
	    print("SENIOR")

    else:
	    print("INVALID")

def act14():
    age = int(input("Enter you age --> "))
    is_employed = bool(input("Are you employed? (True/False) --> "))
    credit_score = int(input("What is your current credit score? --> "))
    annual_income = float(input("How much is your annual income? --> "))
    has_collateral = bool(input("Do you have any collateral? (True/False) --> "))

    base_rate = 0.0

    if age >= 21 and is_employed ==True:
        print("Application pass baseline requirement.")
        if credit_score >= 750: #tier 1
            base_rate = 5.0
            print("You have a high credit score.")
            if annual_income >= 100000 :
                base_rate = 4.5
                print("Loyalty discount applied. Your final rate is", base_rate)

        elif credit_score >= 600 and credit_score <= 750:
            if has_collateral == True:
                base_rate = 7.0
                print("Your base rate was reduced to", base_rate)

            elif annual_income < 40000:
                    base_rate = 9.5 
                    print("Your base rate is increased to", base_rate)  

            if credit_score < 600:
                if is_employed == True and has_collateral == True:
                    print("Rejected: Credit score too low.")
    else:
        print("Rejected: Fails baseline criteria.")     

def act15():
    #loops
    for number in range(100):
        print("HELLO, WORLD!")

def act16():
    #loops
    for number in range(11):
        print(number, "- HELLO, WORLD!")

    print("=====================================")

    for bilang in range(0, 101, 5):
        print(bilang)

def act17():
    for number in range(0, 21, 1):
        print(number, end=" ")

def act18():
    for number in range(20, 0, -1):
        for bilang in range(1, 21, 1):
            print(bilang, end=" ")
        print("yohoo, dito ang tingin!")    

def act19():
    for number in range(1, 11):
        for bilang in range(1, number + 1):
            print("*", end=(" "))
        print("")    

def act20():
    import getpass

    u = "gab"
    p = "huehue"

    isLogin = False

    while isLogin == False:

        user = input("Enter you username -->  ")
        pword = getpass.getpass("Enter you password -->  ")

        if user == u and pword == p:
            print("LOGIN SUCCESSFULLY!")

        else:
            print("LOGIN FAILED.")
            isLogin == False
            continue

        print("WELCOME, ", u, "!")
        break      

def act21():
    sum = 0

    t = True

    while t == True:
        n = int(input("Enter a number -->  "))
        if n == 0:
            print("LOOP TERMINATED.")
            print("The total sum is --> ", sum)
            t == False 
            break

        else:
            print("The current sum is --> ", sum)
            sum += n
            t == True
            continue    

def act22():
    #lists
    fruit_basket = []

    fruit_basket = ["manga", "orens", "apple", "saging", "ubas", "watermelon"]
    print(fruit_basket)

    #list functions
    fruit_basket.append("kiwi")
    fruit_basket.append("chico")
    fruit_basket.append("melon")
    fruit_basket.append("pineapple")
    fruit_basket.append("tsesa")
    print(fruit_basket)

    fruit_basket.insert(1, "papaya")
    print(fruit_basket)

    fruit_basket.pop()
    fruit_basket.pop()
    fruit_basket.pop()
    fruit_basket.pop(4)
    print(fruit_basket)

    fruit_basket.remove("apple")
    print(fruit_basket)

def act23():
    shonen = []
    isekai = []
    fantasy = []
    adventure = []
    thriller = []

    while True:
        ans = input("Do you watch ANIME? (yes/no) -->  ").lower()

        if ans == "yes":
            print("What kind of ANIME do you watch or read? -->  ")
            print("1 shonen\n2 isekai\n3 fantasy\n4 adventure\n5 thriller")

        else:
            break    

            choice = int(input("Input -->  "))

            if choice == 1:
                print("SHONEN")
                title = input("Please input the title of the ANIME -->  ")
                shonen.append(title)
                print("List of SHONEN")
                print(shonen)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break

            elif choice == 2:
                print("ISEKAI")
                title = input("Please input the title of the ANIME -->  ")
                isekai.append(title)
                print("List of ISEKAI")
                print(isekai)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break      

            elif choice == 3:
                print("FANTASY")
                title = input("Please input the title of the ANIME -->  ")
                fantasy.append(title)
                print("List of FANTASY")
                print(fantasy)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break   

            elif choice == 4:
                print("ADVENTURE")
                title = input("Please input the title of the ANIME -->  ")
                adventure.append(title)
                print("List of ADVENTURE")
                print(adventure)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break       
                
            elif choice == 5:
                print("THRILLER")
                title = input("Please input the title of the ANIME -->  ")
                thriller.append(title)
                print("List of THRILLER")
                print(thriller)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break                  

            else:
                print("INVALID ANSWER.")

def act24():
    #JEEPNEY SIMULATOR (Interactive)

    route = ["Terminal", "Perez Park", "Pacific Mall"]
    passengers = []
    SEATS = 6
    FARE = 13
    total = 0

    while True:
        print()
        print("Sakay:", passengers)
        print(len(passengers), "of", SEATS, "seats")
        print("1 Sakay 2 Priority seat 3 Para po!")
        print("4 Baba sa pinto 5 Baba")
        print("6 Seat check 7 Balikan 8 Exit")
        choice = input("Choice: ")

        if choice == "1":
            if len(passengers) == SEATS:
                print("Puno na!")
            else:
                name = input("Name: ")
                passengers.append(name)
                total = total + FARE    
                print(name, "boarded at the back.")

        elif choice == "2":
            if len(passengers) == SEATS:
                print("Puno na!")
            else:
                name = input("Name: ")
                passengers.insert(0, name)
                total = total + FARE
                print(name, "took the priority seat.")

        elif choice == "3":
            name = input("Who is getting off? ")
            if name in passengers:
                passengers.remove(name)
                print(name, "got off. Ingat!")
            else:
                print(name, "is not on this jeep.")

        elif choice == "4":
            if len(passengers) == 0:
                print("This jeep is empty.")
            else:
                left = passengers.pop()
                print(left, "got off at the door.")

        elif choice == "5":
            if len(passengers) == 0:
                print("This jeep is empty.")
            else:
                front = passengers.pop(0)
                print(front, "got off at the front.")

        elif choice == "6":
            for i in range(len(passengers)):
                print("Seat", i + 1, passengers[i])

        elif choice == "7":
            route.reverse()
            print("Route: ", route)

        elif choice == "8":
            print("Total fare today: ", total) 
            break 

        else:
            print("Invalid choice.")           

def act25():              
    #numbers
    def numbers(size):
        for x in range(size):
            for y in range(size, 0, -1):
                print("*", end=" ")
            print() 

    numbers(5)           
    numbers(10)
    numbers(20)

    #SUM
    def sum(x, y):
        return x+y

    print(sum(5, 10))
    print(sum(20, 10))
    print(sum(5, 5))

    #box
    def box(size):
        for x in range(size + 1):
            for y in range(size + 1):
                if x == 0 or x == size or y == 0 or y == size:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()        

    box(5)
    box(5)


    #myFactorial
    def my_factorial(number):
        fact = 1
        for x in range(number, 0, -1):
            fact *= x
        return fact 

    print(my_factorial(10))

def act26():
    from activity25 import numbers
    from activity25 import sum
    from activity25 import box
    from activity25 import my_factorial
    import os

    while True:
        print("MINI MENU")
        print("Select an option: ")
        print("1 - Numbers\n2 - Sum\n3 - Box\n4 - My Factorial\n5 - Exit")
        choose = int(input("What is your choice? -->  "))

        if choose == 1:
            os.system("cls")
            print("Numbers")
            size = int(input("Input number size -->  "))
            numbers(size)
            continue

        elif choose == 2:
            os.system("cls")
            print("Sum")
            num1 = int(input("Input the first number? -->  "))
            num2 = int(input("Input the second number? -->  "))
            print("The sum is", sum(num1, num2))
            continue    

        elif choose == 3:
            os.system("cls")    
            print("Box")
            size = int(input("Input box size -->  "))
            box(size)
            continue    

        elif choose == 4:
            os.system("cls")
            print("My Factorial")
            number = int(input("Input number? -->  "))
            print("The factorial of", number, "is", my_factorial(number))
            continue    

        elif choose == 5:
            os.system("cls")
            print("SYSTEM EXIT")
            break

    else:
        print("INVALID CHOICE")
       

#Code Challenges
def codec1():
    
    diamond = "\t\t\t\t\t\t\t\t\t\t\t\t\t*\n\n\t\t\t\t\t\t\t\t\t\t\t\t*\t\t*\n\n\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*\n\n\t\t\t\t\t\t\t\t\t\t*\t\t  Hi! my name is   \t\t*\n\n\t\t\t\t\t\t\t\t\t*\t\t     \\\"GABRIELLE R. LAGUERTA\"\\ \t\t\t*\n\n\t\t\t\t\t\t\t\t\t\t*\t\t\t\t\t\t*\n\n\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*\n\n\t\t\t\t\t\t\t\t\t\t\t\t*\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"

    print(diamond)

def codec2():
    money = 10415

    thousand = money//1000
    money1 = (money%1000)//500
    money2 = (money%500)//200
    money3 = (money%200)//100 
    money4 = (money%100)//50
    money5 = (money%50)//20
    money6 = (money%20)//10
    money7 = (money%10)//5
    money8 = (money%5)//1

    print("You have a balance of", money)
    print("1000 =", thousand)
    print("500 =", money1)
    print("200 =", money2)
    print("100 =", money3)
    print("50 =", money4)
    print("20 =", money5)
    print("10 =", money6)
    print("5 =", money7)
    print("1 =", money8)

def codec3():
    #inputs

    name = input("Enter you name: --> ")
    item = input("Type of item: --> ")
    is_fragile = bool(input("Is the item fragile? (yes/no) --> ") == "yes")
    weight = float(input("Weight in kilograms: --> "))
    distance = float(input("Distance in kilometers: --> "))
    is_express = bool(input("It is rush? (yes/no) --> ") == "yes")
    is_international = bool(input("Is it international? (yes/no) --> ") == "yes")

    #calculation base cost

    base_cost = (weight * 2.50) + (distance * 0.15)

    #evaluate pricing tiers

    if weight <= 2 and distance <= 100 and not is_express and not is_international:
	    total = 0

    elif is_express and is_international:
	    total = (base_cost * 1.40) + 50

    elif weight > 20 and is_express or is_international:
	    total = (base_cost * 1.20) + 25

    elif weight > 30 or distance > 1000:
	    total = base_cost + 30

    else:
	    total = base_cost

    shipping_fee = total - base_cost

    print("Sender:", name)
    print("Item:", item)
    print("Fragile:", is_fragile)
    print("Weight:", weight)
    print("Distance:", distance)
    print("Express:", is_express)
    print("International:", is_international)
    print("Base Cost: PHP", base_cost)
    print("Shipping Fee: PHP", shipping_fee)
    print("Total/Expected Output: PHP", total)

def codec4():
    #code challenge 4 loops
    for asterisk in range(7, 0, -1):
        for number in range(1, asterisk + 1):
            print("*", end=(" "))
        print("")
    for bilang in range(1, 6, 1):    
        for count in range(1, bilang + 1):
            print(bilang, end=" ")
        print("") 

def codec5():
    size = int(input("input size of x "))
    for x in range(size):
        for y in range(size):
            if x + y == size-1 or y==x:
                print("*", end="")
            else:
                print(" ", end="")
        print()   

def codec6():
    size = int(input("Enter size -->  "))

    n = 1
    for x in range(5):
        for y in range(x+1):
            print(n, end=" ")
            n += 1
        print()   

def codec7():
    size = int(input("Enter size of diamond -->  "))

    for x in range(size):
        d = abs(x - size // 2)
        for y in range(size):
            if y >= d and y <= size - 1 - d and (y - d) % 2 == 0:
                print("*", end=" ")
            else: 
                print(" ", end=" ")
        print()                 

def function_builder():
    print("\n--- Build Your Own Function ---")
    func_name = input("1. Name your function (e.g., say_hi): ")
    param = input("2. Enter one input variable (e.g., name): ")
    action = input("3. What should it print? (e.g., Welcome!): ")

    print("\nHere is your custom Python function:\n")
    print(f"def {func_name}({param}):")
    print(f"    print('{action}', {param})")
    print(f"\n# To use it, type: {func_name}('Alex')")
    

while True: 
    print("\n===== MINI MENU =====\n\nCHOOSE A TOPIC")
    print("\n[1] - Print Statement\n[2] - Variables\n[3] - Escape Sequence\n[4] - Operators\n[5] - Conditionals\n[6] - Loops\n[7] - Lists\n[8] - Functions\n[9] - Activities\n[10] - Code Challenges\n[0] - Exit")
    choose = int(input("Choose a number! -->  "))
    os.system('cls')       


    #Main Menu
    if choose == 1: #Print Statements
        while True:

            print("\n\t PRINT STATEMENT \t\t\n\n===== SUB MENU =====\n\n[1] - Definition\n[2] - Example\n[3] - Try it yourself!\n[4] - Back to menu")
            sub1 = int(input("Where do you want to start? -->  "))

            if sub1 == 1:
                print("\nDEFINITION\n\n- A built-in function that displays texts, variables, or other values on the screen.")   

            elif sub1 == 2:
                print("\nEXAMPLE\n\n\"print('Hello, World!')\"\n\n(For more examples, check Activities [8])")

            elif sub1 == 3:
                print("\nTRY IT YOURSELF!")
                tt = input("Now, type what you want to print:  ")
                print("You type:", tt)
                print("Output:", tt)

            elif sub1 == 4:
                break    

    else:
            print("Choose a number within the range.")
                

    if choose == 2: #Variables
        while True:

            print("\n\t VARIABLES \t\t\n\n===== SUB MENU =====\n\n[1] - Definition\n[2] - Example\n[3] - Try it yourself!\n[4] - Back to menu")
            sub2 = int(input("Where do you want to start? -->  "))

            if sub2 == 1:
                print("\nDEFINITION\n\n- A name container used to store data values in memory.")

            elif sub2 == 2:
                print("\nEXAMPLE\n\nString (text) - name = \"Gab\"\nInteger (whole number) - age = 18\nFloat (decimal number) - price = 13.30\nBoolean (true or false) - is_Active = True\nPrinting Variables - print(name)\n\n(For more examples, check Activities [8])") 

            elif sub2 == 3:
                print("\nTRY IT YOURSELF!")
                st = input("Enter your string: -->  ")
                intg = int(input("Enter your integer: -->  "))
                flt = float(input("Enter your float: -->  "))
                bools = input("Make your sample statement: -->  ")

                print("\n\tOUTPUT\n\nYour string: ", st, "\nYour integer: ", intg, "\nYour float: ", flt, "\nYour boolean statement: ", bools)

            elif sub2 == 4:
                break    

            else:
                print("Choose a number within the range.")

    if choose == 3:     
        while True:
            print("\n\t ESCAPE SEQUENCE \t\t\n\n===== SUB MENU =====\n\n[1] - Definition\n[2] - Example\n[3] - Try it yourself!\n[4] - Back to menu")
            sub21 = int(input("Where do you want to start? -->  "))

            if sub21 == 1:
                print("\nDEFINITION\n\n- Is a combination of a backlash (\\) followed by one or more characters inside a string literal to represent special characters that are otherwise difficult or impossible to type directly.")  
                print("\nNew Line (\\n) - Moves the text to a new line.\nHorizontal Tab (\\t) - Inserts a tab space.\nCarriage Return (\\r) - Moves the cursor to the start of the line.\nBackspace (\\b) - Deletes the preceeding character.\nSingle Quote (\\') - Displays quotation mark")
            elif sub21 == 2:
                print("\nEXAMPLE\n\nmotto = \"The quick brown \rfox jumps over the \\b\\b\\b\\blazy dog.\\n\\t\\t\\t\\t\"A negative mind will never give you a positive life.\\")
                print("\nOutput:\nmotto = \"The quick brown \rfox jumps over the \b\b\b\blazy dog. \n\t\t\t\t\"A negative mind will never give you a positive life.\"")

            elif sub21 == 3:
                print("\nTry it yourself!\n\nUse any type of escape sequence on your sentence.")
                es = input("Try:\n")
                
                try:
                    formatted_es = es.encode('utf-8').decode('unicode_escape')
                    print("\nOutput:\n" + formatted_es)

                except Exception:
                    print("\nOutput:\n" + es)   

            elif sub21 == 4:
                break         
                

    if choose == 4: #Operators
        while True:

            print("\n\t OPERATORS \t\t\n\n=====SUB MENU =====\n\n[1] - Definition\n[2] - Example\n[3] - Try it yourself!\n[4] - Back to menu")
            sub3 = int(input("Where do you want to start? -->  "))

            if sub3 == 1:
                print("\nDEFINITION\n\n- Are special symbols or keywords used to perform math, compare values, and combine conditions.")
                print("\nARITHMETIC OPERATORS: Used for basic mathematicl calculations.\n\n+ Addition\n- Subtraction\n* Multiplication\n/ Division\n// Floor Division (drops th decimal\n% Modulus (returns the remainder)\n** Exponentation")
                print("\nASSIGNMENT OPERATORS: Used to assign or update values in a shorterway.\n\n+=\n-=\n*=")
                print("\nCOMPARISON OPERATORS: Used to combine two values, always returning a Boolean (true or false).\n\n== Equal to\n!= Not equal to\n> Greater than\n>= Greater than or equal to\n< Less than\n<= Less than or equal to")
                print("\nLOGICAL OPERATORS: Used to combine multiple true or false checks, often inside if statements.\n\nand - True if both are true\nor - True if at lest one is true\nnot - Reverse the result")    
                print("\nADDITIONAL: Expression is a combination of values, variables, and operators that produces a result.")  

            elif sub3 == 2:
                print("\nEXAMPLE\n\nArithmetic Operator:\na = 2\nb = 10\na + b\na - b\na * b\na / b\na // b\na % b\na ** b\n\nAssignment Operator:\nscore = 20\nscore += 5\nscore -= 2\nscore *= 7\n\nComparison Operator:\nx = 10\ny = 2\n\nx == y\nx != y\nx > y\nx < y\nx >= y\nx <= y\n\nLogical Operator:\nage >= 20 and is_Female\nage < 10 or is_Male\nnot is_Male\n\n(For more examples, check Activities [8])")     

            elif sub3 == 3:
                print("\nTry it yourslef!")
                a = int(input("Enter your first number -->  "))
                b = int(input("Enter your second number -->  "))
                op = int(input("Choose an Arithmetic Opertor: \n[1] Addition\n[2] Subtraction\n[3] Multiplication\n[4] Division\n[5] Floor Division\n[6] Modulus\n[7] Exponentation\n --> "))
                print("Your numbers:\na = ", a, "\nb = ", b)

                if op == 1:
                    print(a, "+", b, "=", a + b)

                elif op == 2:
                    print(a, "-", b, "=", a - b)    

                elif op == 3:
                    print(a, "*", b, "=", a * b)  

                elif op == 4:
                    print(a, "/", b, "=", a / b)      

                elif op == 5:
                    print(a, "//", b, "=", a // b)

                elif op == 6:
                    print(print(a, "%", b, "=", a % b)) 

                elif op == 7:
                    print(a, "**", b, "=", a ** b)           

                else:
                    print("Please choose within the choices.")

                continue


            elif sub3 == 4:
                break    

            else:
                print("Choose a number within the range.")    

    if choose == 5: #Conditional Statements
        while True:

            print("\n\t CONDITIONALS \t\t\n\n===== SUB MENU =====\n\n[1] - Definitions\n[2] - Example\n[3] - Try it yourself!\n[4] - Back to menu")
            sub4 = int(input("Where do youn want to start? -->  "))

            if sub4 == 1:
                print("\nDEFINITION\n\n- conditionals (if/elif/else) let your program make decisions and ru blocks of code depending on wheter a condition to True or False.\n\nif - Checks the first condition.\nelif (else if) - Checks another condition if the previous ones were False.\nelse - Acts as a fallback if none of the above conditions are True.\n\nNOTE! Yoou can have as many elif blocks as you need")

            elif sub4 == 2:
                print("\nEXAMPLE\n\nage = 18\nhas_ticket\n\nif age >= 18 and has_ticket:\n\tprint('Welcome to the concert!')\nelif age  < 18 and has_ticket:\n\tprint('You need an adult to enter.')\nelse:\n\tprint('Please buy a ticket first')\n\n(For more examples, check Activities [8])")

            elif sub4 == 3:
                print("\nTry it yourself!")
                put1 = input("Enter your first condition -->  ")
                p1 = input("What should it print? -->  ")
                put2 = input("Enter your second condition -->  ")
                p2 = input("What should it print? -->  ")
                put3 = input("For your final condition --> (space) ")
                p3 = input("What should it print? -->  ")

                print("Here's your first conditioanl statement!: ")
                print("if", put1, ":", "\n\tprint(\'", p1, "\')", "\nelif ", put2, ":", "\n\tprint(\'", p2, "\')", "\nelse:", put3, "\n\tprint(\'", p3, "\')")

            elif sub4 == 4:
                break    

            else:
                print("Choose a number within the range.")

    if choose == 6: #Loops
        while True:

            print("\n\t LOOPS \t\t\n\n===== SUB MENU =====\n\n[1] - Definition\n[2] - Examples\n[3] - Try it yourself!\n[4] - Back to menu")
            sub5 = int(input("Where do you want to start? -->  "))

            if sub5 == 1:
                print("\nDEFINITION\n\n- In Python, there are two types of loops:\n1. For loops\n- A loop iterates over a sequence (like a list, string, or range of numbers) and runs once every item. Use this when you know how many items you want to loop.\n\n2. While loops\n- A loop repeats a bl9=ock of code as long as a specific condition remains True. Use this when you don't know ahead of time how many iterations you need.\n\nADDITIONAL!:\n\nbreak - Stops the loop completely and exits immediately.\ncontinue - Skips the rest of the current iteration and jumps to the next one.\n\nrange - Generates numbers starting from 0 up to -but not including- the stop number.(start, stop, step)")

            elif sub5 == 2:
                print("\nEXAMPLE\n\nfor loops:\n\nfor number in range(11):\n\tprint(number, \"- HELLO, WORLD\")\n\nOutput: HELLO, WORLD\nHELLO, WORLD\nHELLO, WORLD\nHELLO, WORLD\nHELLO, WORLD\nHELLO, WORLD\nHELLO, WORLD\nHELLO, WORLD\nHELLO, WORLD\nHELLO, WORLD\t\t#Iterating over a list\n\nwhile loop:\n\ncount = 1\n\nwhile count >= 5:\n\tprint(count)\n\tcount += 1\n\nOutput1\n2\n3\n4\n5\n\n(For more examples, check Activities [8])")    

            elif sub5 == 3:
                print("\nTry it yourself!")
                code = input(" Make your own code and paste in here: ")
                

            else:
                break    

    if choose == 7: #Lists
        while True:

            print("\n\t LISTS \t\t\n\n===== SUB MENU =====\n\n[1] - Definition\n[2] - Example\n[3] - Try it yourself!\n[4] - Back to menu")
            sub6 = int(input("Where do you want to start? -->  "))

            if sub6 == 1:
                print("\nDEFINITION\n\n- A series of names, items, or pieces of information written or grouped together, or the act of creating or adding to that series. ")

            elif sub6 == 2:
                print("\nEXAMPLE\n\nfruit_basket = []\n\nfruit_basket = ['apple', 'banana', 'orange']\n\tprint(fruit_basket)\n\n['apple', 'banana', 'orange']\t#Output\n\n(For more examples, check Activities [8])")

            elif sub6 == 3:
                print("\nTry it yourself!")
                var = input("Input you variable (e.g. names, color) -->  ")
                ins = input("Input what you want inside your list (input as many as you like!)\n\nDO NOT FORGET TO PUT QUOTATION MARKS AND COMMA EVERY AFTER YOUR LIST\n\nYour list:  ")
                print(var, "=", ins)

            else: 
                break    

    if choose == 8: #Functions
        while True:

            print("\n\t FUNCTIONS \t\t\n\n===== SUB MENU =====\n\n[1] - Definition\n[2] - Example\n[3] - Try it yourself!\n[4] - Back to menu")
            sub7 = int(input("Where do you want to start? -->  "))

            if sub7 == 1:
                print("\nDEFINITION\n\n- A reusable, named block of code that performs a specific task and runs only when called.")

            elif sub7 == 2:
                print("\nEXAMPLE\n\ndef greet(name)\t\t#define the function\n\tmessage = f\"Hello, {name}!\"\n\treturn message\n\ngreeting = greet(\"Alex\")\t\t#call the function\nprint(greeting)\t\t# Output: Hello, Alex!")    

            elif sub7 == 3:
                while True:
                    print("\nTry it yourself!")    
                    print("[1]. Build a Python Function")
                    print("[2]. Exit")
                    choice = int(input("Choose an option (1-2): "))

                    if choice == 1:
                        function_builder()
                    elif choice == 2:
                        print("Goodbye!")
                        break
                    else:
                        print("Invalid choice, try again.") 

            else: 
                break               


    #Activitites 1 - 26
    if choose == 9:
        while True:
            print("SELECT FROM THE FOLLOWING ACTIVITIES:")
            print("Activity 1 [1]")
            print("Activity 2 [2]")
            print("Activity 3 [3]")
            print("Activity 4 [4]")
            print("Activity 5 [5]")
            print("Activity 6 [6]")
            print("Activity 7 [7]")
            print("Activity 8 [8]")
            print("Activity 9 [9]")
            print("Activity 10 [10]")
            print("Activity 11 [11]")
            print("Activity 12 [12]")
            print("Activity 13 [13]")
            print("Activity 14 [14]")
            print("Activity 15 [15]")
            print("Activity 16 [16]")
            print("Activity 17 [17]")
            print("Activity 18 [18]")
            print("Activity 19 [19]")
            print("Activity 20 [20]")
            print("Activity 21 [21]")
            print("Activity 22 [22]")
            print("Activity 23 [23]")
            print("Activity 24 [24]")
            print("Activity 25 [25]")
            print("Activity 26 [26]")
            print("----EXIT---- [0]")


            choice = int(input("Enter The Activity Number:  "))
     
            if choice == 1:
                act1()
            elif choice == 2:
                act2()
            elif choice == 3:
                act3()
            elif choice == 4:
                act4()
            elif choice == 5:
                act5()
            elif choice == 6:
                act6()
            elif choice == 7:
                act7()
            elif choice == 8:
                act8()
            elif choice == 9:
                act9()
            elif choice == 10:
                act10()
            elif choice == 11:
                act11()
            elif choice == 12:
                act12()
            elif choice == 13:
                act13()
            elif choice == 14:
                act14()
            elif choice == 15:
                act15()
            elif choice == 16:
                act16()
            elif choice == 17:
                act17()
            elif choice == 18:
                act18()
            elif choice == 19:
                act19()
            elif choice == 20:
                act20()
            elif choice == 21:
                act21()
            elif choice == 22:
                act22()
            elif choice == 23:
                act23()
            elif choice == 24:
                act24()
            elif choice == 25:
                act25()
            elif choice == 26:
                act26()
            elif choice == 0:
                break
            else:
                print("OPTION NOT INCLUDED")
            print("\n\n")
              
        
    #Code Challenges
    if choose == 10:
        while True:
            print("SELECT FROM THE FOLLOWING CODE CHALLENGES:")
            print("Code Challenge 1 [1]")
            print("Code Challenge 2 [2]")
            print("Code Challenge 3 [3]")
            print("Code Challenge 4 [4]")
            print("Code Challenge 5 [5]")
            print("Code Challenge 6 [6]")
            print("Code Challenge 7 [7]")
            print("------EXIT------ [0]")


            choice = int(input(" Enter Code Challenge Number:  "))

            if choice == 1:
                codec1()
            elif choice == 2:
                codec2()
            elif choice == 3:
                codec3()
            elif choice == 4:
                codec4()
            elif choice == 5:
                codec5()
            elif choice == 6:
                codec6()
            elif choice == 7:
                codec7()
            elif choice == 0:
                os.system('cls')
                break
            else:
                print("OPTION NOT INCLUDED")
            print("\n\n")

    elif choose == 0:
        print("THANK YOU FOR USING THIS MENU! UNTIL NEXT TIME.")
        break  

    else:
        print("Please choose an available number.")   

    
     
                

         
    
                  

    





    




   



















    
   





