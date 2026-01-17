from rest_framework import serializers
from .models import Election, Candidate, Voter, Vote

class ElectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Election
        fields = ('id', 'title', 'start_date', 'end_date', 'is_active')


class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = ('id', 'name', 'party', 'vote_count', 'election')

class VoterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Voter
        fields = ('id', 'user', 'citizenship_no', 'voter_id', 'has_voted')

class VoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vote
        fields = ('id', 'election', 'candidate', 'voter', 'timestamp')
