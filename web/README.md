# Frontend

This is a React frontend built with Plotly, React Router v7, Vite, Tailwind and shadcn/ui components.

![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Plotly](https://img.shields.io/badge/Plotly-9D346C?style=for-the-badge&logo=plotly&logoColor=white)
![React Router](https://img.shields.io/badge/React_Router-F94B4B?style=for-the-badge&logo=react-router&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![shadcn/ui](https://img.shields.io/badge/shadcn--ui-000000?style=for-the-badge&logo=shadcnui&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Axios](https://img.shields.io/badge/Axios-5A29E4?style=for-the-badge&logo=axios&logoColor=white)
![i18next](https://img.shields.io/badge/i18next-04948b?style=for-the-badge&logo=i18next&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 📚 Table of Contents

- [1. Getting Started](#-1-getting-started)
  - [1.1. Installation](#-11-installation)
  - [1.2. Set Environment Variables](#-12-set-environment-variables)
- [2. Running the Application](#️-2-running-the-application)
  - [2.1. Development Mode](#-21-development-mode)
  - [2.2. Building for Production](#-22-building-for-production)
- [3. Docker Deployment](#-3-docker-deployment)
- [4. Using the application](#-4-using-the-application)
  - [4.1. (Optional) Sign Up](#-41-optional-sign-up)
  - [4.2. Log In](#-42-log-in)
- [5. Project Structure](#️-5-project-structure)

## 🚀 1. Getting Started

### 📦 1.1. Installation

Install the dependencies:

```bash
npm install
```

You can also use the following command:

```bash
npm i
```

### 🌱 1.2. Set Environment Variables

**1.** Copy the example file `.env.example` to create your own `.env` file inside the `web` folder.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

On Linux, macOS or Windows Bash:

```bash
cp .env.example .env
```

Alternatively, you can manually create a `.env` file there.

**2.** Open the `.env` file and make sure it contains the following environment variables. You can replace the values according to your preferences or needs. Save the file.

```bash
VITE_API_URL=http://localhost:8000/
```

> 💡 **Note:** `VITE_API_URL` refers to the exposed API or backend URL. In this example, it contains the host and port.

## ⚙️ 2. Running the Application

### 💻 2.1. Development Mode

Start the development server:

```bash
npm run dev
```

The application will be available at `http://localhost:5173`

### 🛠️ 2.2. Building for Production

Create a production build:

```bash
npm run build
```

## 🐋 3. Docker Deployment

The containerized application can be deployed to any platform that supports Docker.

To build using Docker:

```bash
docker build -t bio-web .
```

Then, run the container:

```bash
docker run -p 3000:3000 --name bio-web-container bio-web
```

The app will run on port 3000.

## 👤 4. Using the application

### 📝 4.1. (Optional) Sign Up

You can sign up to create your own user account.

### 🔑 4.2. Log In

Log in with your own user account, or use the following credentials:

- **Administrator account:** This user can restore the database.
  
  - **Username:** `admin`  
  - **Password:** `Admin1234!`

- **Analyst account:** This user cannot restore the database.

  - **Username:** `analyst`  
  - **Password:** `Analyst1234!`

## 🗃️ 5. Project Structure

Here is an overview of the main folders and contents of the frontend application:

```text
web/
├── app/                   # Main source folder (root component, routes)
│   ├── auth/              # Authentication components (provider, log-in, sign-up)
│   ├── components/        # Shared and reusable components
│   │   ├── dashboard/     # Dashboard-specific reusable components (card, plots)
│   │   └── ui/            # Prebuilt UI elements (buttons, inputs, selectors)
│   ├── dashboards/        # Individual dashboards
│   ├── home/              # Home page components
│   ├── lib/               # API services, utility functions, types
│   └── pages/             # Other pages (landing page)
├── locales/               # Internationalization resources (JSON files)
├── public/                # Static assets (images)
├── package.json           # Project metadata and dependencies
└── README.md              # You are here
```
