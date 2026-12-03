import streamlit as st

st.title("Welcome to Mubarak's Farm 🌾")
st.write("We sell rice, maize, and soya beans")

name = st.text_input("What is your name? ")
item = st.selectbox("What do you want to buy?", ["rice", "maize", "soya beans"])
how_many = st.number_input("How many bags do you want?", min_value=1, step=1)

if st.button("Calculate Total Price"):
    st.success(f"Nice to meet you, {name}!")
    price_per_item = 500
    total_cost = how_many * price_per_item
    st.write(f"The total cost for {how_many} {item} is {total_cost} cedis")
    st.write("Thank you for buying from us!")
    st.write("---")
st.write("### 📞 Contact & Payment")
st.write("Order on WhatsApp and pay with MTN MoMo")

st.link_button("Chat on WhatsApp", "https://wa.me/+233548505597")

st.write("**MTN MoMo:** 0548505597 - Name: Rahima Suale")
st.write("Send your MoMo receipt on WhatsApp to confirm your order!")