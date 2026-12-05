# PyShell

A remote shell proof of concept written in Python. The project explores TCP socket programming, client-server communication, command execution and file transfer using the Python standard library.

## Functionality

- TCP communication between a server and an agent.
- Interactive command-line interface for sending commands and displaying their output.
- Working directory management and file system operations.
- Basic file upload and download functionality.
- Command-line argument parsing for server and agent modes.
- Generator-based file reading in chunks.

## Requirements

- Python 3
- Windows (the directory listing implementation uses Windows-specific commands)

No third-party Python packages are required.

## Installation

```bash
git clone https://github.com/sflomm/PyShell.git
cd PyShell
```

## Usage

`PyShell.py` is the main entry point and contains both the server and agent implementations. The command-line help describes the available modes and arguments:

```bash
python PyShell.py --help
```

The project is intended for experimentation in an isolated, authorised local environment only. The server and agent communicate over TCP, and the server presents an interactive prompt when an agent connects.

## Implementation

| Python module | Purpose |
| --- | --- |
| `socket` | TCP communication |
| `subprocess` | Execution of system commands |
| `argparse` | Command-line interface |
| `shlex` | Command parsing |
| `os` | File system and working directory management |

## Project Structure

| File | Description |
| --- | --- |
| `PyShell.py` | Main server and agent implementation |
| `PyShell_server.py` | Alternative server and agent implementation experimenting with thread pools |
| `PyShell_client.py` | Minimal TCP client prototype |
| `Test_CE.py` | Interactive command execution experiment |
| `test_argparse.py` | Command-line argument parsing experiment |

## Testing

The repository contains standalone scripts for experimenting with command execution and argument parsing. It does not contain an automated unit test suite.

## Limitations

- Communication is neither authenticated nor encrypted.
- The main implementation handles one active agent session at a time.
- TCP message framing and file transfer error handling are incomplete.
- Some commands are platform-specific.

This project is an educational proof of concept, not a production-ready remote administration tool. It must not be used on systems without explicit permission from their owner or exposed to untrusted networks.
