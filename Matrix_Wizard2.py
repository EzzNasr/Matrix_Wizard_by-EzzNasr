def get_ref_with_steps(matrix):
    """
    Converts a matrix to Row Echelon Form (REF) with steps.
    """
    if not matrix or not matrix[0]:
        print("Matrix is empty or invalid.")
        return []

    rows = len(matrix)
    cols = len(matrix[0])
    current_matrix = [row[:] for row in matrix]

    print("Initial Matrix:")
    print_matrix(current_matrix)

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
            print(f"\n[Step {step_num}] Swap R{i+1} ↔ R{r+1}")
            print_matrix(current_matrix)
            step_num += 1

        pivot_value = current_matrix[r][lead]
        if abs(pivot_value - 1) > 1e-10:
            current_matrix[r] = [val / pivot_value for val in current_matrix[r]]
            print(f"\n[Step {step_num}] R{r+1} = R{r+1} / {pivot_value:.3f}")
            print_matrix(current_matrix)
            step_num += 1

        for j in range(r + 1, rows):
            factor = current_matrix[j][lead]
            if abs(factor) > 1e-10:
                current_matrix[j] = [current_matrix[j][k] - factor * current_matrix[r][k] for k in range(cols)]
                print(f"\n[Step {step_num}] R{j+1} = R{j+1} - ({factor:.3f}) × R{r+1}")
                print_matrix(current_matrix)
                step_num += 1

        lead += 1

    print("\nFinal REF:")
    print_matrix(current_matrix)
    return current_matrix


def get_rref_with_steps(matrix):
    """
    Converts a matrix to Reduced Row Echelon Form (RREF) with steps.
    """
    if not matrix or not matrix[0]:
        print("Matrix is empty or invalid.")
        return []

    rows = len(matrix)
    cols = len(matrix[0])
    current_matrix = [row[:] for row in matrix]

    print("Initial Matrix:")
    print_matrix(current_matrix)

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
            print(f"\n[Step {step_num}] Swap R{i+1} ↔ R{r+1}")
            print_matrix(current_matrix)
            step_num += 1

        pivot_value = current_matrix[r][lead]
        if abs(pivot_value - 1) > 1e-10:
            current_matrix[r] = [val / pivot_value for val in current_matrix[r]]
            print(f"\n[Step {step_num}] R{r+1} = R{r+1} / {pivot_value:.3f}")
            print_matrix(current_matrix)
            step_num += 1

        for j in range(rows):
            if j != r:
                factor = current_matrix[j][lead]
                if abs(factor) > 1e-10:
                    current_matrix[j] = [current_matrix[j][k] - factor * current_matrix[r][k] for k in range(cols)]
                    print(f"\n[Step {step_num}] R{j+1} = R{j+1} - ({factor:.3f}) × R{r+1}")
                    print_matrix(current_matrix)
                    step_num += 1

        lead += 1

    print("\nFinal RREF:")
    print_matrix(current_matrix)
    return current_matrix


def get_inverse_with_steps(matrix):
    """
    Finds the inverse of a matrix using Gauss-Jordan elimination.
    """
    if not matrix or not matrix[0]:
        print("Matrix is empty or invalid.")
        return None

    rows = len(matrix)
    cols = len(matrix[0])

    if rows != cols:
        print("Error: Matrix must be square to have an inverse.")
        return None

    n = rows
    augmented = [matrix[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]

    print("Augmented Matrix [A | I]:")
    print_matrix(augmented, separator_col=n)

    step_num = 1
    for i in range(n):
        max_row = i
        for k in range(i + 1, n):
            if abs(augmented[k][i]) > abs(augmented[max_row][i]):
                max_row = k

        if abs(augmented[max_row][i]) < 1e-10:
            print("\nError: Matrix is singular (not invertible).")
            return None

        if max_row != i:
            augmented[i], augmented[max_row] = augmented[max_row], augmented[i]
            print(f"\n[Step {step_num}] Swap R{i+1} ↔ R{max_row+1}")
            print_matrix(augmented, separator_col=n)
            step_num += 1

        pivot = augmented[i][i]
        if abs(pivot - 1) > 1e-10:
            augmented[i] = [val / pivot for val in augmented[i]]
            print(f"\n[Step {step_num}] R{i+1} = R{i+1} / {pivot:.3f}")
            print_matrix(augmented, separator_col=n)
            step_num += 1

        for j in range(n):
            if j != i:
                factor = augmented[j][i]
                if abs(factor) > 1e-10:
                    augmented[j] = [augmented[j][k] - factor * augmented[i][k] for k in range(2 * n)]
                    print(f"\n[Step {step_num}] R{j+1} = R{j+1} - ({factor:.3f}) × R{i+1}")
                    print_matrix(augmented, separator_col=n)
                    step_num += 1

    print("\nFinal Form [I | A^-1]:")
    print_matrix(augmented, separator_col=n)

    inverse = [row[n:] for row in augmented]
    print("\nInverse Matrix A^-1:")
    print_matrix(inverse)

    return inverse


def lu_decomposition_with_steps(matrix):
    """
    Performs LU decomposition using Gaussian elimination (multiplier method)
    A = LU where:
    - U is obtained by row operations (no row swapping or pivot scaling)
    - L contains the multipliers used in elimination (with 1s on diagonal)
    """
    n = len(matrix)
    A = [row[:] for row in matrix]
    L = [[0.0 if i != j else 1.0 for j in range(n)] for i in range(n)]  # Identity matrix
    U = [row[:] for row in matrix]  # Copy of A
    
    print("="*60)
    print("LU DECOMPOSITION USING GAUSSIAN ELIMINATION")
    print("="*60)
    print("\nInitial Matrix A:")
    print_matrix(A)
    print("\nMethod: Use row operations to reduce A to U")
    print("        Track multipliers to build L")
    print("="*60)
    
    step_num = 1
    
    # Gaussian elimination without row swapping or pivot scaling
    for col in range(n - 1):  # For each column except the last
        pivot = U[col][col]
        
        print(f"\n{'='*60}")
        print(f"ELIMINATING COLUMN {col + 1}")
        print(f"{'='*60}")
        print(f"Pivot element: U[{col+1}][{col+1}] = {pivot:.6f}")
        
        if abs(pivot) < 1e-10:
            print(f"\n[Step {step_num}] Warning: Pivot is zero or very small!")
            print("LU decomposition cannot proceed without row swapping.")
            step_num += 1
            continue
        
        # Eliminate all elements below the pivot
        for row in range(col + 1, n):
            if abs(U[row][col]) < 1e-10:
                print(f"\n[Step {step_num}] U[{row+1}][{col+1}] is already 0, skip")
                step_num += 1
                continue
                
            # Calculate multiplier: how much of row 'col' to subtract from row 'row'
            multiplier = U[row][col] / pivot
            L[row][col] = multiplier  # Store multiplier in L
            
            print(f"\n[Step {step_num}] Eliminate U[{row+1}][{col+1}]")
            print(f"         Multiplier = U[{row+1}][{col+1}] / U[{col+1}][{col+1}]")
            print(f"                    = {U[row][col]:.6f} / {pivot:.6f}")
            print(f"                    = {multiplier:.6f}")
            print(f"         Operation: R{row+1} = R{row+1} - ({multiplier:.6f}) × R{col+1}")
            
            # Perform row operation: row = row - multiplier * pivot_row
            for j in range(n):
                U[row][j] = U[row][j] - multiplier * U[col][j]
            
            print(f"         L[{row+1}][{col+1}] = {multiplier:.6f}")
            step_num += 1
            
            print("\nU matrix after this operation:")
            print_matrix(U)
    
    print("\n" + "="*60)
    print("FINAL DECOMPOSITION: A = LU")
    print("="*60)
    
    print("\nLower Triangular Matrix L:")
    print("(Diagonal = 1, below diagonal = multipliers)")
    print_matrix(L)
    
    print("\nUpper Triangular Matrix U:")
    print("(Result of Gaussian elimination)")
    print_matrix(U)
    
    # Verify A = LU
    print("\n" + "="*60)
    print("VERIFICATION: Computing L × U")
    print("="*60)
    verification = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            for k in range(n):
                verification[i][j] += L[i][k] * U[k][j]
    
    print("\nL × U =")
    print_matrix(verification)
    print("\nOriginal A =")
    print_matrix(matrix)
    
    # Check if they match
    max_error = 0
    for i in range(n):
        for j in range(n):
            error = abs(verification[i][j] - matrix[i][j])
            if error > max_error:
                max_error = error
    
    print(f"\nMaximum error: {max_error:.10f}")
    if max_error < 1e-6:
        print("✓ Verification successful! A = LU")
    else:
        print("⚠ Warning: Verification shows discrepancy")
    
    return L, U


def forward_substitution_lz_b(L, b):
    """
    Solves Lz = b for z using forward substitution
    """
    n = len(L)
    z = [0.0] * n
    
    print("\n" + "="*60)
    print("STEP 1: FORWARD SUBSTITUTION")
    print("Solving: Lz = b")
    print("="*60)
    
    print("\nL matrix:")
    print_matrix(L)
    print("\nb vector:")
    for i, val in enumerate(b):
        print(f"  b[{i+1}] = {val:.6f}")
    
    print("\n" + "-"*60)
    print("Working from top to bottom:")
    print("-"*60)
    
    step_num = 1
    for i in range(n):
        sum_val = 0.0
        terms = []
        
        # Sum L[i][j] * z[j] for j < i
        for j in range(i):
            sum_val += L[i][j] * z[j]
            if abs(L[i][j]) > 1e-10:
                terms.append(f"{L[i][j]:.3f}×{z[j]:.6f}")
        
        # Solve for z[i]: L[i][i] * z[i] = b[i] - sum
        if abs(L[i][i]) < 1e-10:
            print(f"\n[Step {step_num}] Error: L[{i+1}][{i+1}] = 0")
            z[i] = 0.0
        else:
            z[i] = (b[i] - sum_val) / L[i][i]
        
        if terms:
            print(f"\n[Step {step_num}] From row {i+1}: {L[i][i]:.3f}×z[{i+1}] + {' + '.join(terms)} = {b[i]:.6f}")
            print(f"         z[{i+1}] = ({b[i]:.6f} - ({sum_val:.6f})) / {L[i][i]:.3f}")
        else:
            print(f"\n[Step {step_num}] From row {i+1}: {L[i][i]:.3f}×z[{i+1}] = {b[i]:.6f}")
            print(f"         z[{i+1}] = {b[i]:.6f} / {L[i][i]:.3f}")
        print(f"         z[{i+1}] = {z[i]:.6f}")
        step_num += 1
    
    print("\n" + "-"*60)
    print("Solution vector z:")
    for i, val in enumerate(z):
        print(f"  z[{i+1}] = {val:.6f}")
    print("-"*60)
    
    return z


def backward_substitution_ux_z(U, z):
    """
    Solves Ux = z for x using backward substitution
    """
    n = len(U)
    x = [0.0] * n
    
    print("\n" + "="*60)
    print("STEP 2: BACKWARD SUBSTITUTION")
    print("Solving: Ux = z")
    print("="*60)
    
    print("\nU matrix:")
    print_matrix(U)
    print("\nz vector:")
    for i, val in enumerate(z):
        print(f"  z[{i+1}] = {val:.6f}")
    
    print("\n" + "-"*60)
    print("Working from bottom to top:")
    print("-"*60)
    
    step_num = 1
    for i in range(n - 1, -1, -1):
        sum_val = 0.0
        terms = []
        
        # Sum U[i][j] * x[j] for j > i
        for j in range(i + 1, n):
            sum_val += U[i][j] * x[j]
            if abs(U[i][j]) > 1e-10:
                terms.append(f"{U[i][j]:.3f}×{x[j]:.6f}")
        
        # Check for zero diagonal
        if abs(U[i][i]) < 1e-10:
            print(f"\n[Step {step_num}] U[{i+1}][{i+1}] ≈ 0 → Free variable x[{i+1}]")
            print(f"         Setting x[{i+1}] = 0 (particular solution)")
            x[i] = 0.0
            step_num += 1
            continue
        
        # Solve for x[i]: U[i][i] * x[i] = z[i] - sum
        x[i] = (z[i] - sum_val) / U[i][i]
        
        if terms:
            print(f"\n[Step {step_num}] From row {i+1}: {U[i][i]:.3f}×x[{i+1}] + {' + '.join(terms)} = {z[i]:.6f}")
            print(f"         x[{i+1}] = ({z[i]:.6f} - ({sum_val:.6f})) / {U[i][i]:.3f}")
        else:
            print(f"\n[Step {step_num}] From row {i+1}: {U[i][i]:.3f}×x[{i+1}] = {z[i]:.6f}")
            print(f"         x[{i+1}] = {z[i]:.6f} / {U[i][i]:.3f}")
        print(f"         x[{i+1}] = {x[i]:.6f}")
        step_num += 1
    
    print("\n" + "-"*60)
    print("Solution vector x:")
    for i, val in enumerate(x):
        print(f"  x[{i+1}] = {val:.6f}")
    print("-"*60)
    
    return x


def solve_system_lu(A, b):
    """
    Solves the system Ax = b using LU decomposition
    Method: A = LU, then Ax = b becomes LUx = b
    Let Ux = z, then:
      Step 1: Solve Lz = b for z (forward substitution)
      Step 2: Solve Ux = z for x (backward substitution)
    """
    print("\n" + "="*60)
    print("SOLVING LINEAR SYSTEM: Ax = b")
    print("USING LU DECOMPOSITION METHOD")
    print("="*60)
    
    n = len(A)
    
    print("\nCoefficient Matrix A:")
    print_matrix(A)
    print("\nConstant Vector b:")
    for i, val in enumerate(b):
        print(f"  b[{i+1}] = {val:.6f}")
    
    # Check if matrix is square
    if len(A) != len(A[0]):
        print("\nError: Coefficient matrix must be square for LU decomposition.")
        return None
    
    # Calculate ranks to determine solution type
    rank_A = calculate_rank(A)
    augmented = [A[i][:] + [b[i]] for i in range(n)]
    rank_Ab = calculate_rank(augmented)
    
    print(f"\nRank of A: {rank_A}")
    print(f"Rank of [A|b]: {rank_Ab}")
    print(f"Number of variables: {n}")
    
    # Determine solution type
    print("\n" + "="*60)
    print("SOLUTION TYPE ANALYSIS")
    print("="*60)
    if rank_A != rank_Ab:
        print("\n❌ RESULT: NO SOLUTION (Inconsistent system)")
        print("   Reason: rank(A) ≠ rank([A|b])")
        print("   The system is inconsistent.")
        return None
    elif rank_A == n:
        print("\n✓ RESULT: UNIQUE SOLUTION")
        print("  Reason: rank(A) = rank([A|b]) = n")
        print("  The system has exactly one solution.")
    else:
        print("\n✓ RESULT: INFINITE SOLUTIONS")
        print(f"  Reason: rank(A) = rank([A|b]) = {rank_A} < n = {n}")
        print(f"  The system has infinitely many solutions.")
        print(f"  Number of free variables: {n - rank_A}")
        print("  (Showing particular solution with free variables = 0)")
    
    # Perform LU decomposition
    print("\n" + "="*60)
    print("METHOD:")
    print("  If A = LU, then Ax = b becomes LUx = b")
    print("  Let Ux = z")
    print("  Then: Lz = b  (solve for z)")
    print("        Ux = z  (solve for x)")
    print("="*60)
    
    L, U = lu_decomposition_with_steps(A)
    
    # Step 1: Forward substitution Lz = b
    z = forward_substitution_lz_b(L, b)
    
    # Step 2: Backward substitution Ux = z
    x = backward_substitution_ux_z(U, z)
    
    # Final solution
    print("\n" + "="*60)
    print("FINAL SOLUTION")
    print("="*60)
    
    if rank_A < n:
        print("\n(Particular solution with free variables set to 0)")
    
    for i, val in enumerate(x):
        print(f"  x{i+1} = {val:.6f}")
    
    if rank_A < n:
        print(f"\n📝 Note: General solution has {n - rank_A} free parameter(s).")
        print("   x = x_particular + t₁·v₁ + t₂·v₂ + ...")
        print("   where t₁, t₂, ... are arbitrary constants.")
    
    # Verification
    print("\n" + "="*60)
    print("VERIFICATION: Computing Ax")
    print("="*60)
    result = [0.0] * n
    for i in range(n):
        for j in range(n):
            result[i] += A[i][j] * x[j]
    
    print("\nAx computed:")
    for i, val in enumerate(result):
        error_i = abs(result[i] - b[i])
        status = "✓" if error_i < 1e-6 else "✗"
        print(f"  (Ax)[{i+1}] = {val:>10.6f}  |  b[{i+1}] = {b[i]:>10.6f}  {status}")
    
    error = sum((result[i] - b[i])**2 for i in range(n))**0.5
    print(f"\nTotal Error ||Ax - b||₂ = {error:.10f}")
    
    if error < 1e-6:
        print("✓ Verification successful!")
    else:
        print("⚠ Warning: Large error detected.")
    
    return x


def add_matrices_with_steps(matrix1, matrix2):
    """
    Adds two matrices element-wise with steps.
    """
    if not matrix1 or not matrix2 or not matrix1[0] or not matrix2[0]:
        print("Error: One or both matrices are empty.")
        return None

    rows1, cols1 = len(matrix1), len(matrix1[0])
    rows2, cols2 = len(matrix2), len(matrix2[0])

    if rows1 != rows2 or cols1 != cols2:
        print(f"Error: Matrices must have same dimensions for addition.")
        print(f"Matrix 1: {rows1}×{cols1}, Matrix 2: {rows2}×{cols2}")
        return None

    print("Matrix A:")
    print_matrix(matrix1)
    print("\nMatrix B:")
    print_matrix(matrix2)
    print("\n" + "="*50)
    print("Computing A + B:")
    print("="*50)

    step_num = 1
    result = []
    for i in range(rows1):
        row = []
        for j in range(cols1):
            value = matrix1[i][j] + matrix2[i][j]
            row.append(value)
            print(f"[Step {step_num}] C[{i+1}][{j+1}] = {matrix1[i][j]:.3f} + {matrix2[i][j]:.3f} = {value:.3f}")
            step_num += 1
        result.append(row)

    print("\nResult Matrix C = A + B:")
    print_matrix(result)
    return result


def multiply_matrices_with_steps(matrix1, matrix2):
    """
    Multiplies two matrices with detailed steps.
    """
    if not matrix1 or not matrix2 or not matrix1[0] or not matrix2[0]:
        print("Error: One or both matrices are empty.")
        return None

    rows1, cols1 = len(matrix1), len(matrix1[0])
    rows2, cols2 = len(matrix2), len(matrix2[0])

    if cols1 != rows2:
        print(f"Error: Cannot multiply matrices.")
        print(f"Matrix 1 columns ({cols1}) must equal Matrix 2 rows ({rows2})")
        return None

    print("Matrix A:")
    print_matrix(matrix1)
    print("\nMatrix B:")
    print_matrix(matrix2)
    print(f"\nResultant matrix will be {rows1}×{cols2}")
    print("\n" + "="*50)
    print("Computing A × B:")
    print("="*50)

    step_num = 1
    result = []
    for i in range(rows1):
        row = []
        for j in range(cols2):
            sum_val = 0
            terms = []
            for k in range(cols1):
                product = matrix1[i][k] * matrix2[k][j]
                sum_val += product
                terms.append(f"({matrix1[i][k]:.3f}×{matrix2[k][j]:.3f})")
            
            print(f"\n[Step {step_num}] C[{i+1}][{j+1}] = {' + '.join(terms)}")
            print(f"                = {sum_val:.6f}")
            row.append(sum_val)
            step_num += 1
        result.append(row)

    print("\nResult Matrix C = A × B:")
    print_matrix(result)
    return result


def calculate_rank(matrix):
    """
    Calculates the rank of a matrix by converting to REF and counting non-zero rows.
    """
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


def get_ranks(matrix, augmented_matrix=None):
    """
    Calculates rank of matrix and augmented matrix (if provided).
    """
    rank_A = calculate_rank(matrix)
    print(f"\nRank of Matrix A: {rank_A}")

    if augmented_matrix:
        rank_Ab = calculate_rank(augmented_matrix)
        print(f"Rank of Augmented Matrix [A|b]: {rank_Ab}")

        print("\nInterpretation:")
        n = len(matrix[0])
        if rank_A == rank_Ab:
            if rank_A == n:
                print("System has a UNIQUE solution (consistent)")
            else:
                print(f"System has INFINITELY MANY solutions (consistent, {n - rank_A} free variable(s))")
        else:
            print("System is INCONSISTENT (no solution)")

        return rank_A, rank_Ab

    return rank_A


def print_matrix(matrix, separator_col=None):
    """
    Helper function to print a matrix neatly.
    """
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
        
        print("[" + " ".join(formatted_row) + " ]")


def input_matrix(prompt="Enter matrix"):
    """Helper function to input a matrix"""
    print(f"\n--- {prompt} ---")
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))

    print(f"\nEnter matrix elements row by row (space-separated):")
    matrix = []
    for i in range(rows):
        while True:
            try:
                row = list(map(float, input(f"Row {i+1}: ").split()))
                if len(row) != cols:
                    print(f"Error: Expected {cols} elements, got {len(row)}. Try again.")
                    continue
                matrix.append(row)
                break
            except ValueError:
                print("Error: Please enter valid numbers. Try again.")
    
    return matrix


def input_vector(size, prompt="Enter vector"):
    """Helper function to input a vector"""
    print(f"\n--- {prompt} ---")
    print(f"Enter {size} values (space-separated):")
    while True:
        try:
            vector = list(map(float, input().split()))
            if len(vector) != size:
                print(f"Error: Expected {size} values, got {len(vector)}. Try again.")
                continue
            return vector
        except ValueError:
            print("Error: Please enter valid numbers. Try again.")


def main_menu():
    """Main menu for matrix operations"""
    print("\n" + "="*60)
    print("         MATRIX WIZARD BY EZZNASR")
    print("="*60)

    while True:
        print("\n--- MENU OPTIONS ---")
        print("1. Get REF (Row Echelon Form)")
        print("2. Get RREF (Reduced Row Echelon Form)")
        print("3. Get Matrix Inverse (A⁻¹)")
        print("4. Calculate Rank of Matrix")
        print("5. Calculate Rank of Matrix and Augmented Matrix")
        print("6. Add Two Matrices (A + B)")
        print("7. Multiply Two Matrices (A × B)")
        print("8. Solve Linear System using LU Decomposition (Ax = b)")
        print("9. Exit")

        choice = input("\nEnter your choice (1-9): ")

        if choice == '9':
            print("\n" + "="*60)
            print("Thank you for using MATRIX WIZARD BY EZZNASR. Goodbye!")
            print("="*60)
            break

        if choice not in ['1', '2', '3', '4', '5', '6', '7', '8']:
            print("❌ Invalid choice! Please enter a number between 1 and 9.")
            continue

        print("\n" + "="*60)

        if choice in ['1', '2', '3', '4']:
            matrix = input_matrix("MATRIX INPUT")
            print("\n" + "="*60)

            if choice == '1':
                get_ref_with_steps(matrix)
            elif choice == '2':
                get_rref_with_steps(matrix)
            elif choice == '3':
                get_inverse_with_steps(matrix)
            elif choice == '4':
                get_ranks(matrix)

        elif choice == '5':
            matrix = input_matrix("MATRIX A INPUT")
            
            print("\n--- AUGMENTED MATRIX INPUT ---")
            aug_cols = int(input("Enter number of additional columns for augmentation: "))
            augmented = [row[:] for row in matrix]

            print(f"\nEnter augmentation columns row by row (space-separated):")
            for i in range(len(matrix)):
                while True:
                    try:
                        aug_row = list(map(float, input(f"Row {i+1} augmentation: ").split()))
                        if len(aug_row) != aug_cols:
                            print(f"Error: Expected {aug_cols} elements. Try again.")
                            continue
                        augmented[i].extend(aug_row)
                        break
                    except ValueError:
                        print("Error: Please enter valid numbers. Try again.")

            print("\n" + "="*60)
            get_ranks(matrix, augmented)

        elif choice == '6':
            matrix1 = input_matrix("MATRIX A INPUT")
            matrix2 = input_matrix("MATRIX B INPUT")
            print("\n" + "="*60)
            add_matrices_with_steps(matrix1, matrix2)

        elif choice == '7':
            matrix1 = input_matrix("MATRIX A INPUT")
            matrix2 = input_matrix("MATRIX B INPUT")
            print("\n" + "="*60)
            multiply_matrices_with_steps(matrix1, matrix2)

        elif choice == '8':
            matrix = input_matrix("COEFFICIENT MATRIX A INPUT")
            n = len(matrix)
            vector = input_vector(n, "CONSTANT VECTOR b INPUT")
            print("\n" + "="*60)
            solve_system_lu(matrix, vector)

        print("\n" + "="*60)


# Run the program
if __name__ == "__main__":
    main_menu()
