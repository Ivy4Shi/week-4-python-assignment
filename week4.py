def modify_text(text):
    """Modify the text in some simple way (example: make uppercase)."""
    return text.upper()

def main():
    # Ask user for the input filename
    input_file = input("Enter the name of the file to read: ").strip()

    try:
        # Try to open and read the file
        with open(input_file, "r") as file:
            content = file.read()

        # Modify the content
        modified_content = modify_text(content)

        # Create a new output file name
        output_file = "modified_" + input_file

        # Write the modified content to a new file
        with open(output_file, "w") as file:
            file.write(modified_content)

        print(f"✅ File '{input_file}' read successfully!")
        print(f"📝 Modified content written to '{output_file}'")

    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' was not found.")
    except PermissionError:
        print(f"❌ Error: You don’t have permission to read '{input_file}'.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
