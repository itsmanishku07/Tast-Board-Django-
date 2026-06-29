from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum
from .models import Asset
from .forms import AssetForm

def asset_list(request):
    category_filter = request.GET.get('category', '')
    status_filter = request.GET.get('status', '')
    search_query = request.GET.get('search', '')

    assets = Asset.objects.all()

    if category_filter:
        assets = assets.filter(category=category_filter)
    if status_filter:
        assets = assets.filter(status=status_filter)
    if search_query:
        assets = assets.filter(name__icontains=search_query) | assets.filter(assigned_to__icontains=search_query)

    total_value = assets.aggregate(Sum('value'))['value__sum'] or 0.00
    asset_count = assets.count()
    
    context = {
        'assets': assets,
        'category_filter': category_filter,
        'status_filter': status_filter,
        'search_query': search_query,
        'total_value': total_value,
        'asset_count': asset_count,
    }
    return render(request, 'inventory/asset_list.html', context)

def asset_create(request):
    if request.method == 'POST':
        form = AssetForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Asset added successfully!')
            return redirect('inventory:list')
    else:
        form = AssetForm()
    return render(request, 'inventory/asset_form.html', {'form': form, 'title': 'Add New Asset'})

def asset_update(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    if request.method == 'POST':
        form = AssetForm(request.POST, instance=asset)
        if form.is_valid():
            form.save()
            messages.success(request, 'Asset details updated successfully!')
            return redirect('inventory:list')
    else:
        form = AssetForm(instance=asset)
    return render(request, 'inventory/asset_form.html', {'form': form, 'title': 'Update Asset Details'})

def asset_delete(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    if request.method == 'POST':
        asset.delete()
        messages.success(request, 'Asset deleted successfully!')
        return redirect('inventory:list')
    return render(request, 'inventory/asset_confirm_delete.html', {'asset': asset})
