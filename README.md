# Gemini Project Workspace

This workspace contains a collection of utility tools and applications, featuring a PDF manipulation tool and a React-based task manager.

## Projects

### 1. PDF Crop Tool (`pdf_crop/`)
A versatile utility for extracting specific pages or ranges from PDF files.
- **Interfaces**: GUI (Tkinter), Web (Streamlit), and CLI.
- **Tech Stack**: Python, `pypdf`, `streamlit`.
- **Usage**: See `pdf_crop/PROJECT_LOG.md` for detailed instructions.

### 2. To-Do App (`to_do/`)
A modern, responsive task management web application.
- **Features**: Task persistence via LocalStorage, filtering (All/Active/Completed).
- **Tech Stack**: React 19, TypeScript, Vite.
- **Getting Started**:
  ```bash
  cd to_do
  npm install
  npm run dev
  ```

---

## Workspace Setup

### Prerequisites
- Python 3.x
- Node.js & npm

### Git Configuration
The workspace is configured to ignore Gemini-specific metadata:
- `.gemini/` is added to `.gitignore`.

---

## Development

Refer to `GEMINI.md` for detailed internal architectural context and development guidelines used by the Gemini CLI agent.
