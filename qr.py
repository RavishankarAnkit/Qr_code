import streamlit as st
import qrcode
from urllib.parse import quote
from PIL import Image

st.title("UPI QR Code Generator")

# User inputs
upi_id = st.text_input("Enter UPI ID", "8660972945@ptsbi")
name = st.text_input("Enter Name", "RavishankarAnkit")
amount = st.text_input("Enter Amount", "100")

if st.button("Generate QR"):

    # Encode name
    name = quote(name)

    # Create UPI link
    upi_link = f"upi://pay?pa={upi_id}&pn={name}&am={amount}&cu=INR"

    # Generate QR
    img = qrcode.make(upi_link)

    # Save image
    img.save("upi_qr.png")

    # Show QR
    qr = Image.open("upi_qr.png")
    st.image(qr, caption="UPI QR Code")

    # Show UPI link
    st.write("UPI Link:")
    st.code(upi_link)
