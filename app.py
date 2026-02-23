import streamlit as st
import json
import os
import random
import string

# ---------- Page Config ----------
st.set_page_config(page_title="Smart Bank", page_icon="🏦", layout="wide")

# ---------- Custom CSS ----------
st.markdown("""
<style>
body {
    background: linear-gradient(to right, #1e3c72, #2a5298);
}
.stApp {
    background: linear-gradient(to right, #1e3c72, #2a5298);
    color: white;
}
div.stButton > button {
    background-color: #00c6ff;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
}
div.stButton > button:hover {
    background-color: #0072ff;
}
</style>
""", unsafe_allow_html=True)

DATABASE = "data.json"

# ---------- Load Data ----------
if not os.path.exists(DATABASE):
    with open(DATABASE, "w") as f:
        json.dump([], f)

with open(DATABASE, "r") as f:
    data = json.load(f)

def save_data():
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)

def generate_account():
    alpha = random.choices(string.ascii_letters, k=4)
    digit = random.choices(string.digits, k=8)
    acc = alpha + digit
    random.shuffle(acc)
    return "".join(acc)

# ---------- Header ----------
st.markdown("<h1 style='text-align:center;'>🏦 Smart Bank Dashboard</h1>", unsafe_allow_html=True)

menu = st.sidebar.radio("Navigation", [
    "🏠 Home",
    "🆕 Create Account",
    "💰 Deposit",
    "💸 Withdraw",
    "📄 Account Details"
])

# ---------- Home ----------
if menu == "🏠 Home":
    st.subheader("Welcome to Smart Bank 💳")

    total_users = len(data)
    total_balance = sum(user["balance"] for user in data)

    col1, col2 = st.columns(2)
    col1.metric("👥 Total Customers", total_users)
    col2.metric("💵 Total Bank Balance", f"₹ {total_balance}")

# ---------- Create Account ----------
elif menu == "🆕 Create Account":
    st.subheader("Create New Account")

    col1, col2 = st.columns(2)

    name = col1.text_input("Name")
    email = col1.text_input("Email")
    age = col1.number_input("Age", min_value=1)
    phone = col2.text_input("Phone")
    pin = col2.text_input("4 Digit PIN", type="password")

    if st.button("Create Account"):
        if age < 18:
            st.error("Must be 18+")
        elif len(phone) != 10 or len(pin) != 4:
            st.error("Invalid Phone or PIN")
        else:
            acc_no = generate_account()
            user = {
                "name": name,
                "email": email,
                "age": age,
                "phonenumber": int(phone),
                "pin": pin,
                "AccountNo.": acc_no,
                "balance": 0
            }
            data.append(user)
            save_data()
            st.success("Account Created Successfully 🎉")
            st.info(f"Your Account Number: {acc_no}")

# ---------- Deposit ----------
elif menu == "💰 Deposit":
    st.subheader("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):
        user = next((i for i in data if i["AccountNo."] == acc and i["pin"] == pin), None)
        if user:
            user["balance"] += amount
            save_data()
            st.success("Deposit Successful ✅")
        else:
            st.error("Invalid Credentials")

# ---------- Withdraw ----------
elif menu == "💸 Withdraw":
    st.subheader("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):
        user = next((i for i in data if i["AccountNo."] == acc and i["pin"] == pin), None)
        if user:
            if user["balance"] < amount:
                st.error("Insufficient Balance ❌")
            else:
                user["balance"] -= amount
                save_data()
                st.success("Withdrawal Successful 💸")
        else:
            st.error("Invalid Credentials")

# ---------- Details ----------
elif menu == "📄 Account Details":
    st.subheader("View Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show Details"):
        user = next((i for i in data if i["AccountNo."] == acc and i["pin"] == pin), None)
        if user:
            st.markdown("### 📊 Account Information")
            st.write("👤 Name:", user["name"])
            st.write("📧 Email:", user["email"])
            st.write("📱 Phone:", user["phonenumber"])
            st.write("💰 Balance: ₹", user["balance"])
        else:
            st.error("Invalid Credentials")