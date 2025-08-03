from django.db import models

# Create your models here.


class Article(models.Model):
    pmid = models.CharField(max_length=20, unique=True)
    title = models.TextField()
    authors = models.TextField()
    journal = models.CharField(max_length=255)
    pub_date = models.CharField(max_length=20)

    def __str__(self):
        return self.title
