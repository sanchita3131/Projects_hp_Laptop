with open('sent_message.txt','r+') as file:
    original_message=file.read()

    file.seek(0)
    
    delete_message="The message is now deleted"
    file.truncate(26)
    file.write(delete_message)