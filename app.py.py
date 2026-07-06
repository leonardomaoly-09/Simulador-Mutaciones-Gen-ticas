import streamlit as st

st.set_page_config(
    page_title="Simulador de Mutaciones Genéticas",
    page_icon="🧬",
    layout="centered"
)

st.title("🧬 Simulador de Mutaciones Genéticas")

st.markdown("""
### 📚 Objetivo educativo

Este simulador permite observar cómo una mutación puede modificar una secuencia de ADN y afectar la proteína producida.

### 📝 Instrucciones

1. Escriba una secuencia de ADN.
2. Seleccione el tipo de mutación.
3. Indique la posición donde desea realizar la mutación.
4. Presione **Aplicar mutación**.
""")

codigo_genetico = {
    "AUG":"Met",
    "GAA":"Glu",
    "UUU":"Phe",
    "UAA":"STOP",
    "UGA":"STOP",
    "UAG":"STOP"
}

adn = st.text_input(
    "Secuencia de ADN",
    "ATGGAATTT"
).upper()

tipo = st.selectbox(
    "Tipo de mutación",
    ["Sustitución","Inserción","Deleción"]
)

posicion = st.number_input(
    "Posición",
    min_value=1,
    max_value=max(1,len(adn)),
    value=1
)

if tipo != "Deleción":
    nueva_base = st.selectbox(
        "Nueva base",
        ["A","T","C","G"]
    )

if st.button("🧬 Aplicar mutación"):

    if any(base not in "ATCG" for base in adn):
        st.error("Solo se permiten las bases A, T, C y G.")

    else:

        lista = list(adn)

        if tipo == "Sustitución":
            lista[posicion-1] = nueva_base

        elif tipo == "Inserción":
            lista.insert(posicion-1,nueva_base)

        elif tipo == "Deleción":
            lista.pop(posicion-1)

        adn_mutado = "".join(lista)

        arn_original = adn.replace("T","U")
        arn_mutado = adn_mutado.replace("T","U")

        def traducir(arn):

            proteina=[]

            for i in range(0,len(arn)-2,3):

                codon=arn[i:i+3]

                proteina.append(
                    codigo_genetico.get(codon,"?")
                )

            return " - ".join(proteina)

        st.success("Mutación aplicada correctamente.")

        st.subheader("Resultados")

        st.write("### ADN original")
        st.code(adn)

        st.write("### ADN mutado")
        st.code(adn_mutado)

        st.write("### ARN original")
        st.code(arn_original)

        st.write("### ARN mutado")
        st.code(arn_mutado)

        st.write("### Proteína original")
        st.code(traducir(arn_original))

        st.write("### Proteína mutada")
        st.code(traducir(arn_mutado))

        st.info(f"Tipo de mutación aplicada: {tipo}")

        st.warning("""
Las mutaciones pueden modificar la proteína producida.
En algunos casos no producen cambios y en otros pueden generar una proteína incompleta.
""")

st.divider()

st.markdown("### 👩‍💻 Creadores")

st.write("**Maolis Leonardo**")

st.write("**Gabriela Brito**")
