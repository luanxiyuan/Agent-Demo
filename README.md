# File Management Agent with pydantic-ai

A powerful AI agent built with pydantic-ai that can manage files in the `languages` directory. The agent uses GPT-4o-mini to understand natural language queries and perform file operations.

## Features

- **List Files**: List all files in the languages directory
- **Read Files**: Read and display file content
- **Rename Files**: Rename files by adding or changing extensions
- **Natural Language Processing**: Use natural language to interact with the agent
- **Type Safety**: Full type safety with Pydantic models

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Set your OpenAI API key as an environment variable:
```bash
# On Windows
set OPENAI_API_KEY=your_api_key_here

# On macOS/Linux
export OPENAI_API_KEY=your_api_key_here
```

Or create a `.env` file in the project root:
```
OPENAI_API_KEY=your_api_key_here
```

## Usage

### Interactive Mode

Run the agent in interactive mode:
```bash
python file_agent.py
```

This will start an interactive session where you can ask questions like:
- "What files are in the languages folder?"
- "Read the content of file 'a'"
- "Rename file 'b' to have a .txt extension"
- "Show me all files and their content"

### Programmatic Usage

```python
from file_agent import FileManagementAgent, FileRenameRequest, FileReadRequest

# Initialize the agent
agent = FileManagementAgent(api_key="your_api_key")

# List all files
result = agent.list_files()
print(f"Found {result.count} files: {result.files}")

# Read a file
read_request = FileReadRequest(filename="a")
read_result = agent.read_file(read_request)
if read_result.success:
    print(f"Content: {read_result.content}")

# Rename a file
rename_request = FileRenameRequest(filename="b", new_extension="txt")
rename_result = agent.rename_file(rename_request)
if rename_result.success:
    print(f"Renamed to: {rename_result.new_name}")

# Use natural language queries
response = agent.process_query("What files are available and show me the first one?")
print(response)
```

### Testing

Run the test script to see the agent in action:
```bash
python test_file_agent.py
```

## API Reference

### FileManagementAgent

The main agent class that handles all file operations.

#### Methods

- `list_files() -> FileListResponse`: List all files in the languages directory
- `read_file(request: FileReadRequest) -> FileReadResponse`: Read file content
- `rename_file(request: FileRenameRequest) -> FileRenameResponse`: Rename a file
- `process_query(user_query: str) -> str`: Process natural language queries

### Pydantic Models

#### FileListResponse
- `files: List[str]`: List of filenames
- `count: int`: Total number of files

#### FileReadRequest
- `filename: str`: Name of the file to read

#### FileReadResponse
- `success: bool`: Whether the operation was successful
- `filename: str`: Name of the file that was read
- `content: str`: File content
- `message: str`: Success or error message

#### FileRenameRequest
- `filename: str`: Name of the file to rename
- `new_extension: str`: New extension to add

#### FileRenameResponse
- `success: bool`: Whether the operation was successful
- `old_name: str`: Original filename
- `new_name: str`: New filename with extension
- `message: str`: Success or error message

## Examples

### Natural Language Queries

The agent can understand various natural language queries:

```
"What files are in the languages folder?"
→ Lists all files in the languages directory

"Read the content of file 'a'"
→ Reads and displays the content of file 'a'

"Rename file 'b' to have a .txt extension"
→ Renames 'b' to 'b.txt'

"Show me all files and read the first one"
→ Lists all files and reads the content of the first file

"What's the content of the second file?"
→ Reads the content of the second file in the directory
```

### Direct Function Calls

```python
# List files
files = agent.list_files()
print(files.files)  # ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']

# Read file
result = agent.read_file(FileReadRequest(filename="a"))
if result.success:
    print(result.content)

# Rename file
result = agent.rename_file(FileRenameRequest(filename="b", new_extension="py"))
if result.success:
    print(f"Renamed {result.old_name} to {result.new_name}")
```

## Error Handling

The agent includes comprehensive error handling:

- **File Not Found**: Returns appropriate error messages when files don't exist
- **Permission Errors**: Handles permission-related issues gracefully
- **Invalid Operations**: Validates operations before executing them
- **API Errors**: Handles OpenAI API errors with informative messages

## Requirements

- Python 3.8+
- pydantic-ai
- openai
- python-dotenv

## License

This project is open source and available under the MIT License.
