from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import UserProfile

User = get_user_model()

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['career_goal', 'preferences']

class UserSerializer(serializers.ModelSerializer):
    profile = UserProfileSerializer(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'nickname', 'role', 'is_staff', 'profile']

class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    career_goal = serializers.ChoiceField(choices=UserProfile.CAREER_GOAL_CHOICES, required=False)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'nickname', 'role', 'career_goal']

    def create(self, validated_data):
        career_goal = validated_data.pop('career_goal', 'JOB_SEEKER')
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            nickname=validated_data.get('nickname', ''),
            role=validated_data.get('role', 'STUDENT')
        )
        UserProfile.objects.create(user=user, career_goal=career_goal)
        return user
