from datetime import datetime

import pytest
from django.utils import timezone
from wagtail.models import Page, Site

from properlyscreened.models import (
    Film,
    HomePage,
    ReviewPage,
    ReviewsIndexPage,
    Theater,
)

pytestmark = pytest.mark.django_db


@pytest.fixture
def review():
    root = Page.get_first_root_node()
    home = root.add_child(instance=HomePage(title='Home', slug='home-test'))
    Site.objects.update(root_page=home)
    index = home.add_child(instance=ReviewsIndexPage(title='Reviews', slug='reviews'))
    return index.add_child(instance=ReviewPage(
        title='The General',
        slug='the-general',
        film=Film.objects.create(title='The General', year='1926', director='Buster Keaton'),
        theater=Theater.objects.create(name='The Egyptian'),
        date_screened=timezone.make_aware(datetime(2026, 5, 23)),
        body=[('rich_text', '<p>A great locomotive picture.</p>')],
    ))


def test_review_page_renders(client, review):
    response = client.get(review.url)
    assert response.status_code == 200
    assert 'May 23, 2026' in response.text


def test_reviews_index_page_renders(client, review):
    response = client.get(review.get_parent().url)
    assert response.status_code == 200
