import streamlit as st

st.set_page_config(page_title="ATM Simulator", page_icon="🏦")

st.title("🏦 ATM Banking System")

# Initialize balance
if "balance" not in st.session_state:
    st.session_state.balance = 10000

menu = st.selectbox(
    "Choose an operation",
    ["Deposit", "Withdraw", "Check Balance"]
)

if menu == "Deposit":
    amount = st.number_input("Enter deposit amount", min_value=1)

    if st.button("Deposit"):
        st.session_state.balance += amount
        st.success(f"₹{amount} deposited successfully.")
        st.info(f"Current Balance: ₹{st.session_state.balance}")

elif menu == "Withdraw":
    amount = st.number_input("Enter withdrawal amount", min_value=1)

    if st.button("Withdraw"):

        if amount > 100000:
            st.error("You can withdraw up to ₹100000 only.")

        elif amount > st.session_state.balance:
            st.error("Insufficient Balance.")

        else:
            st.session_state.balance -= amount
            st.success(f"₹{amount} withdrawn successfully.")
            st.info(f"Current Balance: ₹{st.session_state.balance}")

else:
    st.metric("Current Balance", f"₹{st.session_state.balance}")
