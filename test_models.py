from models import Patient
import time

def test_patient():
    print("--- Testing Patient Class ---")
    p = Patient("John Doe", "P001")
    print(f"Registered: {p}")
    
    print("Waiting for 5 seconds...")
    time.sleep(5)
    
    duration = p.get_waiting_duration()
    print(f"Waiting duration: {duration} minutes")
    
    if duration > 0:
        print("Test Passed: get_waiting_duration() works.")
    else:
        print("Test Failed: get_waiting_duration() result is 0 or less.")

if __name__ == "__main__":
    test_patient()
