
import streamlit as st
import pandas as pd
import numpy as np
import pickle

st.set_page_config(
    page_title= "Wine type prediction app",
    page_icon= "🍷",
    layout="wide"
)
with open("lr_iris_model_file.pkl","rb") as f:
    lr_model = pickle.load(f)

featrues = ['alcohol',
 'malic_acid',
 'ash',
 'alcalinity_of_ash',
 'magnesium',
 'total_phenols',
 'flavanoids',
 'nonflavanoid_phenols',
 'proanthocyanins',
 'color_intensity',
 'hue',
 'od280/od315_of_diluted_wines',
 'proline']

col1,col2 = st.columns([1,1])

with col1:
  st.subheader("enter the measurements")
  sepal_length=st.slider("sepal length",4.3,7.9,4.3)
  sepal_width=st.slider("sepal width",2.0,4.4,2.0)
  petal_length=st.slider("petal length",1.0,6.9,1.0)
  petal_width=st.slider("petal width",0.1,2.5,0.1)

  predict_button=st.button("predict species")

  with col2:
    st.subheader("prediction result")

    if predict_button:
      input_data=np.array([[sepal_length,sepal_width,petal_length,petal_width]])
      prediction=lr_model.predict(input_data)
      probability=lr_model.predict_proba(input_data)

      species=["setosa","versicolor","virginica"]
      predicted_species=species[prediction[0]]
      st.write("predicted species:",predicted_species)

      prob_df=pd.DataFrame(
          probability,columns=species
        )

      st.markdown("prediction probabilities")
      st.bar_chart(prob_df.T)
    else:
         st.info("Enter the measurements and click on *predict species*")
st.divider()
st.caption("IRIS UI APPLICATION BY USING STREAMLIT")

