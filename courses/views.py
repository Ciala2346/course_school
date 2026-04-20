from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Course
from .forms import EnrollmentForm


def course_list(request):
    courses = Course.objects.select_related('category', 'teacher').all()
    return render(request, 'courses/course_list.html', {'courses': courses})


def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    enrollments_count = course.enrollments.count()

    if request.method == 'POST':
        form = EnrollmentForm(request.POST, course=course)
        if form.is_valid():
            enrollment = form.save(commit=False)
            enrollment.course = course
            enrollment.save()
            messages.success(request, f'Заявка на курс "{course.title}" успешно отправлена!')
            return redirect('course_detail', slug=course.slug)
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = EnrollmentForm(course=course)

    return render(request, 'courses/course_detail.html', {
        'course': course,
        'form': form,
        'enrollments_count': enrollments_count,
    })