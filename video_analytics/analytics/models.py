from django.db import models


class Video(models.Model):
    id = models.BigIntegerField(primary_key=True)
    creator_id = models.BigIntegerField()

    video_created_at = models.DateTimeField()

    views_count = models.BigIntegerField()
    likes_count = models.BigIntegerField()
    comments_count = models.BigIntegerField()
    reports_count = models.BigIntegerField()

    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        db_table = "videos"

    def __str__(self):
        return (
            f"Video(id={self.id}, "
            f"creator_id={self.creator_id}, "
            f"views={self.views_count})"
        )


class VideoSnapshot(models.Model):
    id = models.BigIntegerField(primary_key=True)
    video = models.ForeignKey(
        Video,
        on_delete=models.CASCADE,
        related_name="snapshots"
    )

    views_count = models.BigIntegerField()
    likes_count = models.BigIntegerField()
    comments_count = models.BigIntegerField()
    reports_count = models.BigIntegerField()

    delta_views_count = models.BigIntegerField()
    delta_likes_count = models.BigIntegerField()
    delta_comments_count = models.BigIntegerField()
    delta_reports_count = models.BigIntegerField()

    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        db_table = "video_snapshots"

    def __str__(self):
        return (
            f"VideoSnapshot(id={self.id}, "
            f"video_id={self.video_id}, "
            f"delta_views={self.delta_views_count}, "
            f"created_at={self.created_at:%Y-%m-%d %H:%M})"
        )
