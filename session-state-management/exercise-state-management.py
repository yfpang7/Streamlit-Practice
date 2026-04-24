import streamlit as st

st.title('Exercise: State Management')
st.subheader('Temperature Conversion')

# initialize state with temperature values
# use freezing point of water as default value for celsius, fahrenheit and kelvin
if 'celsius' not in st.session_state:
    st.session_state.celsius = 0.0
if 'fahrenheit' not in st.session_state:
    st.session_state.fahrenheit = 32.0
if 'kelvin' not in st.session_state:
    st.session_state.kelvin = 273.15

# converting celsius to fahrenheit and kelvin
def convert_celsius():
    celsius = st.session_state.celsius
    st.session_state.fahrenheit = celsius * 9/5 + 32
    st.session_state.kelvin = celsius + 273.15 

def convert_fahrenheit():
    fahrenheit = st.session_state.fahrenheit
    st.session_state.celsius = (fahrenheit - 32) * 5/9
    st.session_state.kelvin = st.session_state.celsius + 273.15

def convert_kelvin():
    kelvin = st.session_state.kelvin
    st.session_state.celsius = kelvin - 273.15
    st.session_state.fahrenheit = st.session_state.celsius * 9/5 + 32

# write a callback that adds whatever number the user
# inputs to the celsius box. Use args
def add_to_celsius(num):
    st.session_state.celsius += num
    convert_celsius()
    

# write a callback that sets the temperatures depending on
# which button the user clicks. Use kwargs to determine which button was clicked and update the state accordingly. For example, if the user clicks the 'Convert from Fahrenheit' button, the callback should convert the value in the fahrenheit input to celsius and kelvin and update the state.
def set_temperatures(**kwargs):
    st.session_state.celsius = kwargs.get('celsius', 0)
    st.session_state.fahrenheit = kwargs.get('fahrenheit', 32)
    st.session_state.kelvin = kwargs.get('kelvin', 273.15)


col1, col2, col3 = st.columns(3)

with col1:
    celsius = st.number_input('Celsius', key='celsius', on_change=convert_celsius)
   
with col2:
    fahrenheit = st.number_input('Fahrenheit', key='fahrenheit', on_change=convert_fahrenheit)

with col3:
    kelvin = st.number_input('Kelvin', key='kelvin', on_change=convert_kelvin)

# hook up the 4th call back to the button. Use args
col1, _, _ = st.columns(3)
num = col1.number_input('Add to Celsius', step=1)
col1.button('Add', type='primary', on_click=add_to_celsius, args=(num,)) 

col1, col2, col3 = st.columns(3)
# hook up the last callback to each button. use kwargs to determine which button was clicked and update the state accordingly
col1.button('Freezing point of water', on_click=set_temperatures, kwargs={'celsius': 0.0, 'fahrenheit': 32.0, 'kelvin': 273.15}, width= 'stretch')
col2.button('Boiling point of water', on_click=set_temperatures, kwargs={'celsius': 100.0, 'fahrenheit': 212.0, 'kelvin': 373.15}, width= 'stretch')
col3.button('Absolute zero', on_click=set_temperatures, kwargs={'celsius': -273.15, 'fahrenheit': -459.67, 'kelvin': 0.0}, width= 'stretch')

st.write(st.session_state)