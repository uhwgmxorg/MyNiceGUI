# MyNiceGUI

A small example application built with [NiceGUI](https://nicegui.io/) and Python. The user interface allows users to select colors, preview the selection as JSON, and download the generated file.

## Screenshot

![MyNiceGUI - color selection and JSON preview](Doc/2026-12-29_08-51.png)

## Features

- Selection from eight available colors
- Warning message when no color is selected
- Preview of the selection as formatted JSON
- Download of the `colors.json` file
- Local start with a simple Python command

## Requirements

- Python 3
- `pip`
- A virtual Python environment is recommended

## Installation

Clone the repository and change to the project directory:

```bash
git clone https://github.com/uhwgmxorg/MyNiceGUI.git
cd MyNiceGUI
```

Create a virtual environment and install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Start the application

```bash
python main.py
```

By default, the application is available at <http://127.0.0.1:3015>. In local mode, NiceGUI opens the browser automatically.

## Usage

1. Select one or more colors.
2. Click **Submit**.
3. Review the generated JSON structure in the **JSON preview** dialog.
4. Click **Download** to download the `colors.json` file.

When no color is selected, the application shows a warning message and does not open the preview dialog.

## Example output

```json
{
  "colors": ["black", "magenta", "cyan"]
}
```

## Configuration

The application supports the following environment variables:

| Variable     | Default | Description                               |
| ------------ | ------- | ----------------------------------------- |
| `PORT`       | `3015`  | Port on which the application listens     |
| `PRODUKTION` | not set | Activates production mode when set to `1` |

Example using a different port:

```bash
PORT=8080 python main.py
```

For production mode:

```bash
PRODUKTION=1 python main.py
```

In production mode, automatic browser opening and reload are disabled.

## Project structure

```text
.
├── Doc/
│   └── 2026-12-29_08-51.png
├── Jenkinsfile
├── README.md
├── main.py
└── requirements.txt
```

## Dependencies

- [NiceGUI 4.2.0](https://nicegui.io/)

The dependencies are defined in `requirements.txt`.
