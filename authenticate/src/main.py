import streamlit as st
import polars as pl

# intialize the state
DEFAULTS = {
    'username' : '',
    'pwd' : '',
    'pwd_correct': False,
    'form_submitted': False,
}

for key, value in DEFAULTS.items():
    st.session_state.setdefault(key, value)

# def check_password(pwd: str) -> bool:
#     # In a real application, you should hash the password and check against a secure database
#     import hmac
#     return hmac.compare_digest(pwd, st.secrets['password'])

# check if login credentials are correct
def check_login():
    st.session_state['form_submitted'] = True

    if (
        st.session_state['username'] == st.secrets['username'] and
        st.session_state['pwd'] == st.secrets['password']
    ):
        st.session_state['pwd_correct'] = True
        st.session_state['pwd'] = ''  # Clear the password from session state for security
    else:
        st.session_state['pwd_correct'] = False
        st.session_state['pwd'] = ''  # Clear the password from session state for security

# function to check if the password is correct
def check_password():
    # check if the form is submitted
    st.session_state['form_submitted'] = True
    # check if the password is correct
    # we can use the secrets management of streamlit to store the password securely
    if st.session_state['pwd'] == st.secrets['password']:
        st.session_state['pwd_correct'] = True
        st.session_state['pwd'] = ''  # Clear the password from session state for security
    else:
        st.session_state['pwd_correct'] = False
        st.session_state['pwd'] = ''  # Clear the password from session state for security

# function to display the login form
def display_login_form():
    with st.form(key='login_form'):
        st.text_input('Enter username', key='username')
        st.text_input('Enter password', type='password', key='pwd')     
        submit_button = st.form_submit_button(label='Login', on_click=check_login)

if st.session_state['pwd_correct']:
    st.success('Login successful! You can now access the application.')
elif st.session_state['form_submitted']:
    st.error('Incorrect password. Please try again.')
    display_login_form()
else:
    display_login_form()


st.write(st.session_state)