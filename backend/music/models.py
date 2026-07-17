# backend/music/models.py
from django.db import models


class Artist(models.Model):
    jamendo_id = models.CharField(max_length=32, unique=True)
    name = models.CharField(max_length=255)
    image = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Album(models.Model):
    jamendo_id = models.CharField(max_length=32, unique=True)
    name = models.CharField(max_length=255)
    artist = models.ForeignKey(Artist, related_name="albums", on_delete=models.CASCADE)
    release_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name


class Track(models.Model):
    jamendo_id = models.CharField(max_length=32, unique=True)
    name = models.CharField(max_length=255)
    artist = models.ForeignKey(Artist, related_name="tracks", on_delete=models.CASCADE)
    album = models.ForeignKey(Album, related_name="tracks", null=True, blank=True, on_delete=models.SET_NULL)
    duration = models.PositiveIntegerField(help_text="seconds")
    stream_url = models.URLField()
    image = models.URLField(blank=True)
    genre_tags = models.CharField(max_length=255, blank=True)
    play_count = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.name} - {self.artist.name}"


class ListeningHistory(models.Model):
    """Recently played, used by the library app too but lives here to avoid circular imports."""
    user = models.ForeignKey("users.User", related_name="listening_history", on_delete=models.CASCADE)
    track = models.ForeignKey(Track, on_delete=models.CASCADE)
    played_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-played_at"]