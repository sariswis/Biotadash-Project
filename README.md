# BiotaDash: Development of a Data Product for Human Gut Microbiota Analysis

This degree project develops a data-driven solution for the management, characterization, and visualization of human gut microbiota datasets, facilitating exploratory data analysis of human subjects and microorganisms by integrating clinical and biological approaches. 

To achieve this, a web application with interactive dashboards was built, providing insights into potential associations between individuals’ demographics and clinical profiles and the composition of their microbiome.

<table>
  <tr>
    <td><img src="docs/assets/map-locations.png" alt="Map locations" width="100%"/></td>
    <td><img src="docs/assets/correlation-heatmap.png" alt="Correlation heatmap" width="100%"/></td>
  </tr>
  <tr>
    <td><img src="docs/assets/box-plots.png" alt="Box plots" width="100%"/></td>
    <td><img src="docs/assets/pcoa.png" alt="PCOA" width="100%"/></td>
  </tr>
</table>

## ✨ 1. Key Features

- 📊 Interactive Dashboards of Demographic, Clinical and Microorganisms Data.

- 🧠 Information System based on a Multidimensional Model.

- 🧬 Flexible ETL Pipeline for Human Microbiota Datasets.

- 🔗 RESTful API for Data Queries and User Management.

- 💻 Reactive and Intuitive Web Application.

- 🧩 Modular and Extensible Software Architecture.

## 🤖 2. Main technologies

![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Plotly](https://img.shields.io/badge/Plotly-9D346C?style=for-the-badge&logo=plotly&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## 🗃️ 3. Repository Structure

This monorepo contains all components of the BiotaDash platform:

```text
Biotadash-Data-Project/
├── api/                  # RESTful API (backend)
├── docs/                 # Supporting documents and diagrams
├── web/                  # Web-based interface and dashboard (frontend)
└── docker-compose.yml    # Complete project deployment
└── README.md             # You are here
```

Each subproject includes its own README with installation and usage instructions.

## 🚀 4. Getting Started

### 📦 4.1. Get the Project

You can get the project in three ways:

#### a. Clone using Git 

Open a terminal (Linux/macOS/Windows) and run:

```bash
git clone https://github.com/sariswis/Biotadash-Data-Project.git
```
```bash
cd Biotadash-Data-Project
```

Then open the folder in your preferred IDE, such as Visual Studio Code, with:

```bash
code .
```

#### b. Using only Visual Studio Code (Recommended IDE)

Open the Command Palette, search for `Git: Clone` and enter the repository URL.

#### c. Using a Compressed file

Download and extract the `.zip` file from GitHub. Then, open the extracted folder in your IDE or terminal of choice.

### ⚙️ 4.2. Running the Subprojects

This monorepo contains two main components. You wll need two terminal windows or tabs to run both.

#### a. Backend (API)

**1.** Open a terminal.

**2**. Navigate to the backend folder:

```bash
cd api
```

**3**. Follow the setup and run instructions in the `api/README.md`.

#### b. Frontend (Web application)

**1.** Open a second terminal (do not close the first one).

**2**. Navigate to the frontend folder:

```bash
cd web
```

**3**. Follow the setup and run instructions in the `web/README.md`.

## 🐋 5. Deployment

### 🚩 5.1. Start composed deployment

You can deploy the whole project (frontend application, backend application, relational database and an automatic population service) with the following command:
 
```bash
docker-compose up
```

> 💡 **Note:** The initial population or database restoration takes between 3 and 4 minutes. To verify that this process completed successfully, check the backend logs for the message: `Database populated successfully`.

#### Useful variations

**In detached mode (background execution):** Frees up your terminal.

```bash
docker-compose up -d
```

**Rebuild images:** If you have made changes to the Dockerfile or docker-compose.yml, you can force a rebuild.

```bash
docker-compose up --build
```

### 🧹 5.2. Clean deployment

You can tear down all services defined in your `docker-compose.yml` using:

```bash
docker-compose down
```

This stops and removes all containers and networks created by Docker Compose, but keeps volumes and images intact (e.g., your database data remains untouched).

#### Useful variations

**Remove volumes as well:** Deletes persistent data like databases or mounted files stored in volumes.

```bash
docker-compose down -v
```

**Remove volumes and images:** Cleans up everything — containers, volumes, and all images used by the services. Use it with caution.

```bash
docker-compose down -v --rmi all
```

## ©️ 6. Credits

This project was carried out at the University of the Andes, Colombia, as part of the undergraduate degree in Systems and Computing Engineering. 

**Author:**

Sara Sofía Cárdenas Rodríguez - [sariswis](https://github.com/sariswis) - ss.cardenas@uniandes.edu.co 

**Assistant:**

Juan Pablo Reyes Gómez - [juanpabloreyesg](https://github.com/juanpabloreyesg) - jp.reyes39@uniandes.edu.co
