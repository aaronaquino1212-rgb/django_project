from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_safe

from .forms import TeacherForm
from .models import Teacher


@require_safe
def teacher_list(request):
    retrieve_teachers = Teacher.objects.order_by('first_name', 'last_name', 'pk')

    return render(request, 'teachers/teacher_list.html', {'teachers': retrieve_teachers})


@require_safe
def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    return render(request, 'teachers/teacher_detail.html', {'teacher': teacher})


@require_http_methods(['GET', 'POST'])
def teacher_create(request):
    form = TeacherForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Teacher created successfully.')
        return redirect('teacher_list')
    return render(request, 'teachers/teacher_form.html', {'form': form, 'title': 'Add teacher'})


@require_http_methods(['GET', 'POST'])
def teacher_update(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST if request.method == 'POST' else None, instance=teacher)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Teacher updated successfully.')
        return redirect('teacher_list')
    return render(request, 'teachers/teacher_form.html', {'form': form, 'title': 'Edit teacher'})


@require_http_methods(['GET', 'POST'])
def teacher_delete(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        messages.success(request, 'Teacher deleted successfully.')
        return redirect('teacher_list')
    return render(request, 'teachers/teacher_confirm_delete.html', {'teacher': teacher})

