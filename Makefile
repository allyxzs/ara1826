.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1826 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1826 demo
grafico:
	./bin/ara1826 grafico assets/grafico.svg
serve:
	./bin/ara1826 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1826 grafico /tmp/ara1826-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1826-grafico-check.svg
	./bin/ara1826 demo > /dev/null
	./bin/ara1826 plan exemplo/acessos.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
