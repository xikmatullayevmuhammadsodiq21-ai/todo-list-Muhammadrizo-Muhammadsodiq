from import_export import resources
from .models import Todo

class TodoResource(resources.ModelResource):
    class Meta:
        model = Todo
     
        fields = ('id', 'name', 'date_created') 
    
        import_id_fields = ('id',) 
