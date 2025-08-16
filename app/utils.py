def generate_random_string(length=16):
    import random
    import string
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def send_email(subject, recipient, body):
    from flask_mail import Mail, Message
    mail = Mail()
    msg = Message(subject, recipients=[recipient])
    msg.body = body
    mail.send(msg)

def format_datetime(dt):
    return dt.strftime('%Y-%m-%d %H:%M:%S')

def is_valid_email(email):
    import re
    email_regex = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(email_regex, email) is not None

def hash_password(password):
    from werkzeug.security import generate_password_hash
    return generate_password_hash(password)

def verify_password(password, hashed_password):
    from werkzeug.security import check_password_hash
    return check_password_hash(hashed_password, password)