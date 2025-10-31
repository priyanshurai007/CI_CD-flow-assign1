pipeline {
  agent any
  tools { python 'python3.8' }
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Install') {
      steps { sh 'python -m pip install --upgrade pip && pip install -r requirements.txt' }
    }
    stage('Test') {
      steps { sh 'pytest --maxfail=1 --disable-warnings -q --cov=app --cov-report=xml:coverage.xml' }
      post {
        always { junit 'pytest.xml' } // if you generate it
      }
    }
    stage('Mutation Testing') {
      steps { sh 'python -m mutpy --target app.math_utils --unit-test tests.test_math_utils -m --report-html mutpy-report' }
    }
  }
  post {
    always {
      archiveArtifacts artifacts: 'coverage.xml', fingerprint: true
      archiveArtifacts artifacts: 'mutpy-report/**', fingerprint: true
    }
  }
}
