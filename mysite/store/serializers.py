from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import User, Course, Lesson, Assignment, Exam, Certificate, Review


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'full_name', 'role', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'id': instance.id,
                'username': instance.username,
                'email': instance.email,
                'full_name': instance.full_name,
                'role': instance.role,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверный логин или пароль")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'id': instance.id,
                'username': instance.username,
                'email': instance.email,
                'full_name': instance.full_name,
                'role': instance.role,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class CategorySerializer(serializers.Serializer):
    category_name = serializers.CharField()


# class CourseSerializer(serializers.ModelSerializer):
#     category = CategorySerializer()
#     created_by = serializers.StringRelatedField()
#
#     class Meta:
#         model = Course
#         fields = ['id', 'course_name', 'description', 'category', 'level', 'price', 'created_by', 'created_at', 'updated_at']

class CourseListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ('id', 'course_name', 'category', 'level', 'price', 'created_by')


class CourseDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = Course
        fields = ('id', 'course_name', 'description', 'category', 'level', 'price',
                  'video', 'created_by')

class LessonSerializer(serializers.ModelSerializer):
    course = serializers.PrimaryKeyRelatedField(source='course_lesson', read_only=True)

    class Meta:
        model = Lesson
        fields = ['id', 'title', 'video_url', 'content', 'course']


class AssignmentSerializer(serializers.ModelSerializer):
    lesson = serializers.PrimaryKeyRelatedField(read_only=True)
    submitted_by = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    class Meta:
        model = Assignment
        fields = ['id', 'title', 'description', 'level', 'due_date', 'lesson', 'type', 'submitted_by']


class ExamSerializer(serializers.ModelSerializer):
    course = serializers.PrimaryKeyRelatedField(read_only=True)
    questions = serializers.JSONField()

    class Meta:
        model = Exam
        fields = ['id', 'title', 'course', 'questions', 'passing_score']


class CertificateSerializer(serializers.ModelSerializer):
    student = serializers.PrimaryKeyRelatedField(read_only=True)
    course = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Certificate
        fields = ['id', 'student', 'course', 'issued_at', 'certificate_url']


class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)
    course = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'user', 'course', 'rating', 'comment']
