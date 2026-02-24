pipeline {
    agent any
    stages {
        stage('Setup') {
            steps {
                echo 'Installing Dependencies...'
                bat 'python -m pip install -r requirements.txt'
            }
        }
        stage('Building & Testing') {
            steps {
                echo 'Running Pipeline'
                bat 'python ml_pipeline.py'
            }
        }
    }
    post {
        success {
            echo 'Model Validation Success'
        }
        failure {
            echo 'Model Validation Fail'
        }
    }
}