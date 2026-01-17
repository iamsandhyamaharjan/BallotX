from django.db import models

class Election(models.Model):
    title = models.CharField(max_length=200)        # Name of the election
    start_date = models.DateTimeField()             # When voting starts
    end_date = models.DateTimeField()               # When voting ends
    is_active = models.BooleanField(default=False)  # True if voting is active

    def __str__(self):
        return self.title


class Candidate(models.Model):
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name='candidates')
    name = models.CharField(max_length=100)
    party = models.CharField(max_length=100, blank=True)  
    vote_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.name} ({self.party})"


from django.contrib.auth.models import User

class Voter(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    citizenship_no = models.CharField(max_length=20, unique=True)
    voter_id = models.CharField(max_length=20, unique=True)
    has_voted = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username


class Vote(models.Model):
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name='votes')
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='votes')
    voter = models.ForeignKey(Voter, on_delete=models.CASCADE, related_name='votes')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.voter.user.username} -> {self.candidate.name}"
