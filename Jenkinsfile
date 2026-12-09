
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/ankitha404/flask-todo-project.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat 'py -m pip install -r requirements.txt'
            }
        }

        stage('Code Quality') {
            steps {
                bat 'py -m flake8 app.py test_app.py'
            }
        }

        stage('Run Tests') {
            steps {
                bat 'py -m pytest -v'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t flask-todo-app:%BUILD_NUMBER% .'
            }
        }
    }
}
