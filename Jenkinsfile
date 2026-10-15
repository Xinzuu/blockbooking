pipeline {
    agent any
    environment {
        PYTHONUNBUFFERED = '1'
        DJANGO_SETTINGS_MODULE = 'office_booking.settings'
        // Add a Jenkins Secret text credential with this ID.
        DJANGO_SECRET_KEY = credentials('django_secret_key')
    }
    stages {
        stage('Checkout') { steps { checkout scm } }
        stage('Install dependencies') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv
                    . .venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }
        stage('Django checks and tests') {
            steps {
                sh '''
                    . .venv/bin/activate
                    python manage.py check
                    python manage.py makemigrations --check --dry-run
                    python manage.py test
                '''
            }
        }
        stage('Collect static files') {
            steps { sh '''. .venv/bin/activate && python manage.py collectstatic --noinput''' }
        }
        stage('Build Docker image') {
            steps { sh 'docker build -t office-space-booking:${BUILD_NUMBER} .' }
        }
    }
    post {
        success { echo 'Build and validation completed successfully.' }
        failure { echo 'Pipeline failed. Review the stage logs.' }
        script {
            if (env.WORKSPACE) { cleanWs()}
        }
    }
}
