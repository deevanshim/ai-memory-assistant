conversation = []


def add_message(role, message):

    conversation.append({
        "role": role,
        "content": message
    })


def get_history():

    history = ""

    for message in conversation:
        history += f"""
{message['role']}:
{message['content']}

"""

    return history