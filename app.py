import streamlit as st

st.set_page_config(page_title="Mubarak Farm", page_icon="🌾", layout="centered")

WHATSAPP_NUMBER = "233548505597"

st.markdown("<h1 style='text-align: center; color: #2E7D32;'>🌾 MUBARAK FARM 🌾</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>Fresh Rice, Maize & Soya Beans<br>Direct From The Farm To You</p>", unsafe_allow_html=True)
st.markdown("---")

# --- ASK CUSTOMER NAME ---
st.markdown("### 👋 Welcome! Who Are We Talking To?")
customer_name = st.text_input("What is your name? Please type your name here:")

if customer_name:
    st.success(f"Nice to meet you, {customer_name}! 👋 Welcome to Mubarak Farm. We are happy to serve you!")
    st.write(f"Hello {customer_name}, please choose what you want to buy below 👇")
else:
    st.info("Please type your name above so we can welcome you properly 😊")

st.markdown("---")

products = [
    {"name": "🍚 Rice", "desc": "Clean, quality rice. Good for home and market."},
    {"name": "🌽 Maize", "desc": "Fresh dried maize. Good for food and animal feed."},
    {"name": "🫘 Soya Beans", "desc": "Quality soya beans. High protein, well dried."},
]

for p in products:
    with st.container():
        st.markdown(f"### {p['name']}")
        st.write(p['desc'])
        st.markdown("**Price:** Ask For Price - Call / WhatsApp Us")
        # Use customer name in WhatsApp message if they gave it
        name_part = f"My name is {customer_name}. " if customer_name else ""
        msg = f"Hello Mubarak Farm, {name_part}I want to buy {p['name']}. What is the price?"
        link = f"https://wa.me/{WHATSAPP_NUMBER}?text={msg.replace(' ', '%20')}"
        st.link_button(f"📱 Order {p['name']} on WhatsApp", link, use_container_width=True)
        st.markdown("---")

st.markdown("### 📞 Contact Us")
st.link_button("💬 Chat On WhatsApp Now", f"https://wa.me/{WHATSAPP_NUMBER}", use_container_width=True, type="primary")
st.markdown("<p style='text-align: center; color: grey;'>Mubarak Farm - Tamale, Ghana 🇬🇭</p>", unsafe_allow_html=True delivery before payment)
