import streamlit as st
import math

st.set_page_config(
    page_title="Calculator",
    page_icon="🧮",
    layout="centered"
)

# -----------------------------
# SESSION STATE
# -----------------------------

if "display" not in st.session_state:
    st.session_state.display = "0"

if "expression" not in st.session_state:
    st.session_state.expression = ""

if "memory" not in st.session_state:
    st.session_state.memory = 0

if "history" not in st.session_state:
    st.session_state.history = []

if "new_number" not in st.session_state:
    st.session_state.new_number = True


# -----------------------------
# FUNKTIONEN
# -----------------------------

def add_number(number):
    if st.session_state.new_number or st.session_state.display == "0":
        st.session_state.display = str(number)
        st.session_state.new_number = False
    else:
        st.session_state.display += str(number)


def add_decimal():
    if st.session_state.new_number:
        st.session_state.display = "0."
        st.session_state.new_number = False
    elif "." not in st.session_state.display:
        st.session_state.display += "."


er.mainloop()def clear():
    st.session_state.display = "0"
    st.session_state.expression = ""
    st.session_state.new_number = True


def delete():
    if len(st.session_state.display) > 1:
        st.session_state.display = st.session_state.display[:-1]
    else:
        st.session_state.display = "0"


def change_sign():
    try:
        number = float(st.session_state.display)
        number *= -1

        if number.is_integer():
            st.session_state.display = str(int(number))
        else:
            st.session_state.display = str(number)

    except:
        pass


def percentage():
    try:
        number = float(st.session_state.display)
        number /= 100

        if number.is_integer():
            st.session_state.display = str(int(number))
        else:
            st.session_state.display = str(number)

    except:
        pass


def calculate_expression(expression):
    try:
        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")
        expression = expression.replace("−", "-")

        # Sichere Umgebung für mathematische Funktionen
        allowed = {er.mainloop()
            "sin": lambda x: math.sin(math.radians(x)),
            "cos": lambda x: math.cos(math.radians(x)),
            "tan": lambda x: math.tan(math.radians(x)),
            "sqrt": math.sqrt,
            "log": math.log10,
            "ln": math.log,
            "pi": math.pi,
            "e": math.e,
            "abs": abs
        }

        result = eval(expression, {"__builtins__": {}}, allowed)

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return result

    except:
        return "Error"


def equals():
    if not st.session_state.expression:
        return

    full_expression = (
        st.session_state.expression +
        st.session_state.display
    )

    result = calculate_expression(full_expression)

    if result == "Error":
        st.session_state.display = "Error"
    else:
        st.session_state.history.insert(
            0,
            f"{full_expression} = {result}"
        )

        st.session_state.display = str(result)

    st.session_state.expression = ""
    st.session_state.new_number = True


def operator(op):
    if st.session_state.display == "Error":
        clear()

    st.session_state.expression += (
        st.session_state.display + op
    )

    st.session_state.new_number = True


def square():
    try:
        number = float(st.session_state.display)
        result = number ** 2

        st.session_state.history.insert(
            0,
            f"{number}² = {result}"
        )

        st.session_state.display = str(result)
        st.session_state.new_number = True

    except:
        st.session_state.display = "Error"


def power():
    operator("**")


def square_root():
    try:
        number = float(st.session_state.display)
        result = math.sqrt(number)

        st.session_state.history.insert(
            0,
            f"√{number} = {result}"
        )

        st.session_state.display = str(result)
        st.session_state.new_number = True

    except:
        st.session_state.display = "Error"


def reciprocal():
    try:
        number = float(st.session_state.display)

        if number == 0:
            st.session_state.display = "Error"
            return

        result = 1 / number

        st.session_state.display = str(result)
        st.session_state.new_number = True

    except:
        st.session_state.display = "Error"


def scientific_function(function):
    try:
        number = float(st.session_state.display)

        if function == "sin":
            result = math.sin(math.radians(number))

        elif function == "cos":
            result = math.cos(math.radians(number))

        elif function == "tan":
            result = math.tan(math.radians(number))

        elif function == "log":
            result = math.log10(number)

        elif function == "ln":
            result = math.log(number)

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        st.session_state.display = str(result)
        st.session_state.new_number = True

    except:
        st.session_state.display = "Error"


# -----------------------------
# CSS DESIGN
# -----------------------------

st.markdown(
    """
    <style>

    .stApp {
        background: #000000;
        color: white;
    }

    .calculator {
        max-width: 430px;
        margin: auto;
        padding: 15px;
    }

    .title {
        text-align: center;
        font-size: 25px;
        font-weight: 600;
        margin-bottom: 20px;
    }

    .display {
        background: #000;
        color: white;
        font-size: 55px;
        text-align: right;
        padding: 20px 10px;
        border-radius: 20px;
        min-height: 90px;
        overflow-x: auto;
    }

    div.stButton > button {
        height: 70px;
        border-radius: 50px;
        border: none;
        font-size: 24px;
        font-weight: 500;
        background: #333333;
        color: white;
        transition: 0.15s;
    }

    div.stButton > button:hover {
        background: #555555;
        color: white;
    }

    div.stButton > button:active {
        transform: scale(0.94);
    }

    .orange button {
        background: #ff9500 !important;
        color: white !important;
    }

    .gray button {
        background: #a5a5a5 !important;
        color: black !important;
    }

    .scientific button {
        background: #1c1c1e !important;
        font-size: 17px !important;
    }

    .history {
        background: #1c1c1e;
        padding: 15px;
        border-radius: 15px;
        margin-top: 20px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# UI
# -----------------------------

st.markdown(
    '<div class="calculator">',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="title">Calculator</div>',
    unsafe_allow_html=True
)er.mainloop()

# Anzeige
st.markdown(
    f"""
    <div class="display">
        {st.session_state.display}
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")


# -----------------------------
# SCIENTIFIC BUTTONS
# -----------------------------

st.markdown("### Wissenschaftlich")

row = st.columns(5)

with row[0]:
    if st.button("sin", use_container_width=True):
        scientific_function("sin")

with row[1]:
    if st.button("cos", use_container_width=True):
        scientific_function("cos")

with row[2]:
    if st.button("tan", use_container_width=True):
        scientific_function("tan")

with row[3]:
    if st.button("log", use_container_width=True):
        scientific_function("log")

with row[4]:
    if st.button("ln", use_container_width=True):
        scientific_function("ln")


row = st.columns(5)

with row[0]:
    if st.button("x²", use_container_width=True):
        square()

with row[1]:
    if st.button("xʸ", use_container_width=True):
        power()

with row[2]:
    if st.button("√", use_container_width=True):
        square_root()

with row[3]:
    if st.button("1/x", use_container_width=True):
        reciprocal()

with row[4]:
    if st.button("π", use_container_width=True):
