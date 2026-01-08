from django.db import models


class SpyCat(models.Model):
    name = models.CharField(max_length=100)
    years_of_experience = models.IntegerField()
    breed = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.breed})"


class Mission(models.Model):
    cat = models.ForeignKey(
        SpyCat, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='missions'
    )
    is_complete = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        cat_name = self.cat.name if self.cat else "Not assigned"
        status = "Complete" if self.is_complete else "Active"
        return f"Mission #{self.id} - {cat_name} ({status})"
    
    def check_and_update_completion(self):
        targets = self.targets.all()
        if targets.exists() and all(target.is_complete for target in targets):
            self.is_complete = True
            self.save()


class Target(models.Model):
    mission = models.ForeignKey(
        Mission,
        on_delete=models.CASCADE,
        related_name='targets'
    )
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=100)
    notes = models.TextField(blank=True, default="")
    is_complete = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"{self.name} ({self.country})"
