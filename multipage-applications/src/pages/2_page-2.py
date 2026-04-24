import streamlit as st

st.title('Page 2')

product = st.session_state.get('product', 0)

st.write(f'The product of the two numbers you picked on the homepage is {product}')
st.write(st.session_state)