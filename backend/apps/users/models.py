from django.db import models
from django.contrib.auth.models import AbstractUser
from apps.organizations.models import Organization


class User(AbstractUser):
    ROLE_CHOICES = [
        ('owner', 'Owner'),
        ('admin', 'Admin'),
        ('member', 'Member'),
    ]
    
    organization = models.ForeignKey(
        Organization,
        on_delete=models.PROTECT,
        related_name='members',
        null=True,
        blank=True
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='member')
    avatar = models.URLField(blank=True)

    class Meta:
        ordering = ['-date_joined']

    def __str__(self):
        return f"{self.username} ({self.organization})"

    @property
    def is_owner(self):
        return self.role == 'owner'

    @property
    def is_admin(self):
        return self.role in ['owner', 'admin']
