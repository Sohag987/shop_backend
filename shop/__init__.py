import pymysql
from .celery import app as celery_app 

pymysql.install_as_MySQLdb()
__app__ =("celery_app",)  