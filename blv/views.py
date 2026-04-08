from django.http import HttpResponse
from django.shortcuts import render
from django.template import loader
from .models import *

#from api_views import *
# API views in api_views.py

def printableView(request, mid, thick, lid, size_x, size_y):
    tpl = loader.get_template('printableView.html')
    pt = 'Blechlagerverwaltung - '
    sheets = Sheet.objects.filter(count__gt=0)
    if mid > 0:
        sheets = sheets.filter(material = mid)
        pt += '%s' % (Material.objects.get(pk=mid).name)
    if thick > 0:
        sheets = sheets.filter(thickness = thick/100.0)
        pt += ' Blechstärke: %.02f' % (thick/100.0)
    if lid > 0:
        sheets = sheets.filter(location = lid)
        pt += ' Lagerort: %s' % (Location.objects.get(pk=lid).name)
    if size_x > 0:
        sheets = sheets.filter(size_x__gte=size_x)
        pt += ' Länge > %d' % (size_x)
    if size_y > 0:
        sheets = sheets.filter(size_y__gte=size_y)
        pt += ' Breite >= %d' % (size_y)
        
    context = {'title': pt,
               'sheets': sheets,
               'mats': Material.objects.all(),
               'locs': Location.objects.all(),
               'cur_thick': thick/100.0,
               'cur_mid': mid,
               'cur_lid': lid,
               'size_x': size_x,
               'size_y': size_y,
               'base_url': request.path[0:request.path.find('/print')], # sorta hack
        }
    return HttpResponse(tpl.render(context, request))

def batchSheetEntryView(request):
    tpl = loader.get_template('batch_SheetEntry.html')
    context = {
        'mats': Material.objects.all(),
        'locs': Location.objects.all(),
    }
    return HttpREsponse(tpl.render(context, request))
