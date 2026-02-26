import streamlit as st
import cv2
from PIL import Image
import requests
import numpy as np

st.write("streamlit is great")


tab1,tab2 = st.tabs(["Detected","Oroginal"])
uploaded_file = st.file_uploader("upload an image", type= ["jpg","jpeg","png"])
if uploaded_file:
    image = Image.open(uploaded_file)
else:
    image = Image.open(requests.get("https://picsum.photos/200/120",stream=True).raw)

edges = cv2.Canny(np.array(image), 100, 200)
tab1.image(edges, use_container_width=True)
tab2.image(image, use_container_width=True)