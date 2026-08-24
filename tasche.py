import tkinter as tk


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Taschenrechner")
        self.root.geometry("320x450")
        self.root.resizable(False, False)

        self.current = ""
        self.first_number = None
        self.operator = None

        self.create_display()
        self.create_buttons()

    def create_display(self):
        self.display = tk.Entry(
            self.root,
            font=("Arial", 28),
            justify="right",
            state="readonly"
        )

        self.display.grid(
            row=0,
            column=0,
            columnspan=4,
            padx=10,
            pady=15,
            ipady=10
        )

    def show(self, value):
        self.display.config(state="normal")
        self.display.delete(0, tk.END)
        self.display.insert(0, value)
        self.display.config(state="readonly")

    def number(self, number):
        self.current += str(number)
        self.show(self.current)

    def set_operator(self, operator):
        if self.current == "":
            return

        self.first_number = float(self.current)
        self.operator = operator
        self.current = ""

    def calculate(self):
        if self.first_number is None or self.operator is None:
            return

        if self.current == "":
            return

        second_number = float(self.current)

        if self.operator == "+":
            result = self.first_number + second_number

        elif self.operator == "-":
            result = self.first_number - second_number

        elif self.operator == "*":
            result = self.first_number * second_number

        elif self.operator == "/":
            if second_number == 0:
                self.show("Fehler")
                self.clear()
                return

            result = self.first_number / second_number

        if result.is_integer():
            result = int(result)

        self.show(str(result))

        self.current = str(result)
        self.first_number = None
        self.operator = None

    def clear(self):
        self.current = ""
        self.first_number = None
        self.operator = None
        self.show("")

    def create_buttons(self):
        buttons = [
            ("7", 1, 0),
            ("8", 1, 1),
            ("9", 1, 2),
            ("÷", 1, 3),

            ("4", 2, 0),
            ("5", 2, 1),
            ("6", 2, 2),
            ("×", 2, 3),

            ("1", 3, 0),
            ("2", 3, 1),
            ("3", 3, 2),
            ("−", 3, 3),

            ("C", 4, 0),
            ("0", 4, 1),
            ("=", 4, 2),
            ("+", 4, 3)
        ]

        for text, row, column in buttons:

            if text.isdigit():
                command = lambda x=text: self.number(x)

            elif text == "+":
                command = lambda: self.set_operator("+")

            elif text == "−":
                command = lambda: self.set_operator("-")

            elif text == "×":
                command = lambda: self.set_operator("*")

            elif text == "÷":
                command = lambda: self.set_operator("/")

            elif text == "=":
                command = self.calculate

            else:
                command = self.clear

            button = tk.Button(
                self.root,
                text=text,
                font=("Arial", 18),
                width=5,
                height=2,
                command=command
            )

            button.grid(
                row=row,
                column=column,
                padx=4,
                pady=4
            )


# Programm starten
root = tk.Tk()
calculator = Calculator(root)
root.mainloop()

