def getSubject(msg, default='(no Subject line)'):
    """
    Extracts the 'Subject:' line from a message.

    Args:
        msg (iterable): An iterable of strings (e.g., lines of an email).
        default (str): Default value if no subject line is found.

    Returns:
        str: The subject line (without newline), or default.
    """
    for line in msg:
        if line.startswith('Subject:'):
            return line.strip()
        if line.strip() == '':
            break  # Stop at first blank line (end of headers)
    return default
                                                                                                                                                                                                                                      