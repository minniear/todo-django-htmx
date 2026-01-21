from django.shortcuts import render
from django.http import HttpRequest as HttpRequestBase
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods

from django_htmx.middleware import HtmxDetails
from django_htmx.http import trigger_client_event

from frontend.models import Todo

class HttpRequest(HttpRequestBase):
    htmx: HtmxDetails
    
@login_required
@require_http_methods(["GET"])
def index(request: HttpRequest):
    template = 'base.html'
    context = {}
    
    # title
    context['title'] = 'Django Todo App'
    
    if request.htmx:
        template = 'partials/_base.html'
        context['title'] = 'HTMX Todo App'
        
    todo_list = Todo.objects.filter(completed=False, deleted=False).order_by('-created_at')
    
    completed_todo_list = Todo.objects.filter(completed=True, deleted=False).order_by('-created_at')
    
    context['todo_list'] = todo_list
    context['completed_todo_list'] = completed_todo_list
    
    return render(request, template, context)
    
@login_required
@require_http_methods(["POST"])
def add_todo(request: HttpRequest):
    new_todo = request.POST.get('todo-title')
    Todo.objects.create(title=new_todo, created_by=request.user)
    # fetch non-completed todos that are not deleted True
    todo_list = Todo.objects.filter(completed=False, deleted=False).order_by('-created_at')
    completed_todo_list = Todo.objects.filter(completed=True, deleted=False).order_by('-created_at')
    response = render(request, 'partials/_todo.html', {'todo_list': todo_list, 'completed_todo_list': completed_todo_list})
    return response

@login_required
@require_http_methods(["DELETE"])
def delete_todo(request: HttpRequest, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.delete_todo()
    todo_list = Todo.objects.filter(completed=False, deleted=False).order_by('-created_at')
    completed_todo_list = Todo.objects.filter(completed=True, deleted=False).order_by('-created_at')

    response = render(request, 'partials/_todo.html', {'todo_list': todo_list, 'completed_todo_list': completed_todo_list})
    
    return response

@login_required
@require_http_methods(["PUT"])
def mark_complete(request: HttpRequest, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.mark_complete()
    todo_list = Todo.objects.filter(completed=False, deleted=False).order_by('-created_at')
    completed_todo_list = Todo.objects.filter(completed=True, deleted=False).order_by('-created_at')

    response = render(request, 'partials/_todo.html', {'todo_list': todo_list, 'completed_todo_list': completed_todo_list})
    
    return response

@login_required
@require_http_methods(["PUT"])
def mark_incomplete(request: HttpRequest, todo_id):
    todo = Todo.objects.get(id=todo_id)
    todo.mark_incomplete()
    todo_list = Todo.objects.filter(completed=False, deleted=False).order_by('-created_at')
    completed_todo_list = Todo.objects.filter(completed=True, deleted=False).order_by('-created_at')

    response = render(request, 'partials/_todo.html', {'todo_list': todo_list, 'completed_todo_list': completed_todo_list})
    
    return response
    