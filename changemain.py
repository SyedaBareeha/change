from changecal import CashReturn
def main():
    try:
        # Create calculator object
        calc = CashReturn(103,120)
        calc.display()

        #copying calc
        calc2=CashReturn(calc)
        calc2.display()
        print(calc2)

        
        #raising error as given amount is less than the charged amount
        calc3=CashReturn(225,215)
        calc3.display()

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "_main_":
    main()