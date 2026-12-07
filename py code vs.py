python-cicd/
├── app.py
├── test_app.py
├── requirements.txt
└── .gitlab-ci.yml

def welcome():
    return "Welcome to Python CI/CD Pipeline!"

def add(a, b):
    return a + b

if __name__ == "__main__":
    print(welcome())
    print("Addition:", add(10, 20))

from app import welcome, add

def test_welcome():
    assert welcome() == "Welcome to Python CI/CD Pipeline!"

def test_add():
    assert add(10, 20) == 30

def test_add_zero():
    assert add(5, 0) == 5
pytest

stages:
  - install
  - test
  - build
  - deploy

# Stage 1: Install
install_job:
  stage: install
  image: python:3.12
  script:
    - python --version
    - pip install -r requirements.txt

# Stage 2: Test
test_job:
  stage: test
  image: python:3.12
  script:
    - pip install -r requirements.txt
    - pytest -v

# Stage 3: Build
build_job:
  stage: build
  image: python:3.12
  script:
    - mkdir -p dist
    - cp app.py dist/
    - echo "Build completed"
  artifacts:
    paths:
      - dist/

# Stage 4: Deploy
deploy_job:
  stage: deploy
  image: python:3.12
  script:
    - echo "Deployment preparation completed"
    - ls dist/
  dependencies:
    - build_job
  only:
    - main
