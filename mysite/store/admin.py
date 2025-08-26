from django.contrib import admin
from modeltranslation.admin import TranslationAdmin, TabbedTranslationAdmin
from .models import User, Course, Lesson, Assignment, Exam, Certificate, Review


class ExamInline(admin.TabularInline):
    model = Exam
    extra = 1


@admin.register(Course)
class CourseAdmin(TranslationAdmin):
    inlines = [ExamInline]
    list_display = ('course_name', 'category', 'level', 'price', 'created_by', 'created_at')
    list_filter = ('category', 'level', 'created_at')
    search_fields = ('course_name', 'description', 'created_by__full_name')

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Lesson)
class LessonAdmin(TranslationAdmin):
    list_display = ('title', 'course_name')

    def course_name(self, obj):
        return obj.course.course_name

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


admin.site.register(User)
admin.site.register(Assignment)
admin.site.register(Exam)
admin.site.register(Certificate)
admin.site.register(Review)
