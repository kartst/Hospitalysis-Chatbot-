import time
import random
import datetime
import json
import os
import sys

# --- NEW IMPORTS FOR STYLE ---
try:
    from colorama import init, Fore, Back, Style
    import pyfiglet
    # Initialize colorama
    init(autoreset=True)
except ImportError:
    # Fallback if libraries are not installed
    print("Please run: pip install colorama pyfiglet")
    sys.exit()

# --- 1. SETTINGS & FILE SETUP ---
DB_FILE = "hospital_data.json"

def load_data():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as file:
            return json.load(file)
    return {}

def save_data(data):
    with open(DB_FILE, "w") as file:
        json.dump(data, file, indent=4)

appointments = load_data()

# --- 2. DATABASES ---
doctors_db = {
    "Physician": [
        {"name": "Dr. Sharma", "fee": 500, "time": "10:00 AM - 01:00 PM"},
        {"name": "Dr. Iyer",   "fee": 700, "time": "05:00 PM - 09:00 PM"}
    ],
    "Dentist": [
        {"name": "Dr. Smile",  "fee": 400, "time": "11:00 AM - 02:00 PM"},
        {"name": "Dr. Batra",  "fee": 800, "time": "04:00 PM - 08:00 PM"}
    ],
    "Orthopedic": [
        {"name": "Dr. Bones",  "fee": 1000, "time": "09:00 AM - 12:00 PM"},
        {"name": "Dr. Singh",  "fee": 600,  "time": "03:00 PM - 06:00 PM"}
    ],
    "Eye Specialist": [
        {"name": "Dr. Drishti", "fee": 500, "time": "10:00 AM - 01:00 PM"},
        {"name": "Dr. Nayan",   "fee": 450, "time": "04:00 PM - 07:00 PM"}
    ]
}

lab_tests_db = {
    "1": {"name": "CBC (Blood Count)",    "cost": 350, "prep": "✅ No fasting required. Drink water."},
    "2": {"name": "Blood Sugar (Fasting)","cost": 200, "prep": "⚠️ Do NOT eat for 8-10 hours."},
    "3": {"name": "Lipid Profile",        "cost": 800, "prep": "⚠️ Strict 12-hour fasting required."},
    "4": {"name": "Thyroid Profile",      "cost": 600, "prep": "✅ Best given in morning empty stomach."},
    "5": {"name": "Dengue Check",         "cost": 1200,"prep": "✅ No preparation needed."}
}

health_tips = {
    "Physician": "💡 TIP: Drink plenty of water and rest.",
    "Dentist": "💡 TIP: Gargle with salt water twice a day.",
    "Orthopedic": "💡 TIP: Apply Ice Pack on the painful area.",
    "Eye Specialist": "💡 TIP: Wash eyes with cold water."
}

# --- 3. HELPER FUNCTIONS ---
def calculate_bmi(weight, height_cm):
    try:
        height_m = height_cm / 100
        bmi = round(weight / (height_m ** 2), 2)
        if 18.5 <= bmi <= 24.9:
            return bmi, Fore.GREEN + "Normal (Fit) ✅" + Style.RESET_ALL
        else:
            return bmi, Fore.RED + "Attention Required ⚠️" + Style.RESET_ALL
    except:
        return 0, "Error"

def show_banner():
    os.system('cls' if os.name == 'nt' else 'clear') 
    
    # BIG TEXT LOGO
    title = pyfiglet.figlet_format("HOSPITAL SYS", font="big") 
    print(Fore.CYAN + Style.BRIGHT + title)
    
    print(Fore.YELLOW + "★" * 65)
    print(Fore.YELLOW + "★" + Fore.WHITE + "   DIGITAL MANAGEMENT SYSTEM v2.0   ".center(61) + Fore.YELLOW + "★")
    print(Fore.YELLOW + "★" + Fore.WHITE + "   Created By: KARTIK VERMA         ".center(61) + Fore.YELLOW + "★")
    print(Fore.YELLOW + "★" * 65 + "\n")

# --- 4. EMERGENCY MODE ---
def emergency_mode():
    print(Fore.RED + "\n" + "!"*50)
    print(Fore.RED + Style.BRIGHT + "🚨 EMERGENCY ALERT ACTIVATED 🚨".center(50))
    print(Fore.RED + "!"*50)
    
    print(Fore.WHITE + "\n📞 QUICK DIAL NUMBERS (India):")
    print(Fore.YELLOW + "   1. National Emergency : 112")
    print(Fore.YELLOW + "   2. Ambulance Service  : 102")
    print(Fore.YELLOW + "   3. Police Station     : 100")
    
    print(Fore.WHITE + "\n⛑️  FIRST AID TIPS:")
    print("   👉 Bleeding: Apply pressure with clean cloth.")
    print("   👉 Burns: Run under cold water (No Ice).")
    
    print(Fore.RED + "-"*50)
    input(Fore.CYAN + "🔴 (Press Enter to go back...)")

# --- 5. MAIN FEATURES ---
def book_appointment():
    print(Fore.CYAN + Style.BRIGHT + "📝 --- DOCTOR APPOINTMENT ---")
    name = input("Enter Patient Name: ")
    
    while True:
        phone = input("Enter Phone Number: ")
        if len(phone) == 10 and phone.isdigit():
            break 
        else:
            print(Fore.RED + "❌ Error: Phone number must be exactly 10 digits.")

    print(Fore.CYAN + "\n⚖️  BMI CHECK:")
    try:
        w = float(input("   Weight (kg): "))
        h = float(input("   Height (cm): "))
        bmi_val, bmi_msg = calculate_bmi(w, h)
        print(f"   👉 BMI: {bmi_val} ({bmi_msg})")
    except:
        bmi_val, bmi_msg = 0, "Skipped"

    print(Fore.CYAN + "\nSelect Department:")
    print("1. Physician   2. Dentist")
    print("3. Orthopedic  4. Eye Specialist")
    
    choice = input(Fore.YELLOW + "Option (1-4): ")
    dept_map = {'1': "Physician", '2': "Dentist", '3': "Orthopedic", '4': "Eye Specialist"}
    
    if choice in dept_map:
        dept = dept_map[choice]
        print(f"\n🚑 ADVICE: {Fore.MAGENTA + health_tips[dept]}")
        
        docs = doctors_db[dept]
        for i, d in enumerate(docs):
            print(f"{Fore.GREEN}{i+1}. {d['name']} | Fees: ₹{d['fee']} | Time: {d['time']}")
        
        try:
            d_idx = int(input(Fore.YELLOW + "Select Doctor: ")) - 1
            if 0 <= d_idx < len(docs):
                sel = docs[d_idx]
                uid = f"DOC-{random.randint(10000, 99999)}"
                
                appointments[uid] = {
                    "Type": "Doctor",
                    "Name": name, "Phone": phone, "BMI": bmi_val, "Status": bmi_msg,
                    "Doctor": sel['name'], "Dept": dept, "Time": sel['time'],
                    "Date": str(datetime.date.today()), "Tip": health_tips[dept]
                }
                save_data(appointments)
                print(Fore.GREEN + Style.BRIGHT + f"\n✅ BOOKED! ID: {uid} | Dr. {sel['name']}")
                input(Fore.CYAN + "(Press Enter...)")
        except:
            print(Fore.RED + "❌ Invalid Selection")
    else:
        print(Fore.RED + "❌ Invalid Option")

def book_lab_test():
    print(Fore.MAGENTA + Style.BRIGHT + "🩸 --- BOOK LAB/BLOOD TEST ---")
    name = input("Enter Patient Name: ")
    
    while True:
        phone = input("Enter Phone Number: ")
        if len(phone) == 10 and phone.isdigit():
            break 
        else:
            print(Fore.RED + "❌ Error: Phone number must be exactly 10 digits.")
            
    print(Fore.CYAN + "\n🔬 AVAILABLE TESTS:")
    for key, val in lab_tests_db.items():
        print(f"   {key}. {val['name']} -- {Fore.GREEN}₹{val['cost']}{Style.RESET_ALL}")

    choice = input(Fore.YELLOW + "\nSelect Test (1-5): ")
    
    if choice in lab_tests_db:
        test = lab_tests_db[choice]
        print("\n" + Fore.WHITE + "-"*40)
        print(f"🧪 SELECTED: {Fore.CYAN + test['name']}")
        print(f"💰 COST: {Fore.GREEN}₹{test['cost']}")
        print(f"📋 PRECAUTION: {Fore.RED + test['prep']}")
        print(Fore.WHITE + "-" * 40)
        
        confirm = input(Fore.YELLOW + "Confirm Booking? (y/n): ")
        if confirm.lower() == 'y':
            uid = f"LAB-{random.randint(10000, 99999)}"
            appointments[uid] = {
                "Type": "Lab Test",
                "Name": name, "Phone": phone,
                "Test": test['name'], "Cost": test['cost'],
                "Prep": test['prep'], "Date": str(datetime.date.today())
            }
            save_data(appointments)
            print(Fore.GREEN + Style.BRIGHT + f"\n✅ LAB TEST BOOKED! ID: {uid}")
        else:
            print(Fore.RED + "❌ Booking Cancelled.")
    else:
        print(Fore.RED + "❌ Invalid Test Selection")
    input(Fore.CYAN + "(Press Enter...)")

def check_status():
    uid = input(Fore.YELLOW + "\nEnter Booking ID: ")
    if uid in appointments:
        d = appointments[uid]
        print(Fore.GREEN + Style.BRIGHT + f"\n📄 REPORT FOR: {d['Name']}")
        
        if d.get('Type') == "Lab Test":
            print(f"🔬 TYPE: Lab Test")
            print(f"🧪 Test: {d['Test']}")
            print(f"💰 Cost: ₹{d['Cost']}")
            print(f"⚠️ Instr: {d['Prep']}")
        else:
            print(f"👨‍⚕️ TYPE: Doctor Appointment")
            print(f"   Doctor: {d['Doctor']}")
            print(f"   Time: {d['Time']}")
            
            # Strip color codes from BMI status for clean printing if needed
            # but here we just print it directly
            print(f"   BMI: {d['BMI']} ({d['Status']})")
    else:
        print(Fore.RED + "❌ Not Found")
    input(Fore.CYAN + "(Press Enter...)")

# --- 6. MAIN MENU LOOP ---
def main():
    while True:
        show_banner()
        print(Fore.CYAN + "1. 🏥 Book Doctor Appointment")
        print(Fore.MAGENTA + "2. 🩸 Book Lab/Blood Test")
        print(Fore.BLUE + "3. 🔍 Check Status & Report")
        print(Fore.RED + "4. 🚨 EMERGENCY HELP")
        print(Fore.WHITE + "5. ❌ Exit")
        
        ans = input(Fore.YELLOW + "\n👉 Choose Option (1-5): ")
        
        if ans == '1':
            book_appointment()
        elif ans == '2':
            book_lab_test()
        elif ans == '3':
            check_status()
        elif ans == '4':
            emergency_mode()
        elif ans == '5':
            print(Fore.GREEN + "\n👋 Stay Healthy! Created by Kartik Verma.")
            break
        else:
            print(Fore.RED + "Invalid Input.")

if __name__ == "__main__":
    main()