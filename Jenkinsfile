
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\user\\AppData\\Local\\Programs\\Python\\Python313\\python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/ankitha404/flask-todo-project.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Code Quality') {
            steps {
                bat '"%PYTHON%" -m flake8 app.py test_app.py'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat '"C:\\Users\\user\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe" build -t flask-todo-app:%BUILD_NUMBER% .'
            }
        }

        stage('Health Check') {
            steps {
                bat 'curl -f http://localhost:5001/health'
                bat 'curl -f http://localhost:5002/health'
            }
        }
    }

    post {
        success {
            slackSend(
                message: "SUCCESS: Flask To-Do Pipeline completed successfully! Build #${BUILD_NUMBER}",
                color: 'good'
            )
        }

        failure {
            slackSend(
                message: "FAILURE: Flask To-Do Pipeline failed! Build #${BUILD_NUMBER}",
                color: 'danger'
            )
        }
    }
}
