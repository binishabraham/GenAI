import numpy as np
import pandas as pd
import streamlit as st
import pickle as pkl

st.set_page_config(
    page_title= "iris prediction app",
    page_icon="🧊",
    layout="wide"
)

with open("iris_knn.pkl","rb") as f:
    model = pkl.load(f)

st.title("iris flower prediction app")
st.markdown("predict the type of iris flower based on its measurements")
st.divider()

col1,col2 = st.columns([2,2])
with col1:
    st.subheader("enter the measurements")
    sepal_length = st.slider("sepal_length",4.3,7.9,4.3)
    sepal_width = st.slider("sepal_width",2.0,4.4,2.0)
    petal_length = st.slider("petal_length",1.0,6.9,1.0)
    petal_width = st.slider("petal_width",0.1,2.5,0.1)

    predict_button = st.button("predict species")

with col2:
    st.subheader("prediction result")
    if predict_button:
        input_data = np.array([[sepal_length,sepal_width,petal_length,petal_width]])
        prediction = model.predict(input_data)
        probability = model.predict_proba(input_data)

        species = ["setosa","versicolor","virginica"]
        predicted_species = species[prediction[0]]
        st.write("predicted species: ",predicted_species)
        
        prob_df = pd.DataFrame(
            probability,columns = species
        )
        st.markdown("prediction probabilities")
        st.bar_chart(prob_df.T)
    else:
        st.info("Enter the measurements and click on *predict species*")
