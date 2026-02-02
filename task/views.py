
from .forms import TaskForm
from django.contrib.auth.decorators import login_required


from django.contrib.auth.models import User
from django.shortcuts import render

def manager_view(request):
    team = request.session.get("team")

    if request.method == "POST":
        Task.objects.create(
            title=request.POST["title"],
            description=request.POST["description"],
            due_date=request.POST["due_date"],
            assigned_to_id=request.POST.get("assigned_to") or None,
            team=team  # ← הצוות מה-session
        )
        return redirect("task:manager")

    tasks = Task.objects.filter(team=team)

    return render(request, "task/manager.html", {
        "tasks": tasks,
        "team": team,
        "employees": User.objects.all()
    })


def employee_view(request):
    team = request.session.get("team")

    if not team:
        return redirect("accounts:choose_role")

    tasks = Task.objects.filter(team=team)

    return render(request, "task/employee.html", {
        "tasks": tasks,
        "team": team
    })



def task_add(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.status = 'חדש'
            task.team = request.POST.get('team')  # <-- שמירת הצוות
            task.save()
            return redirect('task:manager')

    else:
        form = TaskForm()
    return render(request, 'task/task_form.html', {'form': form})

# עריכה
@login_required
def task_edit(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task:manager')
    else:
        form = TaskForm(instance=task)
    return render(request, 'task/task_edit.html', {'form': form, 'task': task})
# מחיקה
@login_required
def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if task.assigned_to is None:
        task.delete()
    return redirect('task:manager')

# שיוך משימה לעצמי (עובד)
@login_required
def task_assign(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if task.assigned_to is None:
        task.assigned_to = request.user
        task.status = 'in_progress'
        task.save()
    return redirect('task:employee')

# עדכון סטטוס (עובד)
@login_required
def task_status_update(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if task.assigned_to == request.user:
        if request.method == 'POST':
            task.status = request.POST.get('status', task.status)
            task.save()
    return redirect('task:employee')


def assign_to_me(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == "POST" and not task.assigned_to:
        task.assigned_to = request.user
        task.status = "בתהליך"
        task.save()
    return redirect('task:employee')
from django.shortcuts import get_object_or_404, redirect
from .models import Task

def update_status(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == "POST" and task.assigned_to == request.user:
        new_status = request.POST.get("status")
        if new_status in ['חדש', 'בתהליך', 'הושלם']:
            task.status = new_status
            task.save()
    return redirect('task:employee')








# from django.shortcuts import render
# from .models import Task
# @login_required
# def employee_view(request):
#     # הבאת כל המשימות
#     tasks = Task.objects.all()
#
#     # בדיקה אם המשתמש בחר סינון בצוות דרך GET parameter
#     team_filter = request.GET.get('team')  # מקבל ?team=צוות א
#     if team_filter:
#         tasks = tasks.filter(team=team_filter)
#
#     # שולחים את המשימות ל־template
#     return render(request, 'task/employee.html', {'tasks': tasks})
#





