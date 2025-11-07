import streamlit as st

#-----------------------------Page Config----------------------------------
st.set_page_config(page_title="QueueLess App",page_icon="📱",layout="centered")

#---------------------------Session State--------------------------------
if "page"not in st.session_state:
    st.session_state.page="home"
if "user_type"not in st.session_state:
    st.session_state.user_type=None    
if "current_token"

#------------------------------Home Page------------------------------------
def home_page():
    st.title("QueueLess App")
    st.logo("C:\Users\dohar\OneDrive\Documents\GitHub\adiwithautism\queueless_ai_logo.png")
    st.subheader("Effortless Queue's with QueueLess App")
    st.markdown("## Choose your option login as:")

    col1,col2=st.columns(2)
    with col1:
        if st.button("Customer🧑"):
            st.session_state.user_type="customer"
            st.session_state.page="login"
            st.rerun()
    with col2:
        if st.button("Employee👩‍💼"):
            st.session_state.user_type="employee"
            st.session_state.page="login"
            st.rerun()

#-------------------------------Login page-------------------------
def login_page():
    st.title(f"Login as {st.session_state.user_type.capitalize()}")
    email=st.text_input("Email")
    password=st.text_input("Password",type="password")

    if st.button("Login"):
        if email and password:
            st.success(f"Welcome {st.session_state.user_type.capitalize()}!")
            if st.session_state.user_type=="customer":
                st.session_state.page="customer"
                st.rerun()
            if st.session_state.user_type=="employee":
                st.session_state.page="employee" 
                st.rerun()   
        else:
            st.warning("Please enter both email and password.")
    st.write("Don't have an account? Sign up") 
    if st.button("Create Account"):
        st.session_state.page="register"
        st.rerun()
    if st.button("Back to Home"):
        st.session_state.page="home"
        st.rerun()

#----------------------------register page---------------------------------------

def register_page():

    st.title(f"Register as {st.session_state.user_type.capitalize()}")
    name=st.text_input("Full Name")
    email=st.text_input("Email")
    password=st.text_input("Password",type="password")

    if st.button("Register Now"):
        if name and email and password:
            st.success(f"Account Created for {name} {st.session_state.user_type}")
            st.session_state.page="login"
            st.rerun()
        else:
            st.warning("Please fill all the fields.")
  
    if st.button("Back to Home"):
        st.session_state.page="home"
        st.rerun()

#----------------------------------Customer Page----------------------------------

def customer_page():
    st.title("Welcome to customer dashboard")
    st.write("Here you can join queues and manage your appointments.")
    st.markdown("""
    - Track queue status
    - Check live queue updates
    - Manage appointments
    """)
    if st.button("Join a Queue"):
        st.success("You have joined the queue successfully! assiged token number is #12 plz wait for your turn.")
        st.balloons()
    if st.button("Logout"):
        st.session_state.page="home"
        st.rerun()

#----------------------------------Employee Page------------------------------------

def employee_page():
    st.title("Welcome to Employee Dashboard")
    st.write("Here you can manage queues and assist customers.")
    if st.button("Manage Queues"):
        st.info("Queues managed successfully!")
        st.balloons()
    if st.button("Generate Reports"):
        st.info("Reports generated successfully!")
        st.balloons()
    if st.button("Manage Appointments"):
        st.info("Appointments managed successfully!")
        st.balloons()
    if st.button("View Current Queues"):
        st.info("Current queues: Token #10, Token #11 are waiting.")
        st.balloons()
    if st.button("Call Next Customer"):
        st.success("Next customer has been called successfully! assign token number is #13.")
        st.balloons()
    if st.button("Logout"):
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
    raise Exception("Page not found or Invalid page state.")            




                         