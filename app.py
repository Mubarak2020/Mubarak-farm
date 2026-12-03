import streamlit as st

st.set_page_config(page_title="Mubarak Farm", page_icon="🌾", layout="centered")

# YOUR WHATSAPP NUMBER - Already Added!
WHATSAPP_NUMBER = "233548505597"

st.markdown("<h1 style='text-align: center; color: #2E7D32;'>🌾 MUBARAK FARM 🌾</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 18px;'>We sell Rice, Maize, and Soya Beans<br>Fresh From The Farm - Direct To You</p>", unsafe_allow_html=True)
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
        msg = f"Hello Mubarak Farm, I want to buy {p['name']}. What is the price?"
        link = f"https://wa.me/{WHATSAPP_NUMBER}?text={msg.replace(' ', '%20')}"
        st.link_button(f"📱 Order {p['name']} on WhatsApp", link, use_container_width=True)
        st.markdown("---")

st.markdown("### 📞 Contact Us")
st.write("Click below to chat with us on WhatsApp")
st.link_button("💬 Chat On WhatsApp Now", f"https://wa.me/{WHATSAPP_NUMBER}", use_container_width=True, type="primary")

st.markdown("---")
st.markdown("<p style='text-align: center; color: grey;'>Mubarak Farm - Kumasi, Ghana 🇬🇭</p>", unsafe_allow_html=True)
