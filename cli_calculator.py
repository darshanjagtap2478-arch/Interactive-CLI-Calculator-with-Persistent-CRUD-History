import math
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
name = tinput("Enter Your Name: ")
tprint(f"Nice to meet you {name}, this is my first python project, an interactive calculator!!")
tprint(f"\nWhy dont you test it {name}, give it any simple equation to solve \n")

while True:
  result = None

  if prev == False:
    while True:
      try:
        a = float(tinput("Enter First Number of the Equation: "))
        if math.isfinite(a) == True:
          break
        else:
          tprint("Error: Enter a finite number!")
      except ValueError:
        tprint("Error: Enter a number !")
  
  while True:
    o = tinput("Enter the operator used in the equation: ")
    if o in ('+','-','*','**','/','//','%'):
      break
    else:
      tprint("Error: Enter a valid Operator !")
      
  while True:
    try:
      b = float(tinput("Enter Second Number of the Equation: "))
      if math.isfinite(b) == True:
        break
      else:
        tprint("Error: Enter a finite number !")
    except ValueError:
      tprint("Error: Enter a number !")
  
  tprint("Great equation, now let it solve!!")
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
      try:
        temp = a ** b
        if isinstance(temp, complex):
          tprint("Error: Negative base with fractional exponent is not supported!")
        else:
          result = a ** b
      except OverflowError:
        tprint("Error: Result value is too large to store")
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
      tprint("Error: Choose a valid  operator !!")
  
  if result is not None:    
    tprint(f"Result: {a} {o} {b} is: {result}")
    history.append(f"{a} {o} {b} = {result}")

  while True:
    again = tinput("Do you want to test it again? Yes or No only: ")
    if again.lower() in ('yes','no'):
      break
    else:
      tprint("Error: Yes or No only !!")
      
  if again.lower() != 'yes':
    if not history:
      tprint("\nNo valid calculations were made !")
    else:  
      tprint(f"\n {name}'s Calculation History: \n")
      for item in history:
        tprint(item)

      while True:
        choice = tinput("Do you want to save the calculation history into a .txt file? Yes or No only: ")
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
      view = tinput("Do you want to see the calculation history? Yes or No only: ")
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
          value_indices = []
          for index, line in enumerate(lines):
            clean = line.strip()
            if clean == "" or clean.startswith("---"):
              tprint(f"{clean}")
            else:
              value_indices.append(index)
              tprint(f"{len(value_indices)}. {clean}")
          if not value_indices:
            tprint("No History Detected")
          else:
            while True:
              delet = tinput("Do you want to delete a particular line in the file? Yes or No only: ")
              if delet.lower() in ('yes','no'):
                break
              else:
                tprint("Error: Yes or No only !")
  
            if delet.lower() == 'yes':
              while True:
                try:
                  line_num = int(tinput("Enter line no. to delete from the file: "))
                  
                  if 1 <= line_num <= len(value_indices):
                    real_index = value_indices[line_num - 1]
                    removed = lines.pop(real_index)
                    with open('calhistory.txt','w') as file:
                      file.writelines(lines)
                    tprint(f"Deleted the line: {removed.strip()}")
                    break
                  else:
                    tprint(f"Error: Enter the correct number of line, from the range 1 to {len(value_indices)}")
                except ValueError:
                  tprint(f"Error: Enter the correct number of line, from the range 1 to {len(value_indices)}")
        
      except FileNotFoundError:
        tprint("No saved history")
    
    tprint(f"Thanks {name}, for testing!!")
    break
     
  if again.lower() == 'yes' and result is not None:
    while True:
      reuse = tinput(f"Do you want to perform operation on previous result: {result}? Yes or No only: ")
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
    
    
    

