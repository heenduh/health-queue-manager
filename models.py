from datetime import datetime
from collections import deque

class Patient:
    """
    Patient class to store patient details and calculate waiting time.
    """
    def __init__(self, name, patient_id):
        self.name = name
        self.patient_id = patient_id
        self.arrival_time = datetime.now()

    def get_waiting_duration(self):
        """
        Calculates how long the patient has been in the queue in minutes.
        """
        now = datetime.now()
        duration = now - self.arrival_time
        return round(duration.total_seconds() / 60, 2)

    def __repr__(self):
        return f"Patient(ID: {self.patient_id}, Name: {self.name}, Arrival: {self.arrival_time.strftime('%H:%M:%S')})"

class QueueManager:
    """
    QueueManager class to handle FIFO patient queuing and analytics.
    """
    def __init__(self):
        self.waiting_list = deque()
        self.total_processed = 0

    def add_patient(self, name, patient_id):
        """Adds a new patient to the end of the queue."""
        new_patient = Patient(name, patient_id)
        self.waiting_list.append(new_patient)
        return new_patient

    def process_next(self):
        """Removes the first patient in the queue and increments processed count."""
        if self.waiting_list:
            patient = self.waiting_list.popleft()
            self.total_processed += 1
            return patient
        return None

    def get_queue(self):
        """Returns the current waiting list."""
        return list(self.waiting_list)

    def get_total_processed(self):
        """Returns the total number of patients processed."""
        return self.total_processed
