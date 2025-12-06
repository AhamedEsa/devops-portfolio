terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

# 1. Pull the NGINX image (like a web server blueprint)
resource "docker_image" "nginx" {
  name         = "nginx:latest"
  keep_locally = false
}

# 2. Create a Container using that image
resource "docker_container" "nginx" {
  image = docker_image.nginx.image_id
  name  = "tutorial_server"
  
  # Map Port 80 inside to Port 8080 on your VM
  ports {
    internal = 80
    external = 8080
  }
}