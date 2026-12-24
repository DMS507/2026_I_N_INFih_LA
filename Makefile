
PYTHON ?= python
DOCKERHUB_USER ?= dorian64852
IMAGE_NAME ?= hello-world-app
IMAGE_TAG ?= latest

IMAGE = $(DOCKERHUB_USER)/$(IMAGE_NAME):$(IMAGE_TAG)

.PHONY: deps lint run test docker_build docker_run docker_push test_smoke

deps:
	$(PYTHON) -m pip install -r requirements.txt
	$(PYTHON) -m pip install -r test_requirements.txt

lint:
	flake8 hello_world test

run:
	$(PYTHON) main.py

test:
	$(PYTHON) -m pytest -q test/

test_smoke:
	curl --fail 127.0.0.1:5000

docker_build:
	docker build -t $(IMAGE) .

docker_run:
	docker run --rm -p 5000:5000 $(IMAGE)

docker_push:
	docker push $(IMAGE)
