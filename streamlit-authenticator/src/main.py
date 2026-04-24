import streamlit as st
import yaml
from yaml.loader import SafeLoader
import streamlit_authenticator as stauth


# Open YAML file
with open('config.yaml') as file:
    config = yaml.load(file, Loader=SafeLoader)

# Create authenticator object
authenticator = stauth.Authenticate(
    config['credentials'],
    config['cookie']['name'],
    config['cookie']['key'],
    config['cookie']['expiry_days']
)
# render the login widget
# it will render at the 'main' but we could also change it to 'sidebar' or any other location
authenticator.login('main')

st.write(st.session_state)

# authenticate users
if st.session_state['authentication_status']:
    authenticator.logout('Logout', 'main', key='unique_key')
    st.write(f'Welcome *{st.session_state["name"]}*')
    st.title('Some content')
elif st.session_state['authentication_status'] is False:
    st.error('Username/password is incorrect')
elif st.session_state['authentication_status'] is None:
    st.warning('Please enter your username and password.')

# password reset widget
if st.session_state['authentication_status']:
    st.subheader('Reset password')
    try:
        if authenticator.reset_password(st.session_state['username']):
            with open('config.yaml', 'w') as file:
                yaml.dump(config, file, default_flow_style=False)
            st.success('Password modified successfully')
    except Exception as e:
        st.error(e)

# register a new user
if st.session_state['authentication_status']:
    st.subheader('Register user')
    try:
        email, username, name = authenticator.register_user()
        if email:
            with open('config.yaml', 'w') as file:
                yaml.dump(config, file, default_flow_style=False)
            st.success('User registered successfully')
    except Exception as e:
        st.error(e)

# forgot password widget
if st.session_state['authentication_status'] is False:
    st.subheader('Forgot password?')
    try:
        username, email, new_password = authenticator.forgot_password()
        if username:
            with open('config.yaml', 'w') as file:
                yaml.dump(config, file, default_flow_style=False)
            st.success('Password reset successfully')
    except Exception as e:
        st.error(e)

# update user details
if st.session_state['authentication_status']:
    st.subheader('Update user details')
    try:
        if authenticator.update_user_details(st.session_state['username']):
            with open('config.yaml', 'w') as file:
                yaml.dump(config, file, default_flow_style=False)
            st.success('User details updated successfully')
    except Exception as e:
        st.error(e)