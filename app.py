
import streamlit as st

# Title
st.title("🧮 Agentic Calculator")

# Create two columns
col1, col2 = st.columns(2)

# Column 1
with col1:
    num1 = st.number_input("First Number", value=0.0)

# Column 2
with col2:
    num2 = st.number_input("Second Number", value=0.0)

# Dropdown for operation
operation = st.selectbox(
    "Select Operation",
    ["Add", "Subtract", "Multiply", "Divide"]
)

# Calculate button
if st.button("Calculate"):

    if operation == "Add":
        result = num1 + num2

    elif operation == "Subtract":
        result = num1 - num2

    elif operation == "Multiply":
        result = num1 * num2

    elif operation == "Divide":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("❌ Cannot divide by zero.")
            st.stop()

    # Display result
    st.success(f"✅ Result: {result}")