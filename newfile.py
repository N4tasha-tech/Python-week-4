def modify_file(input_filename, output_filename):
    """
    Read content from input_filename,
    Convert it to uppercase,
    Write it to output_filename.
    """
    try:
        with open(input_filename, "r") as infile:
            content = infile.read()

        # Text conversion to uppercase
        modified_content = content.upper()

        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified content written to {output_filename}")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied while accessing '{input_filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def user_file_handler():"""Ask the user for a filename and try to process it.
"""
filename = input("Enter the name of the file to read: ")
output_file = "modified_" + filename

modify_file(filename, output_file)


# Run the program
if __name__ == "__main__":
    user_file_handler()
