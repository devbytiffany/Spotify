from django.contrib.auth.appsword_validation import validate_password
from rest_framework import serializers
from .models import User, Follow

class UseSerializer(serializers.ModelSerializer):
    follower_count = serializers.SerializerMethodField()
    following_count = serializers.SerializerMethodField()

    class Meta:
        model =User
        fields =[
            "id", "username","email", "display_name", "avatar", "bio","is_admin_curator","follower_count","following_count","date_jioned",
        ]
        read_only_fields=["id", "is_admin_curator", "date_joined"]

    def get_follower_count(self, obj):
        return obj.followers.count()
    
    def get_following_count(self, obj):
        return obj.following.count()
    
class RegisterSerializer(serializers.ModelSerializer):
    password =serializers.CharFiels(write_only=True, validators=[validate_password])

    class Meta:
        models =User
        fields =["id", "username", "email", "password", "display_name"]

    def create(self, validate_data):
        user =User.objects.create_user(
            username=validate_data["username"],
            email=validate_data.get("email", ""),
            password=validate_data["password"],
            display_name=validate_data.get("display_name", validate_data["username"]),
        )
        return user
    
class FollowerSerializer(serializers.ModelSerializer):
    class Meta:
        model :Follow
        fields = ["id", "follower", "following", "created_at"]
        read_only_fields=["id", "follower", "created_at"]