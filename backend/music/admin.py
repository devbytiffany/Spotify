# backend/music/admin.py
from django.contrib import admin
from .models import Artist, Album, Track, ListeningHistory


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ["name", "jamendo_id"]
    search_fields = ["name"]


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ["name", "artist", "release_date"]
    search_fields = ["name"]


@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):
    list_display = ["name", "artist", "album", "duration", "play_count"]
    search_fields = ["name", "artist__name"]


@admin.register(ListeningHistory)
class ListeningHistoryAdmin(admin.ModelAdmin):
    list_display = ["user", "track", "played_at"]