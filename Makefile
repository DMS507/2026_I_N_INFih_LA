
PYTHON ?= python
DOCKERHUB_USER ?= twoj_login_dockerhub
IMAGE_NAME ?= hello-world-app
IMAGE_TAG ?= latest

IMAGE = $(DOCKERHUB_USER)/$(IMAGE_NAME):$(IMAGE_TAG)

.PHONY: deps lint run test docker_build docker_run docker_push

deps:
	$(PYTHON) -m pip install -r requirements.txt
	$(PYTHON) -m pip install -r test_requirements.txt

lint:
	flake8 hello_world test

run:
	$(PYTHON) main.py

test:
	$(PYTHON) -m pytest -q test/

docker_build:
	docker build -t $(IMAGE) .

docker_run:
	docker run --rm -p 5000:5000 $(IMAGE)

docker_push:
	docker push $(IMAGE)
