from django import template
from django.contrib.auth.models import AnonymousUser
from users.roles import ROLE_GROUPS, ROLE_INHERITS

register = template.Library()


def _expand_roles(role: str) -> set[str]:
    """Zwraca rolę + wszystkie role wynikające z dziedziczenia."""
    out = {role}
    for child in ROLE_INHERITS.get(role, []):
        out |= _expand_roles(child)
    return out


def _user_group_names(user) -> set[str]:
    return set(user.groups.values_list("name", flat=True))


@register.filter
def has_role(user, role: str) -> bool:
    """
    Użycie: {% if user|has_role:"tester" %}
    """
    if not user or isinstance(user, AnonymousUser) or not getattr(user, "is_authenticated", False):
        return False

    # Staff/superuser traktuj jako "admin override"
    if getattr(user, "is_superuser", False) or getattr(user, "is_staff", False):
        return True

    role = (role or "").strip().lower()
    if role not in ROLE_GROUPS:
        return False

    wanted_roles = _expand_roles(role)
    wanted_group_names = {ROLE_GROUPS[r] for r in wanted_roles if r in ROLE_GROUPS}

    return len(_user_group_names(user) & wanted_group_names) > 0


@register.filter
def has_any_role(user, roles_csv: str) -> bool:
    """
    Użycie: {% if user|has_any_role:"tester,gm" %}
    """
    roles = [r.strip().lower() for r in (roles_csv or "").split(",") if r.strip()]
    return any(has_role(user, r) for r in roles)