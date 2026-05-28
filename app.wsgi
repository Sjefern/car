import sys
import site
import os

site.addsitedir('/var/www/car/env/lib/python3.13/site-packages')

sys.path.insert(0, '/var/www/car')

os.chdir('/var/www/car')

os.environ['VIRTUAL_ENV'] = '/var/www/car/env'
os.environ['PATH'] = '/var/www/car/env/bin:' + os.environ['PATH']

from app import app as application