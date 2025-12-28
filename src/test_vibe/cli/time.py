from datetime import datetime

def main():
    """Print the current time."""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Current time: {current_time}")
