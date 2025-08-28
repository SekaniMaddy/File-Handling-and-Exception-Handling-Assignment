def process_file(input_file, output_file):
    try:
        with open(input_file, 'r') as file:
            content = file.read()

            word_count = len(content.split())
            upper_text = content.upper()

            with open(output_file, 'w') as file:
                file.write("=== PROCESSED TEXT ===\n")
                file.write(upper_text + "\n\n")
                file.write(f"WORD COUNT: {word_count}\n")
    print(f"Success: Processed content written to '{output_file}'")

    except FileNotFoundError:
    print(f"Error: The file '{input_file}' was not found.")
    except FileNotFoundError:
    print(f"Error: You don't have permission to read or write files.)
    except Exception as e:
        print(f"An Unexpected error: {e}")

if__name__=="__main__":
    input_file = 'input("Enter the input filename (e.g., input.txt): ").strip()
    output_filename = "output.txt"

    process_file(input_file, output_filename)

