

### Scientific Advisory Board

`GET /api/sab-members/` returns active members in display order. Manage names,
role/affiliation descriptions, profile links, visibility and order under
**Scientific Advisory Board members** in Django admin.

Run `python manage.py migrate` on the deployed backend before deploying the
frontend that uses this endpoint. Migrations create the model and seed the eight
members previously displayed on the About page. Later admin edits are served by
the API; the frontend no longer contains a separate member list.
