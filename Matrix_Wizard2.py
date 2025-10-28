import streamlit as st

st.set_page_config(page_title="Matrix Wizard", page_icon="🔢", layout="wide")

st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        height: 50px;
        font-size: 16px;
    }
</style>
""", unsafe_allow_html=True)

st.title("🔢 MATRIX WIZARD BY EZZNASR")

def print_matrix_to_string(matrix, separator_col=None):
    output = []
    for row in matrix:
        formatted_row = []
        for idx, x in enumerate(row):
            if isinstance(x, (int, float)):
                if abs(x - round(x)) < 1e-10:
                    formatted_row.append(f"{int(round(x)):>8}")
                else:
                    formatted_row.append(f"{x:>8.3f}")
            else:
                formatted_row.append(f"{x:>8}")
            if separator_col is not None and idx == separator_col - 1:
                formatted_row.append(" |")
        output.append("[ " + " ".join(formatted_row) + " ]")
    return "\n".join(output)

def parse_matrix(text, rows, cols):
    try:
        lines = [line.strip() for line in text.strip().split('\n') if line.strip()]
        if len(lines) != rows:
            return None, f"Need {rows} rows, got {len(lines)}"
        matrix = []
        for i, line in enumerate(lines):
            values = line.split()
            if len(values) != cols:
                return None, f"Row {i+1}: need {cols} values"
            row = [float(x) for x in values]
            matrix.append(row)
        return matrix, None
    except:
        return None, "Invalid format"

def parse_vector(text, size):
    try:
        values = text.strip().split()
        if len(values) != size:
            return None, f"Need {size} values"
        return [float(x) for x in values], None
    except:
        return None, "Invalid numbers"

def get_ref_with_steps(matrix):
    output = []
    rows = len(matrix)
    cols = len(matrix[0])
    M = [row[:] for row in matrix]
    
    output.append("**Initial Matrix:**\n```\n" + print_matrix_to_string(M) + "\n```\n")
    
    step_num = 1
    lead = 0
    for r in range(rows):
        if lead >= cols:
            break
        
        i = r
        while i < rows and abs(M[i][lead]) < 1e-10:
            i += 1
        
        if i == rows:
            lead += 1
            continue
        
        if i != r:
            M[i], M[r] = M[r], M[i]
            output.append(f"**[Step {step_num}]** Swap R{i+1} ↔ R{r+1}\n```\n" + print_matrix_to_string(M) + "\n```\n")
            step_num += 1
        
        pivot_value = M[r][lead]
        if abs(pivot_value - 1) > 1e-10:
            M[r] = [val / pivot_value for val in M[r]]
            output.append(f"**[Step {step_num}]** R{r+1} = R{r+1} / {pivot_value:.3f}\n```\n" + print_matrix_to_string(M) + "\n```\n")
            step_num += 1
        
        for j in range(r + 1, rows):
            factor = M[j][lead]
            if abs(factor) > 1e-10:
                M[j] = [M[j][k] - factor * M[r][k] for k in range(cols)]
                output.append(f"**[Step {step_num}]** R{j+1} = R{j+1} - ({factor:.3f}) × R{r+1}\n```\n" + print_matrix_to_string(M) + "\n```\n")
                step_num += 1
        
        lead += 1
    
    output.append("**✅ Final REF:**\n```\n" + print_matrix_to_string(M) + "\n```\n")
    return output

def get_rref_with_steps(matrix):
    output = []
    rows = len(matrix)
    cols = len(matrix[0])
    M = [row[:] for row in matrix]
    
    output.append("**Initial Matrix:**\n```\n" + print_matrix_to_string(M) + "\n```\n")
    
    step_num = 1
    lead = 0
    for r in range(rows):
        if lead >= cols:
            break
        
        i = r
        while i < rows and abs(M[i][lead]) < 1e-10:
            i += 1
        
        if i == rows:
            lead += 1
            continue
        
        if i != r:
            M[i], M[r] = M[r], M[i]
            output.append(f"**[Step {step_num}]** Swap R{i+1} ↔ R{r+1}\n```\n" + print_matrix_to_string(M) + "\n```\n")
            step_num += 1
        
        pivot_value = M[r][lead]
        if abs(pivot_value - 1) > 1e-10:
            M[r] = [val / pivot_value for val in M[r]]
            output.append(f"**[Step {step_num}]** R{r+1} = R{r+1} / {pivot_value:.3f}\n```\n" + print_matrix_to_string(M) + "\n```\n")
            step_num += 1
        
        for j in range(rows):
            if j != r:
                factor = M[j][lead]
                if abs(factor) > 1e-10:
                    M[j] = [M[j][k] - factor * M[r][k] for k in range(cols)]
                    output.append(f"**[Step {step_num}]** R{j+1} = R{j+1} - ({factor:.3f}) × R{r+1}\n```\n" + print_matrix_to_string(M) + "\n```\n")
                    step_num += 1
        
        lead += 1
    
    output.append("**✅ Final RREF:**\n```\n" + print_matrix_to_string(M) + "\n```\n")
    return output

def get_inverse_with_steps(matrix):
    output = []
    if len(matrix) != len(matrix[0]):
        output.append("❌ **Error:** Matrix must be square")
        return output
    
    n = len(matrix)
    augmented = [matrix[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    
    output.append("**Augmented [A | I]:**\n```\n" + print_matrix_to_string(augmented, separator_col=n) + "\n```\n")
    
    step_num = 1
    for i in range(n):
        max_row = i
        for k in range(i + 1, n):
            if abs(augmented[k][i]) > abs(augmented[max_row][i]):
                max_row = k
        
        if abs(augmented[max_row][i]) < 1e-10:
            output.append("❌ **Error:** Matrix is singular (not invertible)")
            return output
        
        if max_row != i:
            augmented[i], augmented[max_row] = augmented[max_row], augmented[i]
            output.append(f"**[Step {step_num}]** Swap R{i+1} ↔ R{max_row+1}\n```\n" + print_matrix_to_string(augmented, separator_col=n) + "\n```\n")
            step_num += 1
        
        pivot = augmented[i][i]
        if abs(pivot - 1) > 1e-10:
            augmented[i] = [val / pivot for val in augmented[i]]
            output.append(f"**[Step {step_num}]** R{i+1} = R{i+1} / {pivot:.3f}\n```\n" + print_matrix_to_string(augmented, separator_col=n) + "\n```\n")
            step_num += 1
        
        for j in range(n):
            if j != i:
                factor = augmented[j][i]
                if abs(factor) > 1e-10:
                    augmented[j] = [augmented[j][k] - factor * augmented[i][k] for k in range(2 * n)]
                    output.append(f"**[Step {step_num}]** R{j+1} = R{j+1} - ({factor:.3f}) × R{i+1}\n```\n" + print_matrix_to_string(augmented, separator_col=n) + "\n```\n")
                    step_num += 1
    
    output.append("**✅ Final [I | A⁻¹]:**\n```\n" + print_matrix_to_string(augmented, separator_col=n) + "\n```\n")
    
    inverse = [row[n:] for row in augmented]
    output.append("**Inverse A⁻¹:**\n```\n" + print_matrix_to_string(inverse) + "\n```\n")
    return output

def calculate_rank(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    M = [row[:] for row in matrix]
    lead = 0
    for r in range(rows):
        if lead >= cols:
            break
        i = r
        while i < rows and abs(M[i][lead]) < 1e-10:
            i += 1
        if i == rows:
            lead += 1
            continue
        M[i], M[r] = M[r], M[i]
        pivot = M[r][lead]
        M[r] = [val / pivot for val in M[r]]
        for j in range(r + 1, rows):
            factor = M[j][lead]
            M[j] = [M[j][k] - factor * M[r][k] for k in range(cols)]
        lead += 1
    return sum(1 for row in M if any(abs(val) > 1e-10 for val in row))

def solve_system_lu(A, b):
    output = []
    n = len(A)
    
    output.append("**Coefficient Matrix A:**\n```\n" + print_matrix_to_string(A) + "\n```\n")
    output.append(f"**Vector b:** [{', '.join(f'{v:.3f}' for v in b)}]\n")
    
    rank_A = calculate_rank(A)
    augmented = [A[i][:] + [b[i]] for i in range(n)]
    rank_Ab = calculate_rank(augmented)
    
    output.append(f"**Rank(A) = {rank_A}, Rank([A|b]) = {rank_Ab}**\n")
    
    if rank_A != rank_Ab:
        output.append("❌ **NO SOLUTION** (inconsistent)")
        return output
    elif rank_A == n:
        output.append("✅ **UNIQUE SOLUTION**\n")
    else:
        output.append(f"✅ **INFINITE SOLUTIONS** ({n - rank_A} free variables)\n")
    
    # LU Decomposition
    L = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    U = [row[:] for row in A]
    
    output.append("=" * 60)
    output.append("\n**LU DECOMPOSITION:**\n")
    output.append("=" * 60 + "\n")
    output.append("**Initial Matrix A (becomes U):**\n```\n" + print_matrix_to_string(U) + "\n```\n")
    
    step_num = 1
    for col in range(n - 1):
        pivot = U[col][col]
        
        output.append(f"**Eliminating Column {col+1}** (Pivot = U[{col+1}][{col+1}] = {pivot:.6f})\n")
        
        if abs(pivot) < 1e-10:
            output.append(f"⚠️ Warning: Pivot is too small, skipping\n")
            continue
        
        for row in range(col + 1, n):
            if abs(U[row][col]) < 1e-10:
                continue
            
            multiplier = U[row][col] / pivot
            L[row][col] = multiplier
            
            output.append(f"**[Step {step_num}]** Eliminate U[{row+1}][{col+1}]")
            output.append(f"  - Multiplier: L[{row+1}][{col+1}] = U[{row+1}][{col+1}] / U[{col+1}][{col+1}] = {U[row][col]:.6f} / {pivot:.6f} = {multiplier:.6f}")
            output.append(f"  - Operation: R{row+1} = R{row+1} - ({multiplier:.6f}) × R{col+1}\n")
            
            for j in range(n):
                U[row][j] = U[row][j] - multiplier * U[col][j]
            
            output.append("**U after this step:**\n```\n" + print_matrix_to_string(U) + "\n```\n")
            step_num += 1
    
    output.append("=" * 60)
    output.append("\n**FINAL L and U Matrices:**\n")
    output.append("=" * 60 + "\n")
    output.append("**L Matrix (Lower Triangular with 1s on diagonal):**\n```\n" + print_matrix_to_string(L) + "\n```\n")
    output.append("**U Matrix (Upper Triangular):**\n```\n" + print_matrix_to_string(U) + "\n```\n")
    
    # Forward substitution: Lz = b
    output.append("=" * 60)
    output.append("\n**STEP 1: FORWARD SUBSTITUTION**")
    output.append("\n**Solving: Lz = b**\n")
    output.append("=" * 60 + "\n")
    
    z = [0.0] * n
    for i in range(n):
        sum_val = sum(L[i][j] * z[j] for j in range(i))
        z[i] = (b[i] - sum_val) / L[i][i]
        output.append(f"z[{i+1}] = (b[{i+1}] - sum) / L[{i+1}][{i+1}] = ({b[i]:.6f} - {sum_val:.6f}) / {L[i][i]:.3f} = **{z[i]:.6f}**")
    
    output.append(f"\n**Vector z:** [{', '.join(f'{v:.6f}' for v in z)}]\n")
    
    # Backward substitution: Ux = z
    output.append("=" * 60)
    output.append("\n**STEP 2: BACKWARD SUBSTITUTION**")
    output.append("\n**Solving: Ux = z**\n")
    output.append("=" * 60 + "\n")
    
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        if abs(U[i][i]) < 1e-10:
            x[i] = 0.0
            output.append(f"x[{i+1}] = 0 (free variable, U[{i+1}][{i+1}] ≈ 0)")
        else:
            sum_val = sum(U[i][j] * x[j] for j in range(i + 1, n))
            x[i] = (z[i] - sum_val) / U[i][i]
            output.append(f"x[{i+1}] = (z[{i+1}] - sum) / U[{i+1}][{i+1}] = ({z[i]:.6f} - {sum_val:.6f}) / {U[i][i]:.3f} = **{x[i]:.6f}**")
    
    output.append("\n" + "=" * 60)
    output.append("\n**✅ FINAL SOLUTION:**\n")
    output.append("=" * 60 + "\n")
    
    for i, val in enumerate(x):
        output.append(f"## **x{i+1} = {val:.6f}**")
    
    # Verification
    output.append("\n" + "=" * 60)
    output.append("\n**VERIFICATION: Computing Ax**\n")
    output.append("=" * 60 + "\n")
    
    result = [sum(A[i][j] * x[j] for j in range(n)) for i in range(n)]
    all_correct = True
    for i in range(n):
        error = abs(result[i] - b[i])
        status = "✓" if error < 1e-6 else "✗"
        output.append(f"(Ax)[{i+1}] = {result[i]:.6f}  |  b[{i+1}] = {b[i]:.6f}  {status}")
        if error >= 1e-6:
            all_correct = False
    
    total_error = sum((result[i] - b[i])**2 for i in range(n))**0.5
    output.append(f"\n**Total Error ||Ax - b||₂ = {total_error:.10f}**")
    
    if all_correct:
        output.append("\n✅ **Verification successful! Solution is correct.**")
    else:
        output.append("\n⚠️ **Warning: Solution has significant error.**")
    
    return output

# Sidebar
st.sidebar.title("📋 Menu")
menu = st.sidebar.radio("", ["🏠 Home", "📐 REF", "📊 RREF", "🔄 Inverse", "📏 Rank", "📊 Rank+Aug", "➕ Add", "✖️ Multiply", "🧮 LU Solve"])
st.sidebar.info("💡 Add to iPhone home screen!")

# HOME
if menu == "🏠 Home":
    st.write("## Welcome to Matrix Wizard!")
    st.write("Select operation from sidebar menu")
    st.write("### How to enter a matrix:")
    st.code("1 2 3\n4 5 6\n7 8 9")

# REF
elif menu == "📐 REF":
    st.write("## Row Echelon Form")
    c1, c2 = st.columns(2)
    rows = c1.number_input("Rows:", 1, 10, 3, key="r1")
    cols = c2.number_input("Cols:", 1, 10, 3, key="c1")
    text = st.text_area("Enter matrix:", height=120, placeholder="1 2 3\n4 5 6\n7 8 9")
    if st.button("🚀 Calculate REF", type="primary"):
        matrix, error = parse_matrix(text, rows, cols)
        if error:
            st.error(error)
        else:
            for line in get_ref_with_steps(matrix):
                st.markdown(line)

# RREF
elif menu == "📊 RREF":
    st.write("## Reduced Row Echelon Form")
    c1, c2 = st.columns(2)
    rows = c1.number_input("Rows:", 1, 10, 3, key="r2")
    cols = c2.number_input("Cols:", 1, 10, 3, key="c2")
    text = st.text_area("Enter matrix:", height=120, placeholder="1 2 3\n4 5 6\n7 8 9")
    if st.button("🚀 Calculate RREF", type="primary"):
        matrix, error = parse_matrix(text, rows, cols)
        if error:
            st.error(error)
        else:
            for line in get_rref_with_steps(matrix):
                st.markdown(line)

# INVERSE
elif menu == "🔄 Inverse":
    st.write("## Matrix Inverse")
    n = st.number_input("Size (n×n):", 2, 10, 3)
    text = st.text_area("Enter square matrix:", height=120)
    if st.button("🚀 Calculate Inverse", type="primary"):
        matrix, error = parse_matrix(text, n, n)
        if error:
            st.error(error)
        else:
            for line in get_inverse_with_steps(matrix):
                st.markdown(line)

# RANK
elif menu == "📏 Rank":
    st.write("## Calculate Rank")
    c1, c2 = st.columns(2)
    rows = c1.number_input("Rows:", 1, 10, 3, key="r3")
    cols = c2.number_input("Cols:", 1, 10, 3, key="c3")
    text = st.text_area("Enter matrix:", height=120)
    if st.button("🚀 Calculate Rank", type="primary"):
        matrix, error = parse_matrix(text, rows, cols)
        if error:
            st.error(error)
        else:
            rank = calculate_rank(matrix)
            st.markdown(f"**Matrix:**\n```\n" + print_matrix_to_string(matrix) + "\n```")
            st.success(f"**✅ Rank = {rank}**")

# RANK + AUGMENTED
elif menu == "📊 Rank+Aug":
    st.write("## Rank + Augmented")
    c1, c2 = st.columns(2)
    rows = c1.number_input("Rows:", 1, 10, 3, key="r4")
    cols = c2.number_input("Cols:", 1, 10, 3, key="c4")
    text = st.text_area("Matrix A:", height=100)
    aug_text = st.text_area("Augmentation (one column):", height=60, placeholder="1\n2\n3")
    if st.button("🚀 Calculate", type="primary"):
        matrix, e1 = parse_matrix(text, rows, cols)
        aug, e2 = parse_matrix(aug_text, rows, 1)
        if e1:
            st.error(f"Matrix A: {e1}")
        elif e2:
            st.error(f"Augmentation: {e2}")
        else:
            augmented = [matrix[i] + aug[i] for i in range(rows)]
            rA = calculate_rank(matrix)
            rAb = calculate_rank(augmented)
            st.markdown("**Matrix A:**\n```\n" + print_matrix_to_string(matrix) + "\n```")
            st.markdown("**Augmented [A|b]:**\n```\n" + print_matrix_to_string(augmented) + "\n```")
            st.markdown(f"**Rank(A) = {rA}**")
            st.markdown(f"**Rank([A|b]) = {rAb}**")
            if rA == rAb:
                if rA == cols:
                    st.success("✅ **UNIQUE SOLUTION**")
                else:
                    st.info(f"✅ **INFINITE SOLUTIONS** ({cols - rA} free variable(s))")
            else:
                st.error("❌ **NO SOLUTION** (inconsistent)")

# ADD
elif menu == "➕ Add":
    st.write("## Add Two Matrices")
    c1, c2 = st.columns(2)
    rows = c1.number_input("Rows:", 1, 10, 3, key="r5")
    cols = c2.number_input("Cols:", 1, 10, 3, key="c5")
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Matrix A:**")
        textA = st.text_area("", height=100, key="a1", label_visibility="collapsed")
    with col2:
        st.write("**Matrix B:**")
        textB = st.text_area("", height=100, key="b1", label_visibility="collapsed")
    if st.button("🚀 Add Matrices", type="primary"):
        A, e1 = parse_matrix(textA, rows, cols)
        B, e2 = parse_matrix(textB, rows, cols)
        if e1:
            st.error(f"Matrix A: {e1}")
        elif e2:
            st.error(f"Matrix B: {e2}")
        else:
            C = [[A[i][j] + B[i][j] for j in range(cols)] for i in range(rows)]
            st.markdown("**Matrix A:**\n```\n" + print_matrix_to_string(A) + "\n```")
            st.markdown("**Matrix B:**\n```\n" + print_matrix_to_string(B) + "\n```")
            st.success("**✅ Result (A + B):**")
            st.markdown(f"```\n" + print_matrix_to_string(C) + "\n```")

# MULTIPLY
elif menu == "✖️ Multiply":
    st.write("## Multiply Matrices")
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Matrix A:**")
        ar = st.number_input("Rows:", 1, 10, 3, key="ar")
        ac = st.number_input("Cols:", 1, 10, 3, key="ac")
        textA = st.text_area("", height=100, key="a2", label_visibility="collapsed")
    with col2:
        st.write("**Matrix B:**")
        br = st.number_input("Rows:", 1, 10, 3, key="br")
        bc = st.number_input("Cols:", 1, 10, 3, key="bc")
        textB = st.text_area("", height=100, key="b2", label_visibility="collapsed")
    if st.button("🚀 Multiply", type="primary"):
        A, e1 = parse_matrix(textA, ar, ac)
        B, e2 = parse_matrix(textB, br, bc)
        if e1:
            st.error(f"Matrix A: {e1}")
        elif e2:
            st.error(f"Matrix B: {e2}")
        elif ac != br:
            st.error(f"❌ Cannot multiply! A has {ac} cols but B has {br} rows")
        else:
            C = [[sum(A[i][k] * B[k][j] for k in range(br)) for j in range(bc)] for i in range(ar)]
            st.markdown("**Matrix A:**\n```\n" + print_matrix_to_string(A) + "\n```")
            st.markdown("**Matrix B:**\n```\n" + print_matrix_to_string(B) + "\n```")
            st.success(f"**✅ Result ({ar}×{bc}):**")
            st.markdown(f"```\n" + print_matrix_to_string(C) + "\n```")

# LU SOLVE
elif menu == "🧮 LU Solve":
    st.write("## Solve System (LU Decomposition)")
    n = st.number_input("Size (n×n):", 2, 10, 3)
    text = st.text_area("Matrix A:", height=120)
    vec = st.text_input("Vector b (space-separated):", placeholder="1 2 3")
    if st.button("🚀 Solve System", type="primary"):
        matrix, e1 = parse_matrix(text, n, n)
        vector, e2 = parse_vector(vec, n)
        if e1:
            st.error(f"Matrix A: {e1}")
        elif e2:
            st.error(f"Vector b: {e2}")
        else:
            for line in solve_system_lu(matrix, vector):
                st.markdown(line)
