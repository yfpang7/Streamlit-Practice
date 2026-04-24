import streamlit as st

# Give your app a title
st.title("My Streamlit App")

st.divider()

# Header
st.header("Welcome to my app!")

# Subheader
st.subheader("This is a subheader")

# Markdown
st.markdown("This is some **markdown** text. You can use *italics* and `code` formatting.")
st.markdown("# Header 1")
st.markdown("## Header 2")
st.markdown("### Header 3")

# Caption
st.caption("This is a caption for an image or a section.")

# Code Block
code = '''def hello_world():
    print("Hello, World!")
'''
st.code(code, language='python')

# more code blocks
st.code('''import pandas as pd
import numpy as np''', language='python')

# Prefomrmed Text
st.text("This is some preformatted text.")

# Latex
st.latex(r'''E = mc^2''')

# Divider
st.text('Text above divider')
st.divider()
st.text('Text below divider')

# st.write
st.write("This is a simple way to display text, data, and more.")
st.write("You can also display dataframes, charts, and other objects with st.write.")
st.write('This is a **bold** statement with *italics* and `code` formatting.')
st.write("# This is a header using st.write")