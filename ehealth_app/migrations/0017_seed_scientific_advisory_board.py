from django.db import migrations


MEMBERS = [{'name': 'Professor Geoff Hall',
  'description': 'Professor of Digital Health, Leeds University, Chief Clinical Information '
                 'Officer for Leeds Teaching Hospitals, UK',
  'profile_url': 'https://www.leedsth.nhs.uk/about/press-media/media-experts/professor-geoff-hall/',
  'sort_order': 0},
 {'name': 'Professor Lesley Anderson',
  'description': 'Professor in Health Data Science, University of Aberdeen, UK',
  'profile_url': 'https://www.abdn.ac.uk/people/lesley.anderson',
  'sort_order': 1},
 {'name': 'Associate Professor Paul Nagy',
  'description': 'Program Director Informatics and Data Science, Johns Hopkins University, USA',
  'profile_url': 'https://www.bme.jhu.edu/people/faculty/paul-nagy/',
  'sort_order': 2},
 {'name': 'Ms Angela Clayton-Lea',
  'description': 'Chief Executive Officer at Cancer Trials Ireland, Ireland',
  'profile_url': 'https://ie.linkedin.com/in/angela-clayton-lea-mba-7970881b',
  'sort_order': 3},
 {'name': 'Prof Martin Curley',
  'description': 'Professor of Innovation, Maynooth University and Digital Health Leader, Ireland',
  'profile_url': 'https://martincurley.eu/',
  'sort_order': 4},
 {'name': 'Ms Debbie Keatley',
  'description': 'Member Data Advisory Board, Cancer Research UK and member of the Northern '
                 'Ireland cancer Research Consumer Forum',
  'profile_url': 'https://www.turing.ac.uk/people/external-researchers/debbie-keatley',
  'sort_order': 5},
 {'name': 'Dr Xose Fernandez',
  'description': 'Head Digital Oncology Network for Europe, IQVIA UK',
  'profile_url': 'https://uk.linkedin.com/in/xosegb',
  'sort_order': 6},
 {'name': 'Mr Gilles Ducorroy',
  'description': 'Health &amp; Value and Pricing Reimbursement Director, Pfizer',
  'profile_url': 'https://ie.linkedin.com/in/gilles-ducorroy-9b90768',
  'sort_order': 7}]


def seed_members(apps, schema_editor):
    Member = apps.get_model('ehealth_app', 'ScientificAdvisoryBoardMember')
    for member in MEMBERS:
        Member.objects.using(schema_editor.connection.alias).get_or_create(
            name=member['name'], defaults={key: value for key, value in member.items() if key != 'name'}
        )


class Migration(migrations.Migration):
    dependencies = [('ehealth_app', '0016_scientific_advisory_board')]
    operations = [migrations.RunPython(seed_members, migrations.RunPython.noop)]
