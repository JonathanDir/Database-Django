from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Category, Course, Lesson, Enrollment, Progress, UserProfile


# INLINE LESSON DI COURSE
class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1


# COURSE ADMIN
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'instructor', 'category')
    search_fields = ('title',)
    list_filter = ('category',)
    inlines = [LessonInline]


# CATEGORY ADMIN
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'parent')
    search_fields = ('name',)


# ENROLLMENT ADMIN
@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'enrolled_at')
    search_fields = ('student__username', 'course__title')


# REGISTER OTHERS
admin.site.register(Progress)
admin.site.register(UserProfile)