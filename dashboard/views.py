from django.shortcuts import render
from tasks.models import Task
from inventory.models import Asset
from django.db.models import Sum

def index(request):
    total_tasks = Task.objects.count()
    pending_tasks = Task.objects.exclude(status='DONE').count()
    active_tasks = Task.objects.exclude(status='DONE').order_index = Task.objects.exclude(status='DONE')[:5]
    
    # Let's clean up active_tasks selection
    active_tasks = Task.objects.exclude(status='DONE')[:5]
    
    total_assets = Asset.objects.count()
    total_value = Asset.objects.aggregate(Sum('value'))['value__sum'] or 0.00
    recent_assets = Asset.objects.all()[:5]

    # Quick task completion rate
    completed_tasks = Task.objects.filter(status='DONE').count()
    task_completion_rate = 0
    if total_tasks > 0:
        task_completion_rate = int((completed_tasks / total_tasks) * 100)

    context = {
        'total_tasks': total_tasks,
        'pending_tasks': pending_tasks,
        'active_tasks': active_tasks,
        'total_assets': total_assets,
        'total_value': total_value,
        'recent_assets': recent_assets,
        'task_completion_rate': task_completion_rate,
    }
    return render(request, 'dashboard/index.html', context)
