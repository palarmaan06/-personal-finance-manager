#finance management system

import json
import os
from datetime import datetime

DATA_FILE = "finance_history.json"

def get_float(prompt, min_value=None):
    while True:
        raw = input(prompt)
        try:
            value = float(raw)
        except ValueError:
            print("INVALID INPUT — please enter a number (e.g. 1500 or 1500.50).")
            continue
        if min_value is not None and value < min_value:
            print(f"PLEASE ENTER A VALUE OF AT LEAST {min_value}.")
            continue
        return value


def get_int(prompt, min_value=None):
    while True:
        raw = input(prompt)
        try:
            value = int(raw)
        except ValueError:
            print("INVALID INPUT — please enter a whole number (e.g. 3).")
            continue
        if min_value is not None and value < min_value:
            print(f"PLEASE ENTER A VALUE OF AT LEAST {min_value}.")
            continue
        return value

def load_history(filepath=DATA_FILE):
    """Returns a list of past monthly records, or [] if none exist / file is bad."""
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("WARNING: Could not read saved history file. Starting with no history.")
        return []


def save_record(record, filepath=DATA_FILE):
    """Appends one month's record to the history file."""
    history = load_history(filepath)
    history.append(record)
    try:
        with open(filepath, "w") as f:
            json.dump(history, f, indent=2)
        print(f"\nYour data for this month has been saved to '{filepath}'.")
    except IOError as e:
        print(f"ERROR: Could not save your data ({e}). Your summary above is still valid for this session.")


def show_history(filepath=DATA_FILE):
    """Prints every previously saved monthly record."""
    history = load_history(filepath)
    if not history:
        print("\nNO PAST RECORDS FOUND. ENTER A MONTH'S DATA FIRST.")
        return

    print("\n----------- PAST MONTHLY RECORDS -----------")
    for i, rec in enumerate(history, 1):
        print(f"\nRecord {i} — {rec.get('date', 'unknown date')}")
        print(f"  Name       : {rec.get('name', '-')}")
        print(f"  Income     : Rs.{rec.get('total_income', 0):,.2f}")
        print(f"  Needs      : Rs.{rec.get('needs', 0):,.2f}  ({rec.get('needs_pct', 0):.1f}%)")
        print(f"  Wants      : Rs.{rec.get('wants', 0):,.2f}  ({rec.get('wants_pct', 0):.1f}%)")
        print(f"  Savings    : Rs.{rec.get('savings', 0):,.2f}  ({rec.get('savings_pct', 0):.1f}%)")


def compare_with_previous(filepath=DATA_FILE):
    """Compares the just-saved record against the one before it, if any."""
    history = load_history(filepath)
    if len(history) < 2:
        return 

    prev, curr = history[-2], history[-1]
    diff = curr["savings_pct"] - prev["savings_pct"]

    print("\n----------- COMPARISON WITH LAST SAVED MONTH -----------")
    if diff > 0.05:
        print(f"You saved {diff:.1f}% MORE of your income than last time. Good trend.")
    elif diff < -0.05:
        print(f"You saved {abs(diff):.1f}% LESS of your income than last time.")
    else:
        print("Your savings percentage is roughly unchanged from last time.")


class user_details:
    def __init__(self, name, age, ctc, in_hand_salary):
        self.personalData = {}
        self.name = name
        self.age = age
        self.ctc = ctc
        self.in_hand_salary = in_hand_salary

        self.personalData["NAME"] = name
        self.personalData["AGE"] = age
        self.personalData["CTC"] = ctc                     # FIXED: was overwriting "AGE"
        self.personalData["IN HAND SALARY"] = in_hand_salary

    def interaction(self):
        print(f"HI!!! {self.name}")
        print("As you are here to manage your finances, let's start with some questions.")


class CreditCard:
    def __init__(self, user):
        self.dict_card = {}
        self.user = user
        self.creditcardBank = None            # default so later code never crashes
        self.totalPayable = 0                 # default so OverAllCalculations always finds a value
        self.creditcard = input("Do you have any credit card? (yes/no): ").strip().lower() == "yes"

        if self.creditcard:
            self.creditcardBank = input("""
From which bank do you have your credit card?
1. Click 1 for SBI
2. Click 2 for HDFC
3. Click 3 for ICICI
4. Click 4 for AXIS
5. Click 5 for Other Bank
CHOOSE YOUR RESPONSE : """)

            if self.creditcardBank == "1":
                self.creditcardBank = "SBI CARD"
                print("SBI have total 20+ cards with different benefits and features.")
                print("""Here are all the cards provided by SBI Bank:
      1. SBI Card ELITE
      2. SBI Card PRIME
      3. SBI Card SELECT
      4. SBI Card PRIME EDGE
      5. SBI Card BUDGET
      6. UPDATING OTHER CARDS\n""")
                self.SBI_card = input('Select your SBI card: ')
                if self.SBI_card == "1":
                    print("SBI Card ELITE is a premium credit card offering exclusive rewards and privileges.")
                    print("\nAnnual fee: Rs. 4,999+ taxes\n")
                elif self.SBI_card == "2":
                    print("\nSBI Card PRIME is a premium credit card for individuals with a good credit score.")
                    print("\nAnnual fee: Rs. 2,999+ taxes\n")
                elif self.SBI_card == "3":
                    print("\nSBI Card SELECT offers rewards on everyday spending.")
                    print("\nAnnual fee: Rs. 999+ taxes\n")
                elif self.SBI_card == "4":
                    print("\nSBI Card PRIME EDGE offers rewards on everyday spending.")
                    print("\nAnnual fee: Rs. 1,999+ taxes\n")
                elif self.SBI_card == "5":
                    print("\nSBI Card BUDGET offers rewards on everyday spending.")
                    print("\nAnnual fee: Rs. 499+ taxes\n")
                elif self.SBI_card == "6":
                    print("\nSTILL UPDATING THE CARDS.......................")

            elif self.creditcardBank == "2":
                self.creditcardBank = "HDFC CARD"
                print("\nCURRENTLY WE HAVE ONLY THREE TYPES OF HDFC CREDIT CARDS AVAILABLE IN OUR DATA.")
                print("""CLICK FOR YOUR CARD...
      1. HDFC BANK INFINIA CREDIT CARD
      2. HDFC BANK MILLENNIA CREDIT CARD
      3. HDFC BANK MONEYBACK+ CREDIT CARD\n""")
                self.hdfc_creditCard = input('Select your HDFC card: ')
                if self.hdfc_creditCard == '1':
                    print('YOU HAVE HDFC BANK INFINIA CREDIT CARD.')
                    print('ANNUAL FEES: 12500')
                elif self.hdfc_creditCard == '2':
                    print('YOU HAVE HDFC BANK MILLENNIA CREDIT CARD.')
                    print('ANNUAL FEES: 1000')
                elif self.hdfc_creditCard == '3':
                    print('YOU HAVE HDFC BANK MONEYBACK+ CREDIT CARD.')
                    print('ANNUAL FEES: 500')
                else:
                    print('\nPLEASE CHOOSE FROM THE ABOVE OPTIONS (1,2,3)')

            elif self.creditcardBank == '3':
                self.creditcardBank = 'ICICI CARD'
                print('ICICI HAS 3 MAIN CREDIT CARDS')
                print("""1. ICICI BANK EMERALDE CREDIT CARD
2. ICICI BANK SAPPHIRO CREDIT CARD
3. ICICI BANK CORAL CREDIT CARD""")
                self.icici_creditCard = input('CHOOSE YOUR CARD: ')
                if self.icici_creditCard == '1':
                    print("ICICI Bank Emeralde Credit Card — premium lifestyle card.")
                    print("\nAnnual fee: Rs. 12,000+ taxes\n")
                elif self.icici_creditCard == '2':
                    print("ICICI Bank Sapphiro Credit Card — premium rewards card.")
                    print("\nAnnual fee: Rs. 3,500+ taxes\n")
                elif self.icici_creditCard == '3':
                    print("ICICI Bank Coral Credit Card — entry-level rewards card.")
                    print("\nAnnual fee: Rs. 500+ taxes\n")
                else:
                    print('PLEASE CHOOSE FROM THE ABOVE CARD')

            elif self.creditcardBank == '4':
                self.creditcardBank = 'AXIS CARD'
                print('AXIS BANK SPECIALLY PROVIDES 3 TYPES OF CREDIT CARDS')
                print('1. AXIS BANK MAGNUS CREDIT CARD')
                print('2. AXIS BANK ACE CREDIT CARD')
                print('3. AXIS BANK NEO CREDIT CARD')
                self.axisCreditCard = input('CHOOSE YOUR CARD: ')
                if self.axisCreditCard == '1':
                    print("Axis Bank Magnus Credit Card — premium travel card.")
                    print("\nAnnual fee: Rs. 12,500+ taxes\n")
                elif self.axisCreditCard == '2':
                    print("Axis Bank ACE Credit Card — cashback-focused card.")
                    print("\nAnnual fee: Rs. 499+ taxes\n")
                elif self.axisCreditCard == '3':
                    print("Axis Bank Neo Credit Card — entry-level card.")
                    print("\nAnnual fee: Rs. 250+ taxes\n")
                else:
                    print('PLEASE CHOOSE FROM THE ABOVE CARD')

            elif self.creditcardBank == '5':
                self.unknownCreditCard = input('PLEASE ENTER THE BANK NAME WHICH PROVIDES YOU THE CREDIT CARD: ')
                self.creditcardBank = self.unknownCreditCard

            else:
                print('PLEASE CHOOSE FROM THE ABOVE BANK...............')

    def cardDetails(self):
        if not self.creditcard:
            print("YOU DON'T HAVE ANY CREDIT CARD.")
            self.totalPayable = 0
            return

        print(f"\n-------- {self.creditcardBank} CREDIT CARD DETAILS --------\n")

        self.creditcardLimit = get_float("ENTER YOUR CREDIT CARD LIMIT : Rs.", min_value=0)
        self.creditcardBill = get_float("ENTER THE BILL GENERATED THIS MONTH : Rs.", min_value=0)
        self.creditcardCibilScore = get_int("ENTER YOUR CIBIL SCORE : ", min_value=0)
        self.interestRate = get_float("ENTER MONTHLY INTEREST RATE (%): ", min_value=0)

        self.utilization = (self.creditcardBill / self.creditcardLimit) * 100 if self.creditcardLimit else 0

        print(f"\nCREDIT UTILIZATION : {self.utilization:.2f}%")

        if self.utilization <= 30:
            print("STATUS : EXCELLENT CREDIT UTILIZATION")
        elif self.utilization <= 50:
            print("STATUS : GOOD CREDIT UTILIZATION")
        elif self.utilization <= 75:
            print("STATUS : HIGH CREDIT UTILIZATION")
        else:
            print("STATUS : VERY HIGH CREDIT UTILIZATION")

        if self.creditcardCibilScore >= 750:
            print("CIBIL STATUS : EXCELLENT")
        elif self.creditcardCibilScore >= 700:
            print("CIBIL STATUS : GOOD")
        elif self.creditcardCibilScore >= 650:
            print("CIBIL STATUS : FAIR")
        else:
            print("CIBIL STATUS : POOR")

        self.fullPayment = input(
            "\nWILL YOU PAY THE FULL BILL BEFORE THE DUE DATE? (yes/no): "
        ).strip().lower() == "yes"

        if self.fullPayment:
            self.interestAmount = 0
            self.totalPayable = self.creditcardBill
            print("\nGOOD JOB! NO INTEREST WILL BE CHARGED.")
        else:
            self.amountPaid = get_float("ENTER THE AMOUNT YOU WILL PAY NOW : Rs.", min_value=0)
            self.remainingAmount = self.creditcardBill - self.amountPaid
            if self.remainingAmount < 0:
                self.remainingAmount = 0
            self.interestAmount = self.remainingAmount * self.interestRate / 100
            self.totalPayable = self.remainingAmount + self.interestAmount

        print("\n----------- CREDIT CARD SUMMARY -----------")
        print(f"CARD BANK               : {self.creditcardBank}")
        print(f"CARD LIMIT              : Rs.{self.creditcardLimit:,.2f}")
        print(f"BILL GENERATED          : Rs.{self.creditcardBill:,.2f}")
        print(f"CREDIT UTILIZATION      : {self.utilization:.2f}%")
        print(f"CIBIL SCORE             : {self.creditcardCibilScore}")
        print(f"MONTHLY INTEREST RATE   : {self.interestRate}%")
        print(f"INTEREST CHARGED        : Rs.{self.interestAmount:,.2f}")
        print(f"TOTAL AMOUNT PAYABLE    : Rs.{self.totalPayable:,.2f}")


class ExtraIncome:
    def __init__(self, user):
        self.user = user
        print('NOW GIVE ME SOME MORE INFORMATION ABOUT YOURSELF.\n')
        print("LET'S TALK ABOUT ANY EXTRA SOURCE OF INCOME YOU HAVE.")

        print('''1. FREELANCING
2. ANY OTHER SOURCE
3. NO EXTRA INCOME''')
        self.source = input('CHOOSE YOUR SOURCE : ')

        if self.source == '1':
            self.freelancing = get_float("HOW MUCH (APPROX) DO YOU EARN MONTHLY: ", min_value=0)
            self.total = self.user.in_hand_salary + self.freelancing
            print(f'YOU EARN {self.freelancing} THROUGH FREELANCING')
            print(f'YOUR TOTAL MONTHLY INCOME IS {self.total}')

        elif self.source == '2':
            other = get_float("HOW MUCH DO YOU EARN FROM THIS SOURCE MONTHLY: ", min_value=0)
            self.total = self.user.in_hand_salary + other
            print(f'YOUR TOTAL MONTHLY INCOME : {self.total}')

        else:
            print("USING SALARY ONLY AS TOTAL INCOME.")
            self.total = self.user.in_hand_salary


class BasicSpending:
    def __init__(self, extra_income):
        self.total = extra_income.total
        self.groceryAmount = 0 
        self.cylinderBill = 0
        self.livingCost = 0  
        self.electricityBill = 0
        self.waterBill = 0

    def spendInGrocerries(self):
        print('DO YOU LIVE ALONE OR WITH FAMILY MEMBERS?')
        print('''1. ONLY YOU (ALONE)
2. 2 OR MORE FAMILY MEMBERS''')
        self.familyMembers = input('PLEASE CHOOSE FROM THE ABOVE OPTIONS: ')

        if self.familyMembers == '1':
            print('SINCE YOU LIVE ALONE, YOU SHOULD SPEND ABOUT 14% OF YOUR INCOME ON GROCERIES.')
            self.groceryAmount = 0.14 * self.total
            print(f'\nSO YOU SHOULD SPEND NEARLY Rs.{self.groceryAmount:,.2f}\n')
        else:
            self.members = get_int('Please specify the number of family members you live with: ', min_value=0)
            if self.members <= 4:
                print('YOU SHOULD SPEND ABOUT 20% OF YOUR MONTHLY INCOME.')
                self.groceryAmount = 0.20 * self.total
                print(f'YOU SHOULD SPEND NEARLY Rs.{self.groceryAmount:,.2f}')
            else:
                print('WITH MORE THAN 4 FAMILY MEMBERS, YOU SHOULD SPEND ABOUT 25% OF YOUR MONTHLY INCOME.')
                self.groceryAmount = 0.25 * self.total
                print(f'YOU SHOULD SPEND NEARLY Rs.{self.groceryAmount:,.2f}')

    def CYLINDER_BILL(self):
        self.cylinderBill = 0
        haveCylinder = input('DO YOU USE ANY LPG CYLINDER? (yes/no): ').strip().lower() == 'yes'
        if haveCylinder:
            n = get_int("HOW MANY CYLINDERS DO YOU USE A MONTH: ", min_value=0)
            if n > 0:
                self.cylinderBill = n * 951.90
            else:
                print("SO YOU DON'T USE ANY LPG CYLINDER")

    def livingStatus(self):
        self.living = input("""CHOOSE YOUR LIVING STATUS
1. LIVING IN PARENTS' HOUSE
2. OWN A HOUSE
3. RENTED HOUSE/FLAT
4. OWN A FLAT
5. GOVERNMENT ALLOTTED FLAT/HOUSE
CHOOSE: """)

        self.livingCost = 0

        if self.living == '1':
            print("IF YOU LIVE WITH YOUR PARENTS, YOU MAY GIVE SOME PART OF YOUR INCOME TO THEM.")
            self.livingCost = get_float("ENTER THE AMOUNT: ", min_value=0)
        elif self.living == '2':
            print("YOU OWN A HOUSE.")
            hasExpense = input("DO YOU HAVE ANY MONTHLY EXPENSE FOR YOUR HOUSE? (yes/no) (e.g. maintenance): ").strip().lower() == 'yes'
            if hasExpense:
                self.livingCost = get_float("ENTER THE ESTIMATED AMOUNT: ", min_value=0)
        elif self.living == '3':
            print("YOU LIVE IN A RENTED HOUSE/FLAT.")
            self.livingCost = get_float("ENTER THE MONTHLY RENT AMOUNT: ", min_value=0)
        elif self.living == '4':
            print("YOU OWN A FLAT.")
            self.livingCost = get_float("ENTER THE MONTHLY MAINTENANCE AMOUNT: ", min_value=0)
        elif self.living == '5':
            print("YOU LIVE IN A GOVERNMENT ALLOTTED FLAT/HOUSE.")
            self.livingCost = get_float("HOW MUCH DOES THE GOVERNMENT DEDUCT FROM YOUR SALARY: ", min_value=0)
        else:
            print('PLEASE CHOOSE FROM THE ABOVE OPTIONS')

    def commonBills(self):
        print("\n-------- ELECTRICITY AND WATER SUPPLY BILL --------\n")
        self.electricityBill = get_float("ENTER THE ELECTRICITY BILL AMOUNT FOR THIS MONTH: ", min_value=0)
        self.waterBill = get_float("ENTER THE WATER SUPPLY BILL AMOUNT FOR THIS MONTH: ", min_value=0)


class loans:
    def __init__(self):
        print("\n----------- LOANS DETAILS -----------\n")
        self.total_loan_cost = 0
        self.emi = 0

        print("""HERE YOU CAN CALCULATE YOUR EMI OR ENTER EXISTING LOAN DETAILS
1. FOR THE EMI CALCULATOR
2. FOR ENTERING EXISTING LOAN DETAILS""")
        self.choose = input('CHOOSE YOUR OPTION: ')
        if self.choose == '1':
            self.calculateEmi()
        elif self.choose == '2':
            self.LoanData()
        else:
            print("CHOOSE FROM THE ABOVE (1 OR 2) OPTIONS.")

    def LoanData(self):
        self.loans_list = {}
        self.total_loan_cost = 0
        askingForLoans = input("DO YOU HAVE ANY ONGOING LOAN? (yes/no): ").strip().lower() == 'yes'
        if askingForLoans:
            l = get_int("HOW MANY LOANS DO YOU CURRENTLY HAVE: ", min_value=0)
            if l == 0:
                print("YOU ARE LOAN FREE!")
            else:
                for i in range(l):
                    loan_name = input("ENTER THE NAME OF THE LOAN (e.g. SMARTPHONE, ELECTRIC-APPLIANCE): ")
                    loan_amount = get_float(f"ENTER THE MONTHLY AMOUNT FOR THE {loan_name} LOAN: ", min_value=0)
                    self.loans_list[loan_name] = loan_amount
                    self.total_loan_cost += loan_amount

    def calculateEmi(self):
        print("\n------- CALCULATING EMI -------\n")
        self.principalAmount = get_float("ENTER THE PRINCIPAL AMOUNT (MONEY BORROWED): ", min_value=0)
        self.time = get_float("ENTER LOAN TENURE (IN MONTHS): ", min_value=1)
        self.interest = get_float("ENTER ANNUAL INTEREST RATE (%): ", min_value=0)

        r = self.interest / 1200
        if r == 0:
            self.emi = self.principalAmount / self.time
        else:
            self.emi = self.principalAmount * r * (1 + r) ** self.time / ((1 + r) ** self.time - 1)

        print("\n---------- EMI DETAILS ----------")
        print(f"PRINCIPAL AMOUNT     : Rs.{self.principalAmount}")
        print(f"ANNUAL INTEREST RATE : {self.interest}%")
        print(f"LOAN TENURE          : {int(self.time)} MONTHS")
        print(f"YOUR MONTHLY EMI     : Rs.{round(self.emi, 2)}")
        print(f"TOTAL AMOUNT PAYABLE : Rs.{round(self.emi * self.time, 2)}")
        print(f"TOTAL INTEREST PAID  : Rs.{round((self.emi * self.time) - self.principalAmount, 2)}")


class Subscriptions:
    def __init__(self):
        self.subscription_list = {}
        self.total_cost = 0
        print('\n----- SUBSCRIPTION DETAILS -----\n')
        num = get_int('HOW MANY SUBSCRIPTIONS DO YOU HAVE? (ENTER 0 IF NONE): ', min_value=0)

        if num == 0:
            print('YOU HAVE NO SUBSCRIPTIONS')
        else:
            for i in range(num):
                print(f'\nSUBSCRIPTION {i + 1}:')
                name_subscription = input('ENTER NAME (e.g. NETFLIX, SPOTIFY): ')
                amount = get_float(f'MONTHLY COST OF {name_subscription}: ', min_value=0)
                self.subscription_list[name_subscription] = amount
                self.total_cost += amount

            self.show_details()

    def show_details(self):
        print(f'\n------ SUBSCRIPTION DETAILS ------\n')
        for name_subscription, amount in self.subscription_list.items():
            print(f'{name_subscription:20s} : Rs. {amount:.2f}')
        print('\n')
        print(f"{'TOTAL':20s} Rs. {self.total_cost:.2f}")


class OverAllCalculations:
    """
    Pulls together every module's numbers and produces a full monthly
    budget summary, using the 50/30/20 rule (Needs/Wants/Savings) as
    a health benchmark.
    """

    def __init__(self, user, extra_income, credit_card, basic_spending, loan, subscription):
        self.user = user
        self.total_income = extra_income.total
        self.credit_card = credit_card
        self.basic_spending = basic_spending
        self.loan = loan
        self.subscription = subscription
        print("\nNOW LET'S CALCULATE YOUR COMPLETE FINANCIAL SUMMARY.\n")

    def Calculating(self):
        grocery = self.basic_spending.groceryAmount
        cylinder = self.basic_spending.cylinderBill
        living = self.basic_spending.livingCost
        electricity = self.basic_spending.electricityBill
        water = self.basic_spending.waterBill


        loan_cost = self.loan.total_loan_cost
        credit_due = self.credit_card.totalPayable

        self.needs = grocery + cylinder + living + electricity + water + loan_cost + credit_due
        self.wants = self.subscription.total_cost

        self.savings = self.total_income - self.needs - self.wants

        needs_pct = (self.needs / self.total_income) * 100 if self.total_income else 0
        wants_pct = (self.wants / self.total_income) * 100 if self.total_income else 0
        savings_pct = (self.savings / self.total_income) * 100 if self.total_income else 0

        print("\n----------- FULL MONTHLY BUDGET SUMMARY -----------")
        print(f"TOTAL MONTHLY INCOME   : Rs.{self.total_income:,.2f}")
        print(f"  - Groceries          : Rs.{grocery:,.2f}")
        print(f"  - Cylinder            : Rs.{cylinder:,.2f}")
        print(f"  - Living cost         : Rs.{living:,.2f}")
        print(f"  - Electricity         : Rs.{electricity:,.2f}")
        print(f"  - Water               : Rs.{water:,.2f}")
        print(f"  - Loan/EMI            : Rs.{loan_cost:,.2f}")
        print(f"  - Credit card due     : Rs.{credit_due:,.2f}")
        print("-" * 45)
        print(f"NEEDS (essential)      : Rs.{self.needs:,.2f}   ({needs_pct:.1f}%)")
        print(f"WANTS (subscriptions)  : Rs.{self.wants:,.2f}   ({wants_pct:.1f}%)")
        print(f"SAVINGS (leftover)     : Rs.{self.savings:,.2f}   ({savings_pct:.1f}%)")

        print("\n----------- HEALTH CHECK (50/30/20 RULE) -----------")
        if needs_pct > 50:
            print(f"WARNING: NEEDS ARE {needs_pct:.1f}% OF INCOME — HIGHER THAN THE RECOMMENDED 50%.")
            print("TRY REDUCING FIXED COSTS LIKE RENT, LOANS, OR CREDIT CARD DUES.")
        else:
            print(f"GOOD: NEEDS ARE WITHIN A HEALTHY RANGE ({needs_pct:.1f}%).")

        if wants_pct > 30:
            print(f"WARNING: WANTS ARE {wants_pct:.1f}% OF INCOME — HIGHER THAN THE RECOMMENDED 30%.")
            print("CONSIDER TRIMMING SUBSCRIPTIONS OR LIFESTYLE SPENDING.")
        else:
            print(f"GOOD: WANTS ARE WITHIN A HEALTHY RANGE ({wants_pct:.1f}%).")

        if self.savings < 0:
            print("ALERT: YOU ARE SPENDING MORE THAN YOU EARN THIS MONTH.")
        elif savings_pct < 20:
            print(f"WARNING: SAVINGS ARE ONLY {savings_pct:.1f}% — BELOW THE RECOMMENDED 20%.")
        else:
            print(f"EXCELLENT: YOU ARE SAVING {savings_pct:.1f}% OF YOUR INCOME.")

      # saves the montly record 
        record = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "name": self.user.name,
            "total_income": self.total_income,
            "needs": self.needs,
            "wants": self.wants,
            "savings": self.savings,
            "needs_pct": needs_pct,
            "wants_pct": wants_pct,
            "savings_pct": savings_pct,
            "breakdown": {
                "grocery": grocery,
                "cylinder": cylinder,
                "living": living,
                "electricity": electricity,
                "water": water,
                "loan": loan_cost,
                "credit_card": credit_due,
                "subscriptions": self.wants,
            },
        }
        save_record(record)
        compare_with_previous()




def run_new_entry():
    """Collects one month's data from the user and saves the summary."""
    name = input("Enter your name: ").strip()
    age = get_int("Enter your age: ", min_value=0)
    ctc = get_float("Enter your annual CTC: ", min_value=0)
    in_hand_salary = get_float("Enter your monthly in-hand salary: ", min_value=0)

    u = user_details(name, age, ctc, in_hand_salary)
    u.interaction()

    c = CreditCard(u)
    c.cardDetails()

    ei = ExtraIncome(u)
    s = Subscriptions()

    k = BasicSpending(ei)
    k.spendInGrocerries()
    k.CYLINDER_BILL()
    k.livingStatus()
    k.commonBills()

    l = loans()

    oc = OverAllCalculations(u, ei, c, k, l, s)
    oc.Calculating()


def main():
    print("===== PERSONAL FINANCE MANAGEMENT SYSTEM =====")
    print("1. Enter this month's finance data")
    print("2. View past saved records")
    print("3. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        run_new_entry()
    elif choice == "2":
        show_history()
    else:
        print("Goodbye!")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExited by user (Ctrl+C). Nothing after your last saved month was recorded.")
    except Exception as e:
       
        print(f"\nSOMETHING WENT WRONG: {e}")
        print("Your data for this session may not have been saved. Please try again.")