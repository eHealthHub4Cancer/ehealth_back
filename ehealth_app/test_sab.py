from django.test import TestCase
from django.urls import reverse
from .models import ScientificAdvisoryBoardMember


class ScientificAdvisoryBoardTests(TestCase):
    def test_existing_members_are_seeded(self):
        self.assertEqual(ScientificAdvisoryBoardMember.objects.count(), 8)
        self.assertTrue(ScientificAdvisoryBoardMember.objects.filter(name='Professor Geoff Hall').exists())

    def test_public_endpoint_returns_active_members_in_display_order(self):
        ScientificAdvisoryBoardMember.objects.all().delete()
        ScientificAdvisoryBoardMember.objects.create(name='Second', description='Researcher', sort_order=2)
        ScientificAdvisoryBoardMember.objects.create(name='First', description='Professor', sort_order=1, profile_url='https://example.org/')
        ScientificAdvisoryBoardMember.objects.create(name='Hidden', description='Private', is_active=False)
        response = self.client.get(reverse('sab-members-list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual([item['name'] for item in response.json()], ['First', 'Second'])
        self.assertEqual(set(response.json()[0]), {'id', 'name', 'description', 'profile_url'})

    def test_endpoint_is_read_only(self):
        self.assertEqual(self.client.post(reverse('sab-members-list'), {'name': 'Unexpected'}).status_code, 405)

    def test_admin_edits_are_reflected_on_next_request(self):
        member = ScientificAdvisoryBoardMember.objects.first()
        member.description = 'Updated affiliation'
        member.save()
        response = self.client.get(reverse('sab-members-list'))
        self.assertEqual(next(row for row in response.json() if row['id'] == member.pk)['description'], 'Updated affiliation')
