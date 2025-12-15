pipeline {
    agent any // Виконувати на будь-якому доступному Jenkins-агентові

    environment {
        // Змінні для Docker Hub
        DOCKER_IMAGE = 'anastasees/fibonacci-calculator' // Ім'я образу на Docker Hub
        DOCKER_CREDENTIALS = credentials('docker-hub-credentials') // ID, що вказаний у Jenkins Credentials
    }

    stages {
        stage('Checkout Code') {
            steps {
                // Клонування репозиторію
                git branch: 'main', url: 'https://github.com/anastasees/fibonachi.git'
                // Зверніть увагу: якщо ви використовуєте Jenkinsfile з вашого репозиторію (SCM), 
                // цей крок не потрібен, Jenkins зробить це автоматично.
            }
        }

        stage('Test') {
            steps {
                echo 'Running Unit Tests...'
                // Припускаємо, що Python встановлено на агентові Jenkins
                sh 'python -m unittest test_fibonacci.py'
            }
        }

        stage('Build and Push Docker Image') {
            steps {
                echo 'Building Docker image...'
                
                // 1. Вхід у Docker Hub
                sh "echo ${DOCKER_CREDENTIALS_PSW} | docker login -u ${DOCKER_CREDENTIALS_USR} --password-stdin"
                
                // 2. Збірка образу
                script {
                    def image_tag = "${env.DOCKER_IMAGE}:${env.BUILD_NUMBER}"
                    // Збірка образу, використовуючи Dockerfile у корені проекту
                    sh "docker build -t ${image_tag} ."
                    
                    // 3. Розміщення (Push) образу на Docker Hub
                    sh "docker push ${image_tag}"
                    
                    // Додавання тегу 'latest'
                    sh "docker tag ${image_tag} ${env.DOCKER_IMAGE}:latest"
                    sh "docker push ${env.DOCKER_IMAGE}:latest"
                }
                
                // 4. Вихід з Docker Hub (безпека)
                sh 'docker logout'
            }
        }
    }

    post {
        // Виконання після всіх етапів
        success {
            echo 'Pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Check logs for details.'
        }
    }
}