from django.contrib import admin
from .models import Category, Teacher, Course, Enrollment

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    search_fields = ['name']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'email']
    search_fields = ['name', 'email']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'teacher', 'start_date', 'end_date', 'max_students']
    list_filter = ['category', 'teacher', 'start_date']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['user_name', 'user_email', 'course', 'status', 'created_at']
    list_filter = ['status', 'course', 'created_at']
    search_fields = ['user_name', 'user_email', 'course__title']
    list_editable = ['status']