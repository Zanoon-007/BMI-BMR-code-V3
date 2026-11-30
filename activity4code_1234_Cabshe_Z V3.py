#BMI and BMR Calculator
#Unit 4 - programming Assignment
MAX_ATTEMPTS = 3
TARGET_BMI = 22

#Function: Validates numeric input
def get_number(prompt, min_value, max_value, name, whole_number=False):
    for attempt in range(MAX_ATTEMPTS):
        try:
            if whole_number:
                value = int(input(prompt))
            else:
                value = float(input(prompt))
            if min_value <= value <= max_value:
                return value
            else:
                print(f"{name} must be between "
                      f"{min_value} and {max_value}."
                     )
        except ValueError:
          if whole_number:
            print("Invalid input. Please enter a whole number.")
          else:
            print("Invalid input. please enter a number.")
    print("Too many invalid attempts.")
    return None
#Function: Validates gender
def get_gender():
  for attempt in range(MAX_ATTEMPTS):
    gender = input("Enter your gender (male or female): ").strip().lower()
    if gender == "male" or gender == "female":
      return gender
    else:
      print("Please enter male or female.")
  print("Too many invalid attempts")
  return None
#Function : Validates exercise level
def get_exercise_level():
  print("\nSelect your exercise level:")
  print("1-Little or no exercise")
  print("2-Light exercise (1-3 days per week)")
  print("3-Moderate exercise (3-5 days per week)")
  print("4-Heavy exercise (6-7 days per week)")
  print("5-Very heavy exercise")
  for attempt in range(MAX_ATTEMPTS):
    choice = input("enter your choice (1-5): ").strip()
    if choice in ["1","2","3","4","5"]:
      return int(choice)
    else:
      print("Invalid choice. please enter a number from 1 to 5.")
  print ("Too many invalid attempts.")
  return None
#Function: Calculates BMI and target weight.
def calculate_bmi(weight, height_cm):
  height_m = height_cm / 100
  bmi = weight / (height_m ** 2)
  print("\n--- BMI Results ---")
  print(f"Your bMI id : {bmi:.1f}")
  if bmi < 18.5:
    print("You are underweight.")
  elif bmi < 25:
    print("You are normal weight.")
  elif bmi < 30:
    print("You are overweight.")
  else:
    print("You are obese.")
  target_weight = TARGET_BMI * (height_m ** 2)
  weight_change = target_weight - weight
  print(f"Your target BMI is: {TARGET_BMI}")
  print(f"Your target weight is: {target_weight:.2f} kg")
  if weight_change < 0:
    print(f"Weight difference:"
          f"{abs(weight_change):.2f} kg above current weight."
         )
  elif weight_change > 0:
    print(f"weight difference: "
         f"{weight_change:2f} kg above current weight."
         )
  else:
    print("You are already at your target BMI.")
#FUNCTION: Calculates BMR using the revised harris-Benedict equation
def calculate_bmr(weight, height, age, gender):
  if gender == "male":
    bmr = (88.362 + (13.397 * weight)
                  + (4.799 * height)
                  - (5.677 * age)
          )
  else:
    bmr = (447.593
          + (9.247 * weight)
          + (3.098 * height)
          - (4.330 * age)
          )
  return bmr
#FUNCTION:Calculates daily kilocalorie intake
def calculate_daily_calories(bmr, exercise_level):
  if exercise_level == 1:
    multiplier = 1.2
  elif exercise_level == 2:
    multiplier = 1.375
  elif exercise_level == 3:
    multiplier = 1.55
  elif exercise_level == 4:
    multiplier = 1.725
  else:
    multiplier = 1.9
  daily_calories = bmr * multiplier
  return daily_calories
#MAIN FUNCTION: Runs the complete program
def main ():
  print("BMI AND BMR CALCULATOR")
  print("----------------------")
    #INPUT: Weight
  weight = get_number(
    "Enter your weight in kg (30-250): ",
    30,
    350,
    "weight"
  )
  if weight is None:
    return
  #INPUT:Height
  height = get_number(
    "Enter your height in cm (120-210): ",
    120,
    210,
    "Height"
  )
  if height is None:
    return
  #INPUT:Age
  age = get_number(
    "Enter your Age(14-100): ",
    14,
    100,
    "Age",
    whole_number=True
  )
  if age is None:
    return
  #INPUT: Gender
  gender = get_gender()
  if gender is None:
    return
  #INPUT: Exercise lever
  exercise_level = get_exercise_level()
  if exercise_level is None:
    return
  #CALCULATIONS AND OUTPUTS
  calculate_bmi(weight, height)
  bmr = calculate_bmr(
    weight,
    height,
    age,
    gender
  )
  print("\n--- BMR RESULTS ---")
  print(f"Your BMR is {bmr:.2f} calories/day")
  daily_calories = calculate_daily_calories (
    bmr,
    exercise_level
  )
  print("\n--- DAILY CALORIE REQUIREMENT ---")
  print(
    "Recommended daily intake to maintain "
    f"current weight: {round(daily_calories)} kcal/day"
  )
#CALL THE MAIN FUNCTION
main()