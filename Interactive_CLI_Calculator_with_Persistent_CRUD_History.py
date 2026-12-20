import time

def tprint(text, delay=0.03):
  text = str(text)
  for letter in text:
    print(letter, end="", flush=True)
    time.sleep(delay)
  print()

def tinput(prompt, delay=0.03):
  for letter in prompt:
    print(letter, end="", flush=True)
    time.sleep(delay)
  return input()

history = []
prev = False

tprint("Hello, Myself Darshan. What's your name ?")
name = tinput("Enter Your First Name: ")
tprint(f"Nice to talk with you {name}, this is my first python project, an interactive calculator!!")
tprint(f"\n Why dont you test it {name}, give it any simple linear equation of your choice to solve \n")

while True:
  result = None

  if prev == False:
    while True:
      try:
        a = float(tinput("Enter First Number of the Equation: "))
        break
      except ValueError:
        tprint("Error: Enter an number !")
  
  while True:
    o = tinput("Enter the operator used in the equation: ")
    if o in ('+','-','*','**','/','//','%'):
      break
    else:
      tprint("Error: Enter an valid Operator !")
      
  while True:
    try:
      b = float(tinput("Enter Second Number of the Equation: "))
      break
    except ValueError:
      tprint("Error: Enter an number !")
  
  tprint("Great equation, now let the calculator solve it!!")
  tprint("...")
  tprint("...")


  match o:
    case '+':
      result = a + b
    case '-':
      result = a - b
    case '*':
      result = a * b
    case '**':
      result = a ** b
    case '/':
      if b == 0:
        tprint("Error: Division by zero not allowed !!")
      else:
        result = (a / b)
    case '//':
      if b == 0:
        tprint("Error: Division by zero not allowed !!")
      else:
        result = int(a // b)
    case '%':
      if b == 0:
        tprint("Error: Division by zero not allowed !!")
      else:
        result = (a % b)
    case _:
      tprint("Error: Choose an valid  operator !!")
  
  if result is not None:    
    tprint(f"Answer of the Following Equation: {a} {o} {b} is: {result}")
    history.append(f"{a} {o} {b} = {result}")

  while True:
    again = tinput("Do you want to test it more ? Yes or No only: ")
    if again.lower() in ('yes','no'):
      break
    else:
      tprint("Error: Yes or No only !!")
      
  if again.lower() != 'yes':
    if not history:
      tprint("\n No valid calculations were made !")
    else:  
      tprint(f"\n {name} Calculation History: \n")
      for item in history:
        tprint(item)

      while True:
        choice = tinput("Do you want to save the calculation history into an .txt file: Yes or No only: ")
        if choice.lower() in ('yes','no'):
          break
        else:
          tprint("Error: Yes or No only !")

      if choice.lower() == 'yes':
        with open('calhistory.txt', 'a') as file:
          file.write(f"\n---{name}'s session ({time.ctime()})---\n")
          for item in history:
            file.write(item + '\n')
        tprint("Calculation Session saved in the calhistory.txt file")

    while True:
      view = tinput("Do you want to see the calculation history: Yes or No only: ")
      if view.lower() in ('yes','no'):
        break
      else:
        tprint("Error: Yes or No only !")

    if view.lower() == 'yes':
      try:
        with open('calhistory.txt', 'r') as file:
          lines = file.readlines()
        if not lines:
          tprint("No saved history!")
        else:
          for index, line in enumerate(lines, start=1):
            tprint(f"{index}. {line.strip()}")

          while True:
            delet = tinput("Do you want to delet an particular line in the file: Yes or No only: ")
            if delet.lower() in ('yes','no'):
              break
            else:
              tprint("Error: Yes or No only !")

          if delet.lower() == 'yes':
            while True:
              try:
                line_num = int(tinput("Enter which line to delete from the file: "))
                if 1 <= line_num <= len(lines):
                  removed = lines.pop(line_num - 1)
                  with open('calhistory.txt','w') as file:
                    file.writelines(lines)
                  tprint(f"Deleted the line: {removed.strip()}")
                  break
                else:
                  tprint(f"Enter the correct number of line, from the range 1 to {len(lines)}")
              except ValueError:
                tprint(f"Error: Enter the correct number of line, from the range 1 to {len(lines)}")
        
      except FileNotFoundError:
        tprint("No saved history")
    
    tprint(f"Thanks {name}, for testing my first project !!")
    break
     
  if again.lower() == 'yes' and result is not None:
    while True:
      reuse = tinput(f"Do you want to perform operation on previous result value: {result}: Yes or No only: ")
      if reuse.lower() in ('yes','no'):
        break
      else:
        tprint("Error: Yes or No only !")
      
    if reuse.lower() == 'yes':
      a = result
      prev = True
    else:
      prev = False
  else:
    prev = False
    
    
    

