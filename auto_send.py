import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Setup your HTML content with placeholders
html_template = open("index.html", "r", encoding="utf-8").read()

# Parameters to inject into the HTML
data = {
    "newsletter_title": "Weekly Newsletter",
    "donation_title": "Medical Aid for Gaza",
    "donation_desc": "We're raising funds for urgent medical supplies.",
    "donation_link": "https://yourdonationlink.com",
    "event_1_title": "Protest for Justice",
    "event_1_desc": "Join us in the city square for a peaceful protest.",
    "event_1_date": "July 13, 2025",
    # Add more as needed
}

issue_number = 0

donation_data = list(dict())
# image_link
# title
# description 
donation_page_link = "" # per item? or one link for the whole list?
# link to page (button)

event_data = list(dict())
# image_link 
# title 
# description 
# date
# time
# location
# instagram link
# add to calendar button

blog_data = list(dict())
# image_link
# title
# description
# link to page


recap_data = list(dict())
# image_link
# title
# description
# link to instgram post

# footer buttons
# join our team, join community, fill volunteer form


# html_content = html_template.format(**data)
html_content = html_template

# Email setup
sender_email = "ku.sfp23@gmail.com"
sender_password = "pgob esrw yyzf urxj"
# sender_password = "Koc.uni23!!"
subject = "Your Weekly KUSFP Newsletter"

# Testing email list
recipients = ["habuzahra24@ku.edu.tr", "helbehisy24@ku.edu.tr"]

# Send to each recipient
for receiver in recipients:
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = sender_email
    msg["To"] = receiver

    part2 = MIMEText(html_content, "html")
    msg.attach(part2)

    # Send the email
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(sender_email, sender_password)
        server.sendmail(sender_email, receiver, msg.as_string())

    print(f"Sent to {receiver}")
