import streamlit as st

# App title
st.set_page_config(page_title="Calculator", page_icon="🧮")
st.title("🧮 Simple Streamlit Calculator")

# Input fields
num1 = st.number_input("Enter first number:", step=1.0, format="%.2f")
num2 = st.number_input("Enter second number:", step=1.0, format="%.2f")

# Operation selection
operation = st.selectbox("Select operation:", ["Add", "Subtract", "Multiply", "Divide"])

# Calculate button
if st.button("Calculate"):
    if operation == "Add":
        result = num1 + num2
        st.success(f"Result: {num1} + {num2} = {result}")
    elif operation == "Subtract":
        result = num1 - num2
        st.success(f"Result: {num1} - {num2} = {result}")
    elif operation == "Multiply":
        result = num1 * num2
        st.success(f"Result: {num1} × {num2} = {result}")
    elif operation == "Divide":
        if num2 == 0:
            st.error("Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            st.success(f"Result: {num1} ÷ {num2} = {result}")
