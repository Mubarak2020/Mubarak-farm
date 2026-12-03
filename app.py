import streamlit as st

st.set_page_config(page_title="Mubarak Farm", page_icon="🌾", layout="centered")

WHATSAPP_NUMBER = "233548505597"

st.markdown("<h1 style='text-align: center; color: #2E7D32;'>🌾 MUBARAK FARM 🌾</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>Fresh Rice, Maize & Soya Beans<br>Direct From The Farm To You</p>", unsafe_allow_html=True)
st.markdown("---")

# --- CUSTOMER DETAILS ---
st.markdown("### 👋 Welcome! Let's Know You")

customer_name = st.text_input("1. What is your name?")
customer_location = st.text_input("2. Where are you coming from? (Your town / area - e.g. Tamale, Savelugu, Kumasi)")

if customer_name:
    st.success(f"Nice to meet you, {customer_name}! 👋 Welcome to Mubarak Farm.")

if customer_location:
    st.success(f"Oh, you are coming from {customer_location}! Good, we can deliver to you.")

# SUBMIT BUTTON - Sends to you on WhatsApp
if st.button("✅ Submit My Details", use_container_width=True, type="primary"):
    if not customer_name:
        st.warning("Please type your name first!")
    elif not customer_location:
        st.warning("Please tell us where you are coming from!")
    else:
        st.success(f"Thank you {customer_name} from {customer_location}! Your details are ready. Click below to send them to us on WhatsApp 👇")
        msg = f"Hello Mubarak Farm, My name is {customer_name}. I am coming from {customer_location}. I want to buy from you."
        link = f"https://wa.me/{WHATSAPP_NUMBER}?text={msg.replace(' ', '%20')}"
        st.link_button("📱 Send My Details To Mubarak Farm On WhatsApp", link, use_container_width=True)

st.markdown("---")

# --- PRODUCTS ---
products = [
    {"name": "Rice", "desc": "Clean, quality rice. Good for home and market."},
    {"name": "Maize", "desc": "Fresh dried maize. Good for food and animal feed."},
    {"name": "Soya Beans", "desc": "Quality soya beans. High protein, well dried."},
]

for p in products:
    st.markdown(f"### {p['name']}")
    st.write(p['desc'])
    st.markdown("**Price:** Ask For Price - Call / WhatsApp Us")
    name_part = f"My name is {customer_name}. I am coming from {customer_location}. " if customer_name and customer_location else ""
    msg = f"Hello Mubarak Farm, {name_part}I want to buy {p['name']}. What is the price?"
    link = f"https://wa.me/{WHATSAPP_NUMBER}?text={msg.replace(' ', '%20')}"
    st.link_button(f"Order {p['name']} on WhatsApp", link, use_container_width=True)
    st.markdown("---")

st.markdown("### Delivery")
st.write("We do Delivery Before Payment in Tamale!")

st.markdown("### Contact Us")
st.link_button("Chat On WhatsApp Now", f"https://wa.me/{WHATSAPP_NUMBER}", use_container_width=True, type="primary")
st.markdown("<p style='text-align: center; color: grey;'>Mubarak Farm - Tamale, Ghana</p>", unsafe_allow_html=True)
