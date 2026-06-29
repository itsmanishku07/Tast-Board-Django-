from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count, Sum
from tasks.models import Task
from inventory.models import Asset

def metrics_dashboard(request):
    # Provide simple server-side totals as well
    total_tasks = Task.objects.count()
    completed_tasks = Task.objects.filter(status='DONE').count()
    total_assets = Asset.objects.count()
    total_assets_value = Asset.objects.aggregate(Sum('value'))['value__sum'] or 0.00

    context = {
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'total_assets': total_assets,
        'total_assets_value': total_assets_value,
    }
    return render(request, 'metrics/dashboard.html', context)

def metrics_data(request):
    # Tasks statistics
    task_status_data = list(Task.objects.values('status').annotate(count=Count('id')))
    task_priority_data = list(Task.objects.values('priority').annotate(count=Count('id')))

    # Assets statistics
    asset_category_data = list(Asset.objects.values('category').annotate(
        count=Count('id'),
        total_value=Sum('value')
    ))
    asset_status_data = list(Asset.objects.values('status').annotate(count=Count('id')))

    # Convert totals to float to avoid JsonResponse Serialization errors on DecimalFields
    for category in asset_category_data:
        if category['total_value'] is not None:
            category['total_value'] = float(category['total_value'])
        else:
            category['total_value'] = 0.0

    return JsonResponse({
        'tasks': {
            'status': task_status_data,
            'priority': task_priority_data,
        },
        'assets': {
            'category': asset_category_data,
            'status': asset_status_data,
        }
    })
