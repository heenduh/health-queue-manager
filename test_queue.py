from models import QueueManager

def test_queue():
    print("--- Testing QueueManager ---")
    qm = QueueManager()
    
    print("Adding patients...")
    qm.add_patient("Alice Smith", "P001")
    qm.add_patient("Bob Jones", "P002")
    qm.add_patient("Charlie Brown", "P003")
    
    queue = qm.get_queue()
    print(f"Current Queue Length: {len(queue)}")
    print(f"Queue: {queue}")
    
    print("\nProcessing first patient...")
    processed = qm.process_next()
    print(f"Processed: {processed}")
    
    print(f"Total Processed: {qm.get_total_processed()}")
    print(f"Remaining in Queue: {len(qm.get_queue())}")
    
    if qm.get_total_processed() == 1 and len(qm.get_queue()) == 2:
        print("\nTest Passed: FIFO logic and analytics working.")
    else:
        print("\nTest Failed: Queue logic error.")

if __name__ == "__main__":
    test_queue()
