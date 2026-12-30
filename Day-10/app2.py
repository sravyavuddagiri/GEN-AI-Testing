def test_division():
    try:
        result=10/0
    except ZeroDivisionError:
        print("Test passed: Division by zero" )
    else:
        print("test failed:exception not generated")
    finally:
        print("Test execution completed!")

test_division()