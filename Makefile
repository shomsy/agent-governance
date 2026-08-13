.PHONY: validate test rulebook-validate

validate: test

test:
	python3 -m unittest discover -s tests/rulebook -p 'test_*.py' -v
	python3 tooling/bin/validate_rulebook.py --root .

rulebook-validate:
	python3 tooling/bin/validate_rulebook.py --root .
