import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

def make_email_message(sender, recipients, subject, image_path=None):
    # Create a MIMEMultipart email message
    msg = MIMEMultipart('alternative')
    msg['Subject'] = subject
    msg['From'] = sender
    msg['To'] = ', '.join(recipients)

    # Add plain text and HTML parts
    text = "Hello World!"
    html = """\
    <html>
      <body>
        <h4>Hello World!</h4>
      </body>
    </html>
    """

    msg.attach(MIMEText(text, 'plain'))
    msg.attach(MIMEText(html, 'html'))

    # If image_path is provided, attach the image
    if image_path:
        with open(image_path, 'rb') as f:
            img_data = f.read()
        image = MIMEImage(img_data, name=image_path)
        image.add_header('Content-Disposition', 'attachment', filename=image_path)
        msg.attach(image)

    return msg

def send_email(sender, recipients, msg, smtp_server='localhost', smtp_port=25):
    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.sendmail(sender, recipients, msg.as_string())
        print("Email sent successfully.")

# Example usage
SENDER = 'you@example.com'
RECIPS = ['friend@example.com']
SUBJECT = 'Test Email with HTML and Image'
IMG_FILE = 'path/to/image.jpg'  # or None if you don't want to attach an image

msg = make_email_message(SENDER, RECIPS, SUBJECT, image_path=IMG_FILE)
send_email(SENDER, RECIPS, msg)
