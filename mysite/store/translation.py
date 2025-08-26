from modeltranslation.translator import translator, TranslationOptions
from .models import Course, Lesson, Assignment, Exam, Certificate, Review


class CourseTranslationOptions(TranslationOptions):
    fields = ('course_name', 'description',)


class LessonTranslationOptions(TranslationOptions):
    fields = ('title', 'content',)


class AssignmentTranslationOptions(TranslationOptions):
    fields = ('title', 'description',)


class ExamTranslationOptions(TranslationOptions):
    fields = ('title',)


class CertificateTranslationOptions(TranslationOptions):
    fields = ('certificate_url',)


class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)


translator.register(Course, CourseTranslationOptions)
translator.register(Lesson, LessonTranslationOptions)
translator.register(Assignment, AssignmentTranslationOptions)
translator.register(Exam, ExamTranslationOptions)
translator.register(Certificate, CertificateTranslationOptions)
translator.register(Review, ReviewTranslationOptions)
