import io
import contextlib
import traceback
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Python Practice", page_icon="🐍", layout="wide")

SCRIPTS_DIR = Path(__file__).parent / "scripts"

st.title("🐍 Python Practice")
st.caption("Your code lives in the GitHub `scripts/` folder. Pick a file to see its code and output.")

files = sorted(SCRIPTS_DIR.glob("*.py"))

if not files:
    st.warning("No scripts found. Add .py files to the `scripts/` folder in your GitHub repo.")
    st.stop()

choice = st.sidebar.radio(
    "Choose a script",
    files,
    format_func=lambda p: p.stem.replace("_", " "),
)

code = choice.read_text(encoding="utf-8")

st.subheader(f"📄 {choice.name}")
st.code(code, language="python", line_numbers=True)

if st.button("▶ Run", type="primary"):
    st.subheader("Output")
    buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
            exec(compile(code, choice.name, "exec"), {"__name__": "__main__"})
        output = buffer.getvalue()
        if output.strip():
            st.code(output, language="text")
        elif not plt.get_fignums():
            st.info("Code ran successfully, but nothing was printed.")
        # Show any matplotlib charts the script created
        for num in plt.get_fignums():
            st.pyplot(plt.figure(num))
        plt.close("all")
    except Exception:
        st.error("Error in your code:")
        st.code(buffer.getvalue() + traceback.format_exc(), language="text")
