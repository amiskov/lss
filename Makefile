run:
	uv run manage.py runserver 5555

# Production mode
prod:
	uv run uwsgi --ini uwsgi.ini --daemonize=./lss-uwsgi.log
stop:
	uv run uwsgi --stop ./lss-uwsgi.pid
# показать дерево запущенных uwsgi процессов: 1 мастер (управляет воркерами) и 2 воркера.
status:
	ps -ef | grep '[u]wsgi'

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
