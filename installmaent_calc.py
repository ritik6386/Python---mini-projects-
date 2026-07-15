def main():
    principal_amt=float(input("Enter the principal amount "))
    rpa=float(input("Enter ratr of intrest per annum"))
    years=int(input("Enter total years for loan"))

    rpm=rpa/1200
    total_months =years*12
    monthly_installment=principal_amt *rpm /(1-(1+ rpm)**(-total_months))
    total_payment =monthly_installment*total_months
    print(f"your EMI is {monthly_installment}")
    print(f"your total payment is {total_payment}")
    print(f"your total interest is {total_payment-principal_amt}")
    