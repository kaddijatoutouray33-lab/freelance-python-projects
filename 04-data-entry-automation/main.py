import pandas as pd
import pyautogui
import time

# Load CSV data
df = pd.read_csv('example_data.csv')

# Give user 5 seconds to switch to the target form/window
print("Switch to the target form/window. Automation starts in 5 seconds...")
time.sleep(5)

for index, row in df.iterrows():
    # Example: type Name
    pyautogui.write(row['Name'])
    pyautogui.press('tab')  # move to next field
    
    # Type Email
    pyautogui.write(row['Email'])
    pyautogui.press('tab')
    
    # Type Phone
    pyautogui.write(str(row['Phone']))
    pyautogui.press('enter')  # submit the form (simulated)
    
    print(f"Entered data for {row['Name']}")
    time.sleep(1)  # short delay between entries

print("Data entry automation completed.")
