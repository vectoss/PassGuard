# 🛡️ PassGuard

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Version](https://img.shields.io/badge/Version-2.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey)

PassGuard is a lightweight command-line cybersecurity tool for password strength analysis and secure password generation.

## Features

- Password strength analysis
- Cryptographically secure password generation
- Custom password length (15–128 characters)
- Hidden password input
- Colored terminal interface
- Interactive command-line menu
- No external dependencies
- Local processing without network requests

## Installation

```bash
git clone https://github.com/vectoss/PassGuard.git
cd PassGuard
python3 main.py
```

## Requirements

- Python 3.9 or higher

## Technologies

- Python
- Regular Expressions
- Secrets
- Getpass
- ANSI Escape Codes

## Security

PassGuard uses Python's secrets module for cryptographically secure random password generation.

Password strength analysis is heuristic and does not guarantee password security or detect compromised passwords.

## Roadmap

- [x] Password strength checker
- [x] Secure password generator
- [x] Interactive CLI
- [ ] Common password detection
- [ ] Unit testing
- [ ] Graphical user interface

## Author

Developed by [vectoss](https://github.com/vectoss).

## License

This project is licensed under the MIT License.