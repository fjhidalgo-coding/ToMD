import tempfile
from pathlib import Path

import streamlit as st
from markitdown import MarkItDown

st.set_page_config(page_title="PDF a Markdown", layout="centered")
st.title("Convertir PDF a Markdown")
st.write("Sube un PDF y convierte su contenido a Markdown usando MarkItDown.")

uploaded_file = st.file_uploader("Selecciona un fichero PDF")

if uploaded_file is not None:
    endpoint = "<document_intelligence_endpoint>"

    with st.spinner("Convirtiendo PDF a Markdown..."):
        try:
            with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                tmp_path = Path(tmp_file.name)

            md = MarkItDown()
            result = md.convert(tmp_path)
            markdown_text = result.text_content

            st.success("Conversión completada")

            st.download_button(
                label="Descargar Markdown",
                data=markdown_text,
                file_name="converted.md",
                mime="text/markdown",
            )
        except Exception as exc:
            st.error("Error al convertir el PDF. Comprueba el endpoint y vuelve a intentarlo.")
            st.write(f"Detalles: {exc}")
        finally:
            try:
                tmp_path.unlink()
            except Exception:
                pass
else:
    st.info("Sube un archivo PDF para empezar.")
