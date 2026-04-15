# Workspace Overview

This workspace contains two distinct projects: a PDF utility and a web-based to-do application.

---

## 1. PDF Crop Tool (`pdf_crop/`)

A utility for extracting specific pages or ranges from PDF files and saving them as new documents.

### Purpose
- To provide a simple and flexible way to manipulate PDF files.
- Supports multiple interfaces: GUI (Tkinter), Web (Streamlit), and CLI.

### Main Technologies
- **Language**: Python 3.x
- **Libraries**: `pypdf`, `streamlit`, `tkinter`

### Building and Running
- **Dependencies**: 
  ```bash
  pip install pypdf streamlit
  ```
- **Run GUI**:
  ```bash
  python pdf_crop/pdf_crop_gui.py
  ```
- **Run Web (Streamlit)**:
  ```bash
  streamlit run pdf_crop/streamlit_app.py
  ```
- **Run CLI**:
  ```bash
  python pdf_crop/pdf_extract_cli.py [input.pdf] [output.pdf] [pages]
  # Example: python pdf_crop/pdf_extract_cli.py sample.pdf result.pdf 1-3,5
  ```

### Key Files
- `pdf_crop_gui.py`: Tkinter-based desktop application.
- `streamlit_app.py`: Modern web interface.
- `pdf_extract_cli.py`: Command-line tool for automation.
- `PROJECT_LOG.md`: Detailed development history and usage instructions.

---

## 2. To-Do App (`to_do/`)

A modern, responsive web application for managing tasks, built with React and TypeScript.

### Project Overview
- **Purpose**: A functional "to-do" list with local storage persistence and filtering.
- **Technologies**: React 19, TypeScript, Vite.
- **Architecture**: Component-based with custom hooks for state management (e.g., `useLocalStorage`).

### Building and Running
- **Install Dependencies**:
  ```bash
  cd to_do
  npm install
  ```
- **Development Server**:
  ```bash
  npm run dev
  ```
- **Build for Production**:
  ```bash
  npm run build
  ```
- **Linting**:
  ```bash
  npm run lint
  ```

### Development Conventions
- **Naming**: PascalCase for components, camelCase for variables/functions.
- **Styles**: Vanilla CSS (e.g., `App.css`).
- **Persistence**: Tasks are saved to `localStorage` under the key `todo-tasks`.
- **Filtering**: Supports 'All', 'Active', and 'Completed' views.

### Key Files
- `src/App.tsx`: Main application component containing logic for tasks, filtering, and persistence.
- `package.json`: Project metadata, scripts, and dependencies.
- `tsconfig.json`: TypeScript configuration.

---

## Workspace Usage

- This is a multi-project workspace.
- For Python-related tasks, focus on the `pdf_crop/` directory.
- For Web/Frontend-related tasks, focus on the `to_do/` directory.
