"""Complete this function for the SCCM4910 coursework.
<<<<<<< HEAD

=======
#
>>>>>>> origin/main
Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
<<<<<<< HEAD
    if operation not in ("add", "subtract", "multiply", "divide"):
        return ("ERROR", "", "UNKNOWN_OPERATION")

    a = a_text.strip()
    b = b_text.strip()

    try:
        a = float(a)
        b = float(b)
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")
=======

    if operation not in ("add", "subtract", "multiply", "divide"):
        return("ERROR", "", "UNKOWN_OPERATION")

    a = a_text.strip()
    b = b_text.strip()
    
    try:
        a = float(a)
        b = float(b)
    except:
        return("ERROR", "", "INVALID_NUMBER")
>>>>>>> origin/main

    if operation == "add":
        result = add(a, b)
    elif operation == "subtract":
        result = subtract(a, b)
    elif operation == "multiply":
        result = multiply(a, b)
<<<<<<< HEAD
    else:  
        if b == 0:
            return ("ERROR", "", "DIVISION_BY_ZERO")
        result = divide(a, b)

    return ("OK", result, "")

=======
    else:
        if b == 0:
            return("ERROR", "", "DIVISION_BY_ZERO")
        result = divide(a, b)

    return("OK", result, "")
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """
    raise NotImplementedError("Complete process_calculation for the coursework")
>>>>>>> origin/main
