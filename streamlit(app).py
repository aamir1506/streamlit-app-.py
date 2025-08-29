import streamlit as st
st.title("Welcome to Sai Baba Cars Ltd :taxi:")
st.header("Private Hire in St Ives and Surrounding areas")
st.subheader("Book your trip with us today!")
st.text("Contact us at: 01480 468080")
st.text("Email:saibabacars786@gmail.com")

st.info("Details of the Customer" )

name=st.text_input("Enter your name")
phone=st.text_input("Enter your phone number")
email=st.text_input("Enter your email")
pickup=st.text_input("Enter your pickup location")
drop=st.text_input("Enter your drop location")
date=st.date_input("Enter your travel date")
time=st.time_input("Enter your travel time")

if st.button("Submit"):
    st.success("Thank you for booking with Sai Baba Cars Ltd!")
    st.balloons()
    st.write("Here are your booking details:")
    st.write(f"Name: {name}")
    st.write(f"Phone: {phone}")
    st.write(f"Email: {email}")
    st.write(f"Pickup Location: {pickup}")
    st.write(f"Drop Location: {drop}")
    st.write(f"Travel Date: {date}")
    st.write(f"Travel Time: {time}")



