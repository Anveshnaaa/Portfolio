from datetime import datetime
import os

def log_contact_submission(data, log_dir='logs'):
    """Save contact form submission to file"""
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    log_file = os.path.join(log_dir, 'contacts.txt')
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    with open(log_file, 'a') as f:
        f.write(f"\n{'='*50}\n")
        f.write(f"Timestamp: {timestamp}\n")
        f.write(f"Name: {data.get('name', 'N/A')}\n")
        f.write(f"Email: {data.get('email', 'N/A')}\n")
        f.write(f"Message: {data.get('message', 'N/A')}\n")
    
    return True

def validate_contact_data(data):
    """Basic validation for contact form"""
    required = ['name', 'email', 'message']
    for field in required:
        if not data.get(field):
            return False, f"Missing field: {field}"
    
    # basic email check
    email = data.get('email')
    if '@' not in email or '.' not in email:
        return False, "Invalid email format"
    
    return True, "Valid"
