import streamlit as st

st.title("Session State Management")

st.write('Here is the session state:')
st.write(st.session_state)
st.button('Update state')

# set the value using the key-value syntax
if 'key' not in st.session_state:
    st.session_state['key'] = 'value'

# set the value using the attribute syntax
if 'key2' not in st.session_state:
    st.session_state.key2 = 'value2'    

# read value of the session state
st.write('The value of key is:', st.session_state['key'])
st.write('The value of key2 is:', st.session_state.key2)

# update the values in the state
st.session_state['key'] = 'new_value'
st.session_state.key2 = 'updated_value2'

# delete item in the state
del st.session_state['key']
del st.session_state.key2   

