from batch_calculator import process_calculation

def test_process_calculation():
    assert process_calculation("add", "7", "5") == ("OK", 12, "")

<<<<<<< HEAD
def test_process_calculation_sub():
    assert process_calculation("subtract", "10", "3") == ("OK", 7, "")

def test_process_calculation_multi():
    assert process_calculation("multiply", "2", "9") == ("OK", 18, "")

def test_process_calculation_divide():
    assert process_calculation("divide", "99", "11") == ("OK", 9, "")

def test_process_calculation_negative():
    assert process_calculation("add", "-7", "5") == ("OK", -2, "")

def test_process_calculation_decimal():
    assert process_calculation("add", "7.5", "5.5") == ("OK", 13.0, "")

def test_process_calculation_white():
    assert process_calculation("add", " 7 ", " 5 ") == ("OK", 12, "")

def test_process_calculation_operarion():
    assert process_calculation("square", "5", "2") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_process_calculation_unkown():
    assert process_calculation("add", "5", "X") == ("ERROR", "", "INVALID_NUMBER")

def test_process_calculation_zeroDiv():
    assert process_calculation("divide", "10", "0") == ("ERROR", "", "DIVISION_BY_ZERO")










######
=======
#
>>>>>>> origin/main
