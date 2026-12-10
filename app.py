import io
import contextlib
import traceback

import streamlit as st
from streamlit_ace import st_ace

st.set_page_config(page_title="Python Practice", page_icon="🐍", layout="wide")

st.title("🐍 Python Practice Editor")
st.caption("Write basic Python in the black editor, press Run, and see the output below.")

DEFAULT_CODE = '''# Write your Python code here
name = "World"
print("Hello,", name)

for i in range(1, 6):
    print(i, "x 2 =", i * 2)
'''

# Black code editor
code = st_ace(
    value=DEFAULT_CODE,
    language="python",
    theme="monokai",          # dark / black theme
    keybinding="vscode",
    font_size=16,
    tab_size=4,
    height=350,
    show_gutter=True,
    wrap=True,
    auto_update=False,        # code is sent when you press Ctrl+Enter / Apply
    key="editor",
)

run = st.button("▶ Run", type="primary")

st.subheader("Output")

if run:
    buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
            exec(code, {"__name__": "__main__"})
        output = buffer.getvalue()
        if output.strip():
            st.code(output, language="text")
        else:
            st.info("Code ran successfully, but nothing was printed.")
    except Exception:
        st.error("Error in your code:")
        st.code(traceback.format_exc(), language="text")
else:
    st.write("Press **Run** to see the output.")
