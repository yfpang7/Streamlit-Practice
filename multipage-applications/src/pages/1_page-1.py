import streamlit as st

st.title('First Page')

x1 = st.session_state.get('x1_val', 0)
x2 = st.session_state.get('x2_val', 0)


st.write(f'You picked {x1} and {x2} on the homepage')


st.subheader(f'The product of {x1} and {x2} is {st.session_state.get("product", 0)}')

st.markdown("""### Check the next page for the results of the multiplication""")

st.write(st.session_state)