from django.db import models
from uuid import uuid4
from django.contrib.auth.models import User
from django.utils import timezone

# priority SLA mapping
PRIORITY_SLA = {
    0: 'Low',
    1: 'Medium',
    2: 'High',
    3: 'Critical',
}




class Todo(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    deleted = models.BooleanField(default=False)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='todos_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    info = models.TextField(null=True, blank=True)
    assigned_to = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='todos_assigned')
    assigned_at = models.DateTimeField(null=True, blank=True)
    due_date = models.DateTimeField(null=True, blank=True)
    priority = models.IntegerField(choices=[(k, v) for k, v in PRIORITY_SLA.items()], default=0)
    

    def assign_to(self, user: User):
        self.assigned_to = user
        self.assigned_at = timezone.now()
        self.save()
        
    def delete_todo(self):
        self.deleted = True
        self.deleted_at = timezone.now()
        self.save()
        
    def mark_complete(self):
        self.completed = True
        self.save()
    
    def mark_incomplete(self):
        self.completed = False
        self.save()
    
    def __str__(self):
        return self.title