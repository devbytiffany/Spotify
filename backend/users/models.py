from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    display_name =models.CharField(max_length=150, blank=True)
    avatar = models.ImageField(upload_to="avatars/", blank =True, null=True)
    bio = models.CharField(max_length=280, blank =True)
    is_admin_curator =models.BooleanField(
        default=False,
        help_text="Can feature playlists / curate homepage content from the admin dashboard.",
    )

    def __str__(self):
        return self.username
    
class Follow(models.Model):
    follower = models.ForeignKey(User, related_name="following", on_delete=models.CASCADE)
    following = models.ForeignKey(User, related_name="followers", on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints =[
            models.UniqueConstraint(fields=["follower", "following"], name = "unique_follow"),
        ]

    def __str__(self):
        return f"{self.follower} -> {self.following}"