test:
	@PYTHONPATH=$(shell pwd) pytest tests/

script:
	@python scripts/get_package_stack.py $(width) $(height) $(length) $(mass)