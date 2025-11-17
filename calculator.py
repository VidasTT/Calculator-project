class Calculator(object):
    """
    Creation of class Calculator
    for performing additions, subtraction
    multiplication, division, square root.
    In case of division by zero, ValueError
    is raised.
    """

    def __init__(self, number=0):
        self.number = number

    def add(self, x: float) -> float:
        self.number += x
        return self.number

    """addition funtion"""

    def sub(self, x: float) -> float:
        self.number -= x
        return self.number

    """subtraction function"""

    def mul(self, x: float) -> float:
        self.number *= x
        return self.number

    """multiplication function"""

    def div(self, x: float) -> float:
        if x == 0:
            raise ValueError
        self.number /= x
        return self.number

    """division function"""

    def sqr(self):
        if self.number < 0:
            raise ValueError("Cannot use square root for negative numbers")
        self.number = self.number**0.5
        return self.number

    """square root function"""

    def __str__(self):
        return str(self.number)

    def get_value(self):
        return self.number

    """value return as numeric value"""


def main():
    """
    "main" function to perform calculator operations.
    Starting value is zero.
    User has to input which action he wants to perform:
    add, sub, mul, div, sqr, res.
    If user inputs wrong operation system will ask for
    new input
    """
    calculator = Calculator()

    while True:
        operation = (
            input(
                "enter operation name: add, sub, mul, div, sqr, res:"
                "\nto terminate program press CTRL+C "
            )
            .lower()
            .strip()
        )

        if operation in ["add", "sub", "mul", "div"]:
            try:
                num = float(input("enter number: "))
                if operation == "add":
                    calculator.add(num)
                elif operation == "sub":
                    calculator.sub(num)
                elif operation == "mul":
                    calculator.mul(num)
                elif operation == "div":
                    calculator.div(num)
            except ValueError:
                print("invalid input or division by 0")
        if operation == "sqr":
            calculator.sqr()
        if operation == "res":
            calculator = Calculator(0)

            """'res' operation is performed in main function,
            all other calculator operations are performed in
            Calculator class"""

        value_as_float = float(calculator.get_value())
        print(f"Result: {value_as_float:.1f}")

        """Program is terminated by pressing CTRL+C"""


if __name__ == "__main__":
    main()
