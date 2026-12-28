from rest_framework import serializers

from courses.models import Course, Lesson
from courses.validators import YouTubeLinkValidator


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = "__all__"
        extra_kwargs = {"owner": {"read_only": True}}
        validators = [
            YouTubeLinkValidator(field="video_url"),
            YouTubeLinkValidator(field="descriptions"),
        ]


class CourseSerializer(serializers.ModelSerializer):
    lessons_count = serializers.SerializerMethodField()
    course_lessons = LessonSerializer(many=True, source="lessons", read_only=True)

    def get_lessons_count(self, obj):
        return obj.lessons.count()

    class Meta:
        model = Course
        fields = "__all__"
        extra_kwargs = {"owner": {"read_only": True}}
        validators = [YouTubeLinkValidator(field="descriptions")]
