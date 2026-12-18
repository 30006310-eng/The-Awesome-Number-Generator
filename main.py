from random import randint

import numpy as np
import streamlit as st

with st.container():
   st.title("Random Number Generator")
   if st.button("Click me"):
        random_number = randint(1,10)
        st.write(random_number)


