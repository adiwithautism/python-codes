from PIL import Image
import streamlit as st

#-------------------------Page Config----------------------------------

st.set_page_config(page_title="Queueless App",page_icon="📱",layout="centered")


#-----------SessionState-------------------
if "page" not in st.session_state:
    st.session_state.page="home"
if "user_type" not in st.session_state:
    st.session_state.user_type=None


#-------------------HomePage-----------------

def home_page():

    st.title("QueueLess App")
    st.image(Image.open("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT76ebtAbSBOmbwXgCzPPmr75EskqzOroGbFg&s"),width=400)
    st.subheader("Effortless queue's with queueless!")
    st.markdown("## Choose your role Login as:")

    col1,col2=st.columns(2)

    with col1:
        if st.button("Customer 🙋"):
            st.session_state.page="login"
            st.session_state.user_type="customer"
            st.rerun()

    with col2:
        if st.button("Employee 👔"):
            st.session_state.page="login"
            st.session_state.user_type="employee"
            st.rerun()

#--------------------------Login Page-----------------------

def login_page():
    st.title(f"Login as {st.session_state.user_type.capitalize()}")
    email=st.text_input("Email")
    password=st.text_input("Password",type="password")

    if st.button("Login"):
        if email and password:
            st.success(f"Welcome{st.session_state.user_type.capitalize()}")
            if st.session_state.user_type=="customer":
                st.session_state.page="customer"
                st.rerun()
            if st.session_state.user_type=="employee":
                st.session_state.page="employee"
                st.rerun()
        else:
            st.warning("Please enter full details!")
    st.write("Don't have an Account")
    if st.button("Create Account"):
        st.session_state.page="register"
        st.rerun()

    if st.button("Back to Home"):
        st.session_state.page="home"
        st.rerun()

#-----------------------Register page---------------------------

def register_page():
    st.title(f"Register as {st.session_state.user_type.capitalize()}")
    name=st.text_input("Full Name")
    email=st.text_input("Email")
    password=st.text_input("Password",type="password")

    if st.button("Register Now"):
        if name and email and password:
            st.success(f"Account created for {name}{st.session_state.user_type}")
            st.session_state.page="login"
            st.rerun()
        else:
            st.warning("Please enter all details!")
    if st.button("Back to login"):
        st.session_state.page="login"
        st.rerun()


#----------------------Customer Page--------------------------

def customer_page():
    st.title(f"Welcome to customer dashboard!")
    st.markdown("Welcome to queueless panel")
    st.markdown("""
    - Join a new queue
    - Track your queue
    - Check live queue updates
    """)
    if st.button("Join a queue"):
        st.success("You have successfully joined queue! Assigned token #12 please wait for your turn")
        st.balloons()
    if st.button("Back to Home"):
        st.session_state.page="home"
        st.rerun()

#----------------------------------Employee Page----------------------------------------

def employee_page():
    st.title("Welcome to employee dashboard")
    st.markdown("Manage tokens and queue flow!")
    st.markdown("""
    - Next Token
    - Emergency Case
    - Queue Grace Time
    """)
    if st.button("Next Token"):
        st.success("Next Token #13 Assign")
    if st.button("Back to Home"):
        st.session_state.page="home"
        st.rerun()

if st.session_state.page=="home":
    home_page()
elif st.session_state.page=="login":
    login_page()
elif st.session_state.page=="register":
    register_page()
elif st.session_state.page=="customer":
    customer_page()
elif st.session_state.page=="employee":
    employee_page()
else:
    raise Exception("Unable to find page or invalid page!")











