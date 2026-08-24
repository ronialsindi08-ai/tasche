import streamlit as st

st.set_page_config(page_title="Taschenrechner", page_icon="🧮")

st.title("🧮 Taschenrechner")

# Speicher initialisieren
if "display" not in st.session_state:
    st.session_state.display = "0"

if "first_number" not in st.session_state:
    st.session_state.first_number = None

if "operator" not in st.session_state:
    st.session_state.operator = None

if "new_number" not in st.session_state:
    st.session_state.new_number = True


def number_click(number):
    if st.session_state.new_number or st.session_state.display == "0":
        st.session_state.display = str(number)
        st.session_state.new_number = False
    else:
        st.session_state.display += str(number)


def operator_click(operator):
    st.session_state.first_number = float(st.session_state.display)
    st.session_state.operator = operator
    st.session_state.new_number = True


def calculate():
    if (
        st.session_state.first_number is None
        or st.session_state.operator is None
    ):
        return

    second_number = float(st.session_state.display)
    first_number = st.session_state.first_number
    operator = st.session_state.operator

    if operator == "+":
        result = first_number + second_number

    elif operator == "-":
        result = first_number - second_number

    elif operator == "*":
        result = first_number * second_number

    elif operator == "/":
        if second_number == 0:
            st.session_state.display = "Fehler"
            st.session_state.first_number = None
            st.session_state.operator = None
            st.session_state.new_number = True
            return

        result = first_number / second_number

    # Ganze Zahlen ohne .0 anzeigen
    if result.is_integer():
        st.session_state.display = str(int(result))
    else:
        st.session_state.display = str(result)

    st.session_state.first_number = None
    st.session_state.operator = None
    st.session_state.new_number = True


def clear():
    st.session_state.display = "0"
    st.session_state.first_number = None
    st.session_state.operator = None
    st.session_state.new_number = True


# Anzeige
st.text_input(
    "Ergebnis",
    value=st.session_state.display,
    disabled=True
)

# Tasten
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("7", use_container_width=True):
        number_click(7)

with col2:
    if st.button("8", use_container_width=True):
        number_click(8)

with col3:
    if st.button("9", use_container_width=True):
        number_click(9)

with col4:
    if st.button("÷", use_container_width=True):
        operator_click("/")


col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("4", use_container_width=True):
        number_click(4)

with col2:
    if st.button("5", use_container_width=True):
        number_click(5)

with col3:
    if st.button("6", use_container_width=True):
        number_click(6)

with col4:
    if st.button("×", use_container_width=True):
        operator_click("*")


col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("1", use_container_width=True):
        number_click(1)

with col2:
    if st.button("2", use_container_width=True):
        number_click(2)

with col3:
    if st.button("3", use_container_width=True):
        number_click(3)

with col4:
    if st.button("-", use_container_width=True):
        operator_click("-")


col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("0", use_container_width=True):
        number_click(0)

with col2:
    if st.button("C", use_container_width=True):
        clear()

with col3:
    if st.button("=", use_container_width=True):
        calculate()

with col4:
    if st.button("+", use_container_width=True):
        operator_click("+")

