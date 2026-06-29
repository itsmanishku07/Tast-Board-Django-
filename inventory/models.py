from django.db import models

class Asset(models.Model):
    CATEGORY_CHOICES = [
        ('HARDWARE', 'Hardware'),
        ('SOFTWARE', 'Software'),
        ('OFFICE', 'Office Equipment'),
        ('CLOUD', 'Cloud Resource'),
    ]
    STATUS_CHOICES = [
        ('AVAILABLE', 'Available'),
        ('IN_USE', 'In Use'),
        ('MAINTENANCE', 'Maintenance'),
    ]

    name = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='HARDWARE')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='AVAILABLE')
    value = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    assigned_to = models.CharField(max_length=150, blank=True)
    date_acquired = models.DateField()

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-date_acquired']
