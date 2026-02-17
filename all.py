import streamlit as st

st.title("IMC")

poids = st.number_input("entrer votre poids")
taille = st.number_input("entrer votre taille")

if st.button("Calcul"):
    imc= poids/(taille**2)
    st.write(imc)
    if imc<18.5:
        st.warning("Maigre")
    elif 18.5<imc<25:
        st.warning("Corps normal")
    elif 25<imc<30:
        st.warning("Surpoids")
    elif imc>30:
        st.warrning("Obese")
    else:
        st.warning("Ceci n'est pas un nombre")
    

