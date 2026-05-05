.PHONY: install test compile demo scrape ask
install:
	python -m pip install -r requirements.txt
test:
	pytest
compile:
	python -m compileall app tests
demo:
	python -m app.cli serve-demo --host 127.0.0.1 --port 9000
scrape:
	python -m app.cli scrape --base-url http://127.0.0.1:9000 --output-dir output
ask:
	python -m app.cli ask --question "What are the risks in biometric attendance rollout?" --output-dir output
