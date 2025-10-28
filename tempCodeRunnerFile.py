import streamlit as st
import numpy as np

# Page config
st.set_page_config(
    page_title="Matrix Wizard",
    page_icon="🔢",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        height: 50px;
        font-size: 16px;
        margin: 3px 0;
    }
    .matrix-display {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
        font-family: monospace;
    }
</style>
""", unsafe_allow_html=True)

st.title("🔢 MATRIX WIZARD BY EZZNASR")

# Initialize session state
if 'show_result' not in st.session_state:
    st.session_state.show_result = False
if 'result_text' not in st.session_state:
    st.session_state.result_text = []

# Helper function to parse matrix input
def parse_matrix_input(text, expected_rows, expected_cols):
    """Parse matrix from text input"""
    try:
        lines = [line.strip() for line in text.strip().split('\n') if line.strip()]
        if len(lines) != expected_rows:
            return None, f"Expected {expected_rows} rows, got {len(lines)}"
        
        matrix = []
        for i, line in enumerate(lines):
            values = line.split()
            if len(values) != expected_cols:
                return None, f"Row {i+1}: Expected {expected_cols} values, got {len(values)}"
            try:
                row = [float(x) for x in values]
                matrix.append(row)
            except ValueError:
                return None, f"Row {i+1}: Invalid number format"
        
        return matrix, None
    except Exception as e:
        return None, str(e)

def matrix_to_string(matrix):
    """Convert matrix to formatted string"""
    if not matrix:
        return ""
    result = ""
    for row in matrix:
        formatted = [f"{x:>8.3f}" if abs(x - round(x)) > 1e-10 else f"{int(round(x)):>8}" for x in row]
        result += "[ " + " ".join(formatted) + " ]\n"
    return result

# Matrix operations functions
def get_ref_with_steps(matrix):
    """REF with steps"""
    results = []
    if not matrix or not matrix[0]:
        results.append("Matrix is empty or invalid.")
        return results
    
    rows = len(matrix)
    cols = len(matrix[0])
    current_matrix = [row[:] for row in matrix]
    
    results.append("**Initial Matrix:**")
    results.append(f"``````")
    
    step_num = 1
    lead = 0
    for r in range(rows):
        if lead >= cols:
            break
        
        i = r
        while i < rows and abs(current_matrix[i][lead]) < 1e-10:
            i += 1
        
        if i == rows:
            lead += 1
            continue
        
        if i != r:
            current_matrix[i], current_matrix[r] = current_matrix[r], current_matrix[i]
            results.append(f"\n**[Step {step_num}]** Swap R{i+1} ↔ R{r+1}")
            results.append(f"``````")
            step_num += 1
        
        pivot_value = current_matrix[r][lead]
        if abs(pivot_value - 1) > 1e-10:
            current_matrix[r] = [val / pivot_value for val in current_matrix[r]]
            results.append(f"\n**[Step {step_num}]** R{r+1} = R{r+1} / {pivot_value:.3f}")
            results.append(f"``````")
            step_num += 1
        
        for j in range(r + 1, rows):
            factor = current_matrix[j][lead]
            if abs(factor) > 1e-10:
                current_matrix[j] = [current_matrix[j][k] - factor * current_matrix[r][k] for k in range(cols)]
                results.append(f"\n**[Step {step_num}]** R{j+1} = R{j+1} - ({factor:.3f}) × R{r+1}")
                results.append(f"``````")
                step_num += 1
        
        lead += 1
    
    results.append("\n**✅ Final REF:**")
    results.append(f"``````")
    return results

def get_rref_with_steps(matrix):
    """RREF with steps"""
    results = []
    if not matrix or not matrix[0]:
        results.append("Matrix is empty or invalid.")
        return results
    
    rows = len(matrix)
    cols = len(matrix[0])
    current_matrix = [row[:] for row in matrix]
    
    results.append("**Initial Matrix:**")
    results.append(f"``````")
    
    step_num = 1
    lead = 0
    for r in range(rows):
        if lead >= cols:
            break
        
        i = r
        while i < rows and abs(current_matrix[i][lead]) < 1e-10:
            i += 1
        
        if i == rows:
            lead += 1
            continue
        
        if i != r:
            current_matrix[i], current_matrix[r] = current_matrix[r], current_matrix[i]
            results.append(f"\n**[Step {step_num}]** Swap R{i+1} ↔ R{r+1}")
            results.append(f"``````")
            step_num += 1
        
        pivot_value = current_matrix[r][lead]
        if abs(pivot_value - 1) > 1e-10:
            current_matrix[r] = [val / pivot_value for val in current_matrix[r]]
            results.append(f"\n**[Step {step_num}]** R{r+1} = R{r+1} / {pivot_value:.3f}")
            results.append(f"``````")
            step_num += 1
        
        for j in range(rows):
            if j != r:
                factor = current_matrix[j][lead]
                if abs(factor) > 1e-10:
                    current_matrix[j] = [current_matrix[j][k] - factor * current_matrix[r][k] for k in range(cols)]
                    results.append(f"\n**[Step {step_num}]** R{j+1} = R{j+1} - ({factor:.3f}) × R{r+1}")
                    results.append(f"``````")
                    step_num += 1
        
        lead += 1
    
    results.append("\n**✅ Final RREF:**")
    results.append(f"``````")
    return results

def calculate_rank(matrix):
    """Calculate matrix rank"""
    if not matrix or not matrix[0]:
        return 0
    
    rows = len(matrix)
    cols = len(matrix[0])
    temp_matrix = [row[:] for row in matrix]
    
    lead = 0
    for r in range(rows):
        if lead >= cols:
            break
        
        i = r
        while i < rows and abs(temp_matrix[i][lead]) < 1e-10:
            i += 1
        
        if i == rows:
            lead += 1
            continue
        
        temp_matrix[i], temp_matrix[r] = temp_matrix[r], temp_matrix[i]
        
        pivot_value = temp_matrix[r][lead]
        temp_matrix[r] = [val / pivot_value for val in temp_matrix[r]]
        
        for j in range(r + 1, rows):
            factor = temp_matrix[j][lead]
            temp_matrix[j] = [temp_matrix[j][k] - factor * temp_matrix[r][k] for k in range(cols)]
        
        lead += 1
    
    rank = sum(1 for row in temp_matrix if any(abs(val) > 1e-10 for val in row))
    return rank

def add_matrices(matrix1, matrix2):
    """Add two matrices"""
    results = []
    if len(matrix1) != len(matrix2) or len(matrix1[0]) != len(matrix2[0]):
        results.append("❌ Error: Matrices must have same dimensions")
        return results
    
    results.append("**Matrix A:**")
    results.append(f"``````")
    results.append("**Matrix B:**")
    results.append(f"``````")
    
    result_matrix = []
    for i in range(len(matrix1)):
        row = [matrix1[i][j] + matrix2[i][j] for j in range(len(matrix1[0]))]
        result_matrix.append(row)
    
    results.append("\n**✅ Result (A + B):**")
    results.append(f"``````")
    return results

def multiply_matrices(matrix1, matrix2):
    """Multiply two matrices"""
    results = []
    if len(matrix1[0]) != len(matrix2):
        results.append(f"❌ Error: Cannot multiply. A has {len(matrix1[0])} columns, B has {len(matrix2)} rows")
        return results
    
    results.append("**Matrix A:**")
    results.append(f"``````")
    results.append("**Matrix B:**")
    results.append(f"``````")
    
    result_matrix = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix2[0])):
            val = sum(matrix1[i][k] * matrix2[k][j] for k in range(len(matrix2)))
            row.append(val)
        result_matrix.append(row)
    
    results.append(f"\n**✅ Result (A × B):** {len(result_matrix)}×{len(result_matrix[0])}")
    results.append(f"``````")
    return results

# Menu
menu = st.sidebar.selectbox(
    "📋 Choose Operation",
    ["🏠 Home", "📐 REF", "📊 RREF", "🔄 Inverse", "📏 Rank", 
     "➕ Add Matrices", "✖️ Multiply Matrices", "🧮 Solve (LU)"]
)

# HOME
if menu == "🏠 Home":
    st.write("### Welcome to Matrix Wizard!")
    st.info("📱 **iPhone Users:** Add this to your home screen!\n\nTap Share → Add to Home Screen")
    
    with st.expander("📖 How to enter matrices"):
        st.write("""
        **Enter each row on a new line, with values separated by spaces:**
        
        Example for a 3×3 matrix:
        ```
        1 2 3
        4 5 6
        7 8 9
        ```
        
        You can use decimals:
        ```
        1.5 2.3 3.7
        4.2 5.1 6.8
        ```
        """)

# REF
elif menu == "📐 REF":
    st.subheader("Row Echelon Form (REF)")
    
    cols = st.columns(2)
    with cols[0]:
        rows = st.number_input("Rows", 1, 10, 3, key="ref_rows")
    with cols[1]:
        cols_n = st.number_input("Columns", 1, 10, 3, key="ref_cols")
    
    st.write(f"Enter your {int(rows)}×{int(cols_n)} matrix:")
    matrix_input = st.text_area(
        "One row per line, space-separated values",
        height=150,
        placeholder="1 2 3\n4 5 6\n7 8 9",
        key="ref_input"
    )
    
    if st.button("Calculate REF", type="primary"):
        matrix, error = parse_matrix_input(matrix_input, int(rows), int(cols_n))
        if error:
            st.error(f"❌ {error}")
        else:
            results = get_ref_with_steps(matrix)
            for line in results:
                st.markdown(line)

# RREF
elif menu == "📊 RREF":
    st.subheader("Reduced Row Echelon Form (RREF)")
    
    cols = st.columns(2)
    with cols[0]:
        rows = st.number_input("Rows", 1, 10, 3, key="rref_rows")
    with cols[1]:
        cols_n = st.number_input("Columns", 1, 10, 3, key="rref_cols")
    
    st.write(f"Enter your {int(rows)}×{int(cols_n)} matrix:")
    matrix_input = st.text_area(
        "One row per line, space-separated values",
        height=150,
        placeholder="1 2 3\n4 5 6\n7 8 9",
        key="rref_input"
    )
    
    if st.button("Calculate RREF", type="primary"):
        matrix, error = parse_matrix_input(matrix_input, int(rows), int(cols_n))
        if error:
            st.error(f"❌ {error}")
        else:
            results = get_rref_with_steps(matrix)
            for line in results:
                st.markdown(line)

# RANK
elif menu == "📏 Rank":
    st.subheader("Calculate Matrix Rank")
    
    cols = st.columns(2)
    with cols[0]:
        rows = st.number_input("Rows", 1, 10, 3, key="rank_rows")
    with cols[1]:
        cols_n = st.number_input("Columns", 1, 10, 3, key="rank_cols")
    
    st.write(f"Enter your {int(rows)}×{int(cols_n)} matrix:")
    matrix_input = st.text_area(
        "One row per line, space-separated values",
        height=150,
        key="rank_input"
    )
    
    if st.button("Calculate Rank", type="primary"):
        matrix, error = parse_matrix_input(matrix_input, int(rows), int(cols_n))
        if error:
            st.error(f"❌ {error}")
        else:
            rank = calculate_rank(matrix)
            st.success(f"**Rank of matrix: {rank}**")
            st.markdown(f"``````")

# ADD MATRICES
elif menu == "➕ Add Matrices":
    st.subheader("Add Two Matrices (A + B)")
    
    cols = st.columns(2)
    with cols[0]:
        rows = st.number_input("Rows", 1, 10, 3, key="add_rows")
    with cols[1]:
        cols_n = st.number_input("Columns", 1, 10, 3, key="add_cols")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Matrix A:**")
        matrix1_input = st.text_area(
            "Matrix A",
            height=120,
            key="add_matrix1",
            label_visibility="collapsed"
        )
    
    with col2:
        st.write("**Matrix B:**")
        matrix2_input = st.text_area(
            "Matrix B",
            height=120,
            key="add_matrix2",
            label_visibility="collapsed"
        )
    
    if st.button("Add Matrices", type="primary"):
        matrix1, error1 = parse_matrix_input(matrix1_input, int(rows), int(cols_n))
        matrix2, error2 = parse_matrix_input(matrix2_input, int(rows), int(cols_n))
        
        if error1:
            st.error(f"❌ Matrix A: {error1}")
        elif error2:
            st.error(f"❌ Matrix B: {error2}")
        else:
            results = add_matrices(matrix1, matrix2)
            for line in results:
                st.markdown(line)

# MULTIPLY MATRICES
elif menu == "✖️ Multiply Matrices":
    st.subheader("Multiply Matrices (A × B)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Matrix A:**")
        a_rows = st.number_input("A Rows", 1, 10, 3, key="mult_a_rows")
        a_cols = st.number_input("A Columns", 1, 10, 3, key="mult_a_cols")
        matrix1_input = st.text_area(
            f"Enter {int(a_rows)}×{int(a_cols)} matrix",
            height=100,
            key="mult_matrix1"
        )
    
    with col2:
        st.write("**Matrix B:**")
        b_rows = st.number_input("B Rows", 1, 10, 3, key="mult_b_rows")
        b_cols = st.number_input("B Columns", 1, 10, 3, key="mult_b_cols")
        matrix2_input = st.text_area(
            f"Enter {int(b_rows)}×{int(b_cols)} matrix",
            height=100,
            key="mult_matrix2"
        )
    
    if st.button("Multiply Matrices", type="primary"):
        matrix1, error1 = parse_matrix_input(matrix1_input, int(a_rows), int(a_cols))
        matrix2, error2 = parse_matrix_input(matrix2_input, int(b_rows), int(b_cols))
        
        if error1:
            st.error(f"❌ Matrix A: {error1}")
        elif error2:
            st.error(f"❌ Matrix B: {error2}")
        else:
            results = multiply_matrices(matrix1, matrix2)
            for line in results:
                st.markdown(line)

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**Matrix Wizard** v1.0")
st.sidebar.markdown("By EZZNASR 🔢")
