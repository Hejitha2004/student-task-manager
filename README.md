# StudyFlow – Student Task Manager

A containerized student task management application built with Python Flask, SQLite, Docker, GitHub Actions and Terraform.

StudyFlow is a simple web application designed to help students organize academic tasks, manage deadlines, track priorities and monitor task completion. This project also demonstrates practical DevOps concepts, including containerization, automated testing, Continuous Integration (CI) and Infrastructure as Code (IaC).

## Project Overview

StudyFlow was developed to combine a functional web application with a practical DevOps workflow.

The application allows students to create, update, delete and manage academic tasks through a simple dashboard.

Beyond application development, the project demonstrates how to package an application into Docker containers, automate testing and image builds using GitHub Actions, and provision infrastructure using Terraform.

## Features

### Application Features
- Create new academic tasks.
- Update existing tasks.
- Delete tasks.
- Set task priorities: Low, Medium and High.
- Manage task statuses: Pending, In Progress and Completed.
- Add task descriptions and due dates.
- View task statistics through a dashboard.
- Store application data using SQLite.

### DevOps Features
- Docker-based application containerization.
- Docker Compose for application deployment.
- Persistent storage using Docker volumes.
- Git and GitHub for version control.
- GitHub Actions for automated CI.
- Pytest for application testing.
- Automated Docker image building.
- Terraform for local Docker infrastructure provisioning.

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, Flask |
| Database | SQLite |
| Frontend | HTML, CSS |
| Containerization | Docker |
| Container Management | Docker Compose |
| Version Control | Git, GitHub |
| CI Automation | GitHub Actions |
| Testing | Pytest |
| Infrastructure as Code | Terraform |
| Infrastructure Provider | Docker Provider |

## System Architecture

The project follows a simple application-to-DevOps workflow:

1. Develop the Student Task Manager using Flask and SQLite.
2. Package the application using a Dockerfile.
3. Build and run the application using Docker.
4. Use Docker Compose to manage the application and persistent storage.
5. Push source code to GitHub.
6. Trigger GitHub Actions to install dependencies, run tests and build the Docker image.
7. Use Terraform to provision and manage a local Docker container.

### Architecture Overview

```text
          Developer
              |
              v
       Python Flask App
              |
              v
          SQLite DB
              |
              v
          Dockerfile
              |
              v
        Docker Image
              |
              v
       Docker Compose
              |
              v
       Running Container
              |
              v
          GitHub
              |
              v
       GitHub Actions
              |
        +-----+------+
        |            |
        v            v
   Run Pytest    Build Docker
        |            |
        +-----+------+
              |
              v
          Terraform
              |
              v
       Docker Provider
              |
              v
   Terraform-managed
       Container
```

## Project Structure

```text
student-task-manager/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── app/
│   ├── static/
│   │   └── css/
│   ├── templates/
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
│
├── tests/
│   ├── __init__.py
│   └── test_app.py
│
├── terraform/
│   ├── .gitignore
│   ├── .terraform.lock.hcl
│   └── main.tf
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── pytest.ini
├── requirements.txt
└── run.py
```

## Installation and Setup

### Prerequisites

Install the following tools:

- Python 3.12
- pip
- Git
- Docker Engine
- Docker Compose
- Terraform (for the infrastructure provisioning section)

### 1. Clone the Repository

```bash
git clone https://github.com/Hejitha2004/student-task-manager.git

cd student-task-manager
```

### 2. Create a Python Virtual Environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python run.py
```

Open your browser:

```text
http://localhost:5000
```

## Docker Deployment

### 1. Build the Docker Image

```bash
sudo docker build -t student-task-manager:v1 .
```

### 2. Run the Docker Container

```bash
sudo docker run -d \
  --name student-task-app \
  -p 5000:5000 \
  student-task-manager:v1
```

Access the application:

```text
http://localhost:5000
```

### 3. View Running Containers

```bash
sudo docker ps
```

### 4. Stop the Container

```bash
sudo docker stop student-task-app
```

### 5. Remove the Container

```bash
sudo docker rm student-task-app
```

## Docker Compose

Docker Compose is used to manage the application container and persistent storage.

### Start the Application

```bash
sudo docker compose up -d --build
```

### View Running Services

```bash
sudo docker compose ps
```

### View Application Logs

```bash
sudo docker compose logs
```

### Stop the Application

```bash
sudo docker compose down
```

### Persistent Storage

The project uses a named Docker volume:

```yaml
volumes:
  - task_data:/app/instance
```

This stores the SQLite database outside the container's writable filesystem, allowing application data to persist when the container is recreated.

**Note:** Avoid `docker compose down -v` when you want to preserve the database volume.

## GitHub Actions – Continuous Integration

A GitHub Actions workflow is configured at:

```text
.github/workflows/ci.yml
```

The workflow is triggered by:

- Push events to the main branch.
- Pull requests targeting the main branch.

### CI Pipeline Steps

1. Check out the repository.
2. Set up Python 3.12.
3. Install project dependencies.
4. Install Pytest.
5. Execute automated tests.
6. Build the Docker image.

The pipeline helps identify application issues and verify that the Docker image can be built.

## Automated Testing

Pytest is used to test the Flask application.

The project includes five automated tests:

| Test | Purpose |
|---|---|
| Homepage test | Verify that the homepage loads |
| Add task test | Verify task creation |
| Validation test | Verify title validation |
| Update task test | Verify task status updates |
| Delete task test | Verify task deletion |

Run the tests locally:

```bash
pytest
```

The project successfully passed all five tests.

## Terraform – Infrastructure as Code

Terraform is used to provision and manage a local Docker container through the Docker provider.

Terraform configuration is located in:

```text
terraform/main.tf
```

### Infrastructure Resources

The configuration manages:

- Docker image: `student-task-manager-student-task-manager:latest`
- Docker container: `studyflow-terraform`
- Internal container port: `5000`
- External host port: `5001`

### Terraform Commands

Navigate to the Terraform directory:

```bash
cd terraform
```

Initialize Terraform:

```bash
terraform init
```

Validate the configuration:

```bash
terraform validate
```

Preview infrastructure changes:

```bash
terraform plan
```

Apply the configuration:

```bash
terraform apply
```

View managed resources:

```bash
terraform state list
```

Access the Terraform-managed application:

```text
http://localhost:5001
```

To remove the Terraform-managed infrastructure when it is no longer needed:

```bash
terraform destroy
```

**Important:** Terraform manages the separate `studyflow-terraform` container. The Docker Compose application on port 5000 is separate and is not removed by this Terraform configuration. The Docker image is configured with `keep_locally = true`.

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing a web application using Python Flask.
- Working with SQLite databases.
- Containerizing applications with Docker.
- Managing containers and persistent volumes using Docker Compose.
- Managing source code using Git and GitHub.
- Creating automated CI workflows using GitHub Actions.
- Writing and executing automated tests using Pytest.
- Provisioning local infrastructure using Terraform.
- Understanding Infrastructure as Code and CI automation.

## Future Improvements

Potential enhancements include:

- Add authentication and user accounts.
- Introduce a REST API.
- Improve application security and configuration management.
- Add automated deployment to a hosting environment.
- Extend the CI workflow with additional quality checks.

## Author

**Hejitha Dilnethu**

BSc (Hons) Information Technology  
Computer Systems and Network Engineering

GitHub: https://github.com/Hejitha2004

## Project Repository

https://github.com/Hejitha2004/student-task-manager

---

*StudyFlow – Organize Your Studies, Manage Your Tasks, and Stay Productive.*
