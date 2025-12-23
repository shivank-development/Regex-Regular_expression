import email
def processMsg(entire_msg):
    body=''
    msg=email.message_from_string(entire_msg)
    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type()=='text/plain':
                body=part.get_payload()
                break
        else:
            body=msg.get_payload(decode=True)
    else:
        body=msg.get_payload(decode=True)
    return body                