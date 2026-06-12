# Knowledge base
responses = {
    'hello' : 'Hi, I am your personal chat bot, how may I assist you?',
    'bye' : 'Come back later :3',
    'what is your name?' : 'Oh.... I am a machine :( I never got a name',
    'how are you': 'I am living inside your computer :3, the condition of your computer determines my wellness',
    'how old are you': 'I was born on 12 june 2026 :3' 
}

# The variable handling the loop and user input
user_input = 1


# The main loop
while(user_input != 'exit'):

    # Formatting the user input to handle edge cases
    user_input = str.lower(input(f'Ask the chatbot anything!\nType exit to close the program.\n\n\n'))
    
    # Getting the data from the knowledge base
    print(responses.get(user_input, ";( I don't know the answer to that question"))
    