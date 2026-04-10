cat_names = []  # Initialize an empty list to store cat names
while True:  # Start an infinite loop that will break when user chooses to stop
    print('Enter the name of cat ' + str(len(cat_names) + 1) + ' (Or enter nothing to stop.):')  # Prompt user to enter a cat name
    name = input()  # Get user input
    if name == '':  # Check if user chose to stop entering names
        break  # Exit the loop if user chose to stop
    cat_names = cat_names + [name]  # Add the entered name to the list of cat names
print('The cat names are:')  # Print a message to confirm that we're about to list the cat names
for name in cat_names:  # Iterate over each cat name in the list
    print(' ' + name)  # Print the cat name with a space for better readability