def multiply_one_iteration(n, m):
    """
    Multiplies N and M using the standard multiplication operator.
    This is effectively a single-step operation at the high-level language level.
    """
    return n * m

def multiply_n_iterations(n, m):
    """
    Multiplies N and M using repeated addition.
    This takes N iterations of adding M to a running total.
    """
    result = 0
    # Iterates exactly n times
    for _ in range(abs(n)):
        result += m
    
    # Handle negative cases for N
    return result if n >= 0 else -result

# Example usage
n_val, m_val = 5, 6
print(f"1-Iteration Result: {multiply_one_iteration(n_val, m_val)}")
print(f"N-Iteration Result: {multiply_n_iterations(n_val, m_val)}")
