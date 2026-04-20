input streamlit as st
st.title("Hello, Streamlit!")
st.write("This is a simple Streamlit app.")
st.write("You can add more components here, such as charts, images, and interactive widgets.")
st.write("For example, you can create a line chart:")
from turtle import st

from turtle import st

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
data = pd.DataFrame(np.random.randn(100, 2), columns=['x', 'y'])
st.line_chart(data)     
st.write("You can also add an image:")
from PIL import Image
image = Image.open('path_to_your_image.jpg')
st.image(image, caption='Sample Image', use_column_width=True)