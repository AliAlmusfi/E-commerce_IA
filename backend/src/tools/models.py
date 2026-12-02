from django.db import models
from .logging.helpers import Logger

class LoggedQuerySet(models.QuerySet):
    def get(self, *args, **kwargs):
        logger = Logger(__name__)
        
        obj = super().get(*args, **kwargs)
        logger.infoLog("Model:DB:Get")
        return obj

    def create(self, **kwargs):
        logger = Logger(__name__)
        obj = super().create(**kwargs)
        logger.infoLog("Model:DB:Create")
        # Note: super().create() calls obj.save(), so if you log CREATE in save(),
        # you don't need to log it here (otherwise it logs twice!).
        return obj

    def update(self, **kwargs):
        # Bulk update: Model.objects.filter(...).update(...)
        # Note: This does NOT trigger Model.save()!
        logger = Logger(__name__)
        obj = super().update(**kwargs)
        logger.infoLog("Model:DB:Update")
        return obj

    def delete(self):
        # Bulk delete: Model.objects.filter(...).delete()
        # Note: This does NOT trigger Model.delete()!
        logger = Logger(__name__)
        result = super().delete()
        logger.infoLog("Model:DB:Delete")
        return result


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now=False , auto_now_add=True , editable=False)
    updated_at = models.DateTimeField(auto_now=True , auto_now_add=False , editable=False)
    
    objects = LoggedQuerySet.as_manager()
    class Meta:
        abstract = True
