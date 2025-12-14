run:
	uv run manage.py runserver 5555

seed:
	uv run manage.py loaddata --format=yaml ./activities/seed.yaml

shell:
	uv run manage.py shell

makemig:
	uv run manage.py makemigrations

mig:
	uv run manage.py migrate
check:
	uv run manage.py check
