# Health-Clinic Queue Manager

A functional web application designed to digitize patient intake. It replaces manual paper logs with a system that organizes patients in the order they arrive (FIFO), tracks medical staff efficiency, and provides real-time updates on the clinic's volume.

## Features
- **Patient Registration**: A digital form to collect patient details (Name, ID).
- **Live Waiting List**: Real-time view of patients in FIFO order.
- **Daily Analytics**: Tracker for the total number of patients processed.
- **Premium UI**: Modern dark mode with glassmorphism and smooth transitions.

## Technical Specifications
- **Framework**: Flask (Python)
- **OOP Integration**: `Patient` class for structured data storage.
- **Data Structure**: `collections.deque` for efficient FIFO queue management.
- **Aesthetics**: Custom Vanilla CSS with Inter typography.

## Prerequisites
- Python 3.8+
- pip (Python package manager)

## Installation & Setup
1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd "health queue manager"
   ```

2. **Install Dependencies**:
   ```bash
   pip install Flask
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```

4. **Access the Application**:
   Open your browser and navigate to `http://127.0.0.1:5000`

## Project Structure
- `app.py`: Main Flask application and routing.
- `models.py`: Patient class and QueueManager logic.
- `templates/`: HTML templates (Dashboard & Registration).
- `static/`: CSS and assets.
- `test_models.py` & `test_queue.py`: Logic verification scripts.
