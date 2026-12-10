!#/bin/bash

for test in tests/*; do
	python3 -m unittest "$test"
done 

