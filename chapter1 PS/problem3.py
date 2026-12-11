
import os  # Import the os module to interact with the operating system

def list_directory(path='.'):
    """
    Prints all entries in the given directory path.
    Indicates whether each entry is a file or directory.
    Default path is the current directory ('.').
    """
    try:
        # Use os.scandir() to get an iterator of os.DirEntry objects
        with os.scandir(path) as it:
            print(f"Contents of '{path}':")
            for entry in it:
                # Check if the entry is a directory or file
                if entry.is_dir():
                    entry_type = "📁 Directory"
                elif entry.is_file():
                    entry_type = "📄 File"
                else:
                    entry_type = "❓ Other"

                # Print the entry name along with its type
                print(f"{entry.name} — {entry_type}")

    # Handle case where the path does not exist
    except FileNotFoundError:
        print(f"Error: Directory '{path}' not found.")

    # Handle case where permission is denied
    except PermissionError:
        print(f"Error: Permission denied for '{path}'.")

    # Handle other general OS errors
    except OSError as e:
        print(f"OS error: {e}")

# Main entry point of the script
if __name__ == '__main__':
    # Ask user for directory path, default to current directory if empty
    dir_path = input("/html").strip() or '.'
    
    # Call the function to list directory contents
    list_directory(dir_path)
