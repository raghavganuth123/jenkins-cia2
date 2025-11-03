pipeline {
    agent any

    environment {
        PROJECT_ID = 'ci-cd-raghav'
        IMAGE_NAME = 'jenkins-cia2'
        IMAGE_TAG = 'latest'
        GCR_IMAGE = "gcr.io/${PROJECT_ID}/${IMAGE_NAME}:${IMAGE_TAG}"
    }

    stages {
        stage('Checkout Code') {
            steps {
                git branch: 'main', url: 'https://github.com/raghavganuth123/jenkins-cia2.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $GCR_IMAGE .'
            }
        }

        stage('Push to Google Container Registry') {
            steps {
                sh 'gcloud auth configure-docker --quiet'
                sh 'docker push $GCR_IMAGE'
            }
        }

        stage('Deploy to GCP VM') {
            steps {
                sh '''
                docker stop jenkins-cia2 || true
                docker rm jenkins-cia2 || true
                docker pull $GCR_IMAGE
                docker run -d -p 8080:8080 --name jenkins-cia2 $GCR_IMAGE
                '''
            }
        }
    }

    post {
        success {
            echo '✅ Deployment successful! Visit http://<YOUR_VM_EXTERNAL_IP>:8080'
        }
        failure {
            echo '❌ Deployment failed. Check logs.'
        }
    }
}
