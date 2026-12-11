
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {
  host = "unix:///var/run/docker.sock"
}

# Use the existing StudyFlow Docker image
resource "docker_image" "student_task_manager" {
  name = "student-task-manager-student-task-manager:latest"

  keep_locally = true
}

# Create a container managed by Terraform
resource "docker_container" "student_task_app" {
  name  = "studyflow-terraform"
  image = docker_image.student_task_manager.image_id

  ports {
    internal = 5000
    external = 5001
  }

  restart = "unless-stopped"
}
