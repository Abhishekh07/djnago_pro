from django.db import models

class Item(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100, default='General')
    location = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='items/', blank=True, null=True)
    contact_info = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True

    def __str__(self):
        return self.title

class LostItem(Item):
    date_lost = models.DateField()

class FoundItem(Item):
    date_found = models.DateField()
