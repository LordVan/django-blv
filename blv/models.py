from django.db import models
from django.conf import settings
from django.utils.translation import gettext as _
from django.utils.html import format_html


class Location(models.Model):
    name = models.CharField(max_length=256,
                            null=False,
                            unique=True,
                            verbose_name=_('name'))
    comment = models.TextField(null=False,
                               blank=True,
                               verbose_name=_('comment'))
    pic = models.ImageField(upload_to = 'location/',
                            null=True,
                            blank=True,
                            default=None, # default = 'location/no-location.jpg'
                            verbose_name=_('image'))
    parent = models.ForeignKey('self',
                               on_delete=models.PROTECT,
                               related_name='location_parent',
                               null=True,
                               blank=True,
                               default=None,
                               verbose_name=_('location parent'))
    ## not needed since now using  django-reversion
    # created_by = models.ForeignKey(settings.AUTH_USER_MODEL,
    #                                related_name='location_created_by',
    #                                on_delete=models.PROTECT,
    #                                verbose_name=_('created by'))
    # created_dt = models.DateTimeField(auto_now_add=True,
    #                                   null=False,
    #                                   verbose_name=_('created date & time'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('location')
        verbose_name_plural = _('locations')
        ordering = ('name', )
        #ordering = ('parent.name', 'name',) #causes infinite loop error


class Material(models.Model):
    name = models.CharField(max_length=256,
                            null=False,
                            unique=True,
                            verbose_name=_('name'))
    comment = models.TextField(null=False,
                               blank=True,
                               verbose_name=_('comment'))
    pic = models.ImageField(upload_to='material/',
                            null=True,
                            blank=True,
                            default=None,
                            verbose_name=_('image'))
    parent = models.ForeignKey('self',
                               on_delete=models.PROTECT,
                               related_name='material_parent',
                               blank=True,
                               null=True,
                               default=None,
                               verbose_name=_('material parent'))
    ## not needed since now using  django-reversion
    # created_by = models.ForeignKey(settings.AUTH_USER_MODEL,
    #                                related_name='material_created_by',
    #                                on_delete=models.PROTECT,
    #                                verbose_name=_('created date & time'))
    # created_dt = models.DateTimeField(auto_now_add=True,
    #                                   null=False,
    #                                   verbose_name=_('created by'))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('material')
        verbose_name_plural = _('Materials')
        ordering = ('name', ) # ('parent', 'name',) causes infinite loop error


class Sheet(models.Model):
    '''
    All sizes in mm
    '''
    location = models.ForeignKey(Location,
                                 on_delete=models.PROTECT,
                                 related_name='sheet_location',
                                 verbose_name=_('location'))
    material = models.ForeignKey(Material,
                                 on_delete=models.PROTECT,
                                 related_name='sheet_material',
                                 verbose_name=_('material'))
    comment = models.TextField(null=False,
                               blank=True,
                               verbose_name=_('comment'))
    platno = models.CharField(max_length=64,
                              null=False,
                              unique=False,
                              blank=True,
                              default='',
                              verbose_name=_('plat number'))
                                         
    count = models.PositiveSmallIntegerField(null=False,
                                             default=1,
                                             verbose_name=_('number of sheets'))
    size_x = models.PositiveIntegerField(null=False,
                                         verbose_name=_('sheet length'),
                                         help_text=_('brush direction')) 
    size_y = models.PositiveIntegerField(null=False,
                                         verbose_name=_('sheet width'))
    thickness = models.DecimalField(null=False,
                                    decimal_places=2,
                                    max_digits=5,
                                    verbose_name=_('sheet thickness')) # xx.xx + 1 spare just in case
    pic = models.ImageField(upload_to='sheet/',
                            null=True,
                            blank=True,
                            default=None,
                            verbose_name=_('image'))

    def pic_img_tag(self):
        if self.pic:
            return format_html('<img src="%s" />' % (self.pic.url))
        else:
            return ''
    pic_img_tag.short_description = _('image')
    
    def pic_list_tag(self):
        if self.pic:
        #    return 'Bild vorhanden'
            return format_html('<a href="%s" target="_blank">Foto in neuem Fenster öffnen</a>' % (self.pic.url))
        else:
            return ''
    pic_list_tag.short_description = _('image')
        
    ## not needed since now using  django-reversion
    # created_dt = models.DateTimeField(auto_now_add=True,
    #                                   null=False,
    #                                   verbose_name=_('created date & time'))
    # created_by = models.ForeignKey(settings.AUTH_USER_MODEL,
    #                                related_name='sheet_created_by',
    #                                on_delete=models.PROTECT,
    #                                verbose_name=_('created by'))
    
    def __str__(self):
        ret = '%d Stück %s %0.2f mm %dx%d -- %s' % (self.count,
                                              self.material.name,
                                              self.thickness,
                                              self.size_x,
                                              self.size_y,
                                              self.location.name)
        return ret

    class Meta:
        verbose_name = _('metal sheet')
        verbose_name_plural = _('metal sheets')
        ordering = ('material', 'thickness', 'size_x', 'size_y', 'count', 'location', )
