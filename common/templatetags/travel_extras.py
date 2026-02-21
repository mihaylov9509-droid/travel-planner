from django import template

register = template.Library()


@register.simple_tag
def total_trip_cost(trip):
    total = 0
    for ta in trip.trip_activities.all():
        total += ta.activity.price
    return total