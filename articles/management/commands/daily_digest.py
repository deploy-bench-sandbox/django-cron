from django.core.management.base import BaseCommand
from django.utils import timezone

from articles.models import Article, JobRun


class Command(BaseCommand):
    help = "Records one digest run with the current article count"

    def handle(self, *args, **options):
        count = Article.objects.count()
        run = JobRun.objects.create(name="daily_digest", detail=f"{count} articles")
        self.stdout.write(f"daily_digest recorded at {timezone.localtime(run.ran_at).isoformat()} ({count} articles)")
