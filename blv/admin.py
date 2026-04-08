from django.contrib import admin
from django.contrib.admin import AdminSite
from blv.models import Location, Material, Sheet
from django_admin_listfilter_dropdown.filters import DropdownFilter, RelatedDropdownFilter
from django.utils.translation import gettext_lazy as _
from reversion.admin import VersionAdmin

# register models for standard admin page: - replaced with decorators on VersionAdmin
#admin.site.register(Location)
#admin.site.register(Material)
#admin.site.register(Sheet)

@admin.register(Location)
class MyLocationAdmin(VersionAdmin):
    pass

@admin.register(Material)
class MyMaterialAdmin(VersionAdmin):
    pass

@admin.register(Sheet)
class MySheetAdmin(VersionAdmin):
    pass

# ##################
# customized admin #
# ##################

# for some reasons decorators like above don't work here but that is probably my fault
# created_by and created_dt not used anymore cuz we have django-reversion - YAY!

class LocationAdmin(VersionAdmin):
    list_filter = ('parent',)
    list_display = ('name', 'parent', 'comment', )
    # exclude = ('created_by', 'created_dt',)

    def save_model(self, request, obj, form, change):
        # obj.created_by = request.user
        super().save_model(request, obj, form, change)
        
    def changeform_view(self, request, object_id=None, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['show_save_and_continue'] = False
        return super().changeform_view(request, object_id, form_url, extra_context)


class MaterialAdmin(VersionAdmin):
    list_filter = ('parent', )
    list_display = ('name', 'parent', 'comment',)
    # exclude = ('created_by', 'created_dt', )

    def save_model(self, request, obj, form, change):
        #obj.created_by = request.user
        super().save_model(request, obj, form, change)
        
    def changeform_view(self, request, object_id=None, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['show_save_and_continue'] = False
        return super().changeform_view(request, object_id, form_url, extra_context)

    
class SizeXFilter(admin.SimpleListFilter):
    title = _('sheet length')
    parameter_name = 'size_x'

    def lookups(self, request, model_admin):
        return (
            ('500', _(' >= 500 mm')),
            ('1000', _(' >= 1000 mm')),
            ('1500', _(' >= 1500 mm')),
            ('2000', _(' >= 2000 mm')),
            ('2500', _(' >= 2500 mm')),
            ('3000', _(' >= 3000 mm')),
         )

    def queryset(self, request, queryset):
        if self.value():
            try:
                return queryset.filter(size_x__gte=int(self.value()))
            except Exception as e:
                print(e)
        return queryset

    
class SizeYFilter(admin.SimpleListFilter):
    title = _('sheet_width')
    parameter_name = 'size_y'

    def lookups(self, request, model_admin):
        return (
            ('500', _(' >= 500 mm')),
            ('1000', _(' >= 1000 mm')),
            ('1500', _(' >= 1500 mm')),
            ('2000', _(' >= 2000 mm')),
            ('2500', _(' >= 2500 mm')),
            ('3000', _(' >= 3000 mm')),
         )

    def queryset(self, request, queryset):
        if self.value():
            try:
                return queryset.filter(size_y__gte=int(self.value()))
            except Exception as e:
                print(e)
        return queryset


class SheetAdmin(VersionAdmin): 
##    change_list_template = 'sheet_admin_change_list.html'
    list_filter = (
        ('material', RelatedDropdownFilter),
        ('thickness', DropdownFilter),
        ('location', RelatedDropdownFilter),
        SizeXFilter, 
        SizeYFilter,
    )
    list_display =('material', 'location', 'thickness', 'size_x', 'size_y', 'count', 'comment', 'pic_list_tag',) # replaced pic with pic_list_tag
    # list_editable = ('size_x', )
    
    # exclude = ('created_by', 'created_dt', )

    fields =('location',
             'material',
             'comment',
             'platno',
             'count',
             'size_x',
             'size_y',
             'thickness',
             'pic_img_tag',
             'pic',)
    readonly_fields = ('pic_img_tag',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.list_max_show_all = 500
        
    
    def changelist_view(self, request, extra_context=None):
        printurl = request.path[0:request.path.find('/Verwaltung')] + '/print'
        #'https://intranet/apps/de-at/blv/print/'
        try:
            printurl += '/material/%d' % (int(request.GET.get('material__id__exact')))
        except:
            printurl += '/material/0'
        try:
            printurl += '/thickness/%d' % (int(float(request.GET.get('thickness'))*100))
        except:
            printurl += '/thickness/0'
        try:
            printurl += '/location/%d' % (int(request.GET.get('location__id__exact')))
        except:
            printurl += '/location/0'
        try:
            printurl += '/size_x/%d' % (int(request.GET.get('size_x')))
        except:
            printurl += '/size_x/0'
        try:
            printurl += '/size_y/%d' % (int(request.GET.get('size_y')))
        except:
            printurl += '/size_y/0'
        return super().changelist_view(request, {'printableViewUrl': printurl})
    
    def save_model(self, request, obj, form, change):
        # obj.created_by = request.user
        super().save_model(request, obj, form, change)

    # https://stackoverflow.com/questions/8265328/readonly-models-in-django-admin-interface

    def changeform_view(self, request, object_id=None, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['show_save_and_continue'] = False
        return super().changeform_view(request, object_id, form_url, extra_context)
    
    class Media:
        css = {
            'all': ('sheet_styles.css', )
        }
        # 3js = ()

class MyAdminSite(AdminSite):
    site_header = _('Blechlagerverwaltung')
    site_title = _('Blechlagerverwaltung')
    index_title = _('Blechlagerverwaltung')

admin_site=MyAdminSite(name='Verwaltung')
admin_site.register(Location, LocationAdmin)
admin_site.register(Material, MaterialAdmin)
admin_site.register(Sheet, SheetAdmin)
