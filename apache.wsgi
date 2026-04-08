from __future__ import unicode_literals
import os, sys, site

site.addsitedir('/var/www/intranet/apps/myenv/lib64/python3.12/site-packages')
activate_this = os.path.expanduser('/var/www/intranet/apps/myenv/bin/activate_this.py')
exec(open(activate_this, 'r').read(), dict(__file__=activate_this))

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(PROJECT_ROOT, ".."))
settings_module = "%s.settings" % PROJECT_ROOT.split(os.sep)[-1]
os.environ["DJANGO_SETTINGS_MODULE"] = settings_module

TEST=False

if not TEST:
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
else:
    def application(environ, start_response):
        flog = open('/var/www/intranet/apps/wsgi_test.log', 'a')
        flog.write('\n===== NEW===== \n')
        flog.write('\n'.join(sys.path))
        flog.write('\n')
        try:
            from django.core.wsgi import get_wsgi_application
            flog.write('imported\n')
            application = get_wsgi_application()
        except Exception as e:
            flog.write("Can't import get_wsgi_application\n")
            flog.write(f'Exception: {e}')
            
        flog.write('\n====== THE END ==========\n')
#	flog.flush()
	# for k in os.environ:
	#     flog.write(f'{k}: {os.environ[k]}')
        status = '200 OK'
        output = b'Hello World'

        response_headers = [('Content-type', 'text/plain'),
                            ('Content-Length', str(len(output)))]
        start_response(status, response_headers)

        #    print >> sys.stderr, "Mezzanine WSGI log"

        return [output]
