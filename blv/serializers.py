from rest_framework import serializers
from blv.models import Location, Material, Sheet

class LocationSerializer(serializers.HyperlinkedModelSerializer):
     # sheets_location = serializers.HyperlinkedRelatedField(many=True,
     #                                                      read_only=True,
     #                                                      view_name='sheet-detail',
     #                                                      )

    class Meta:
        model = Location
        fields = ('url',
                  'id',
                  'name',
                  'comment',
                  'pic',
                  'parent',
                  # 'sheets_location',
                  )


class MaterialSerializer(serializers.HyperlinkedModelSerializer):
    # sheets_material = serializers.HyperlinkedRelatedField(many=True,
    #                                                       read_only=True,
    #                                                       view_name='sheet-detail',
    #                                                       )

    class Meta:
        model = Material
        fields = ('url',
                  'id',
                  'name',
                  'comment',
                  'pic',
                  'parent',
                  )

class SheetSerializer(serializers.HyperlinkedModelSerializer):

    class Meta:
        model = Sheet
        fields = ('url',
                  'id',
                  'location',
                  'material',
                  'comment',
                  'thickness',
                  'size_x',
                  'size_y',
                  'count',
                  'platno',
                  'pic',
                  )
                  
