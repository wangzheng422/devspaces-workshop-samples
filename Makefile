SHELL := /bin/bash
.PHONY: doctor plan install verify setup lab status cleanup publish-tools grant site test check
doctor plan install verify setup lab status cleanup publish-tools grant:
	@python3 environment/workshop.py $@ --lab "$(LAB)" --project "$(PROJECT)" --workspace "$(WORKSPACE)"
site:
	@python3 website/build.py
test check:
	@python3 tests/channel.py
	@python3 tests/inputs.py
	@python3 tests/images.py
	@python3 tests/candidate.py
	@python3 tests/examples.py
	@python3 tests/learner.py
	@python3 tests/catalog.py
	@python3 tests/installer.py
	@python3 tests/check.py
