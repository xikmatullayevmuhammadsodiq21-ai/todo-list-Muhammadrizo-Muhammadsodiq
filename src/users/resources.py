from import_export import resources
from .models import User

class UserResource(resources.ModelResource):
    class Meta:
        model = User
        fields = ('id', 'name', 'date_created') 
        import_id_fields = ('id',) 
