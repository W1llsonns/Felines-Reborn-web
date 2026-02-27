from django.contrib.auth.decorators import user_passes_test
from .roles import ROLE_GROUPS, ROLE_INHERITS

def _expand_roles(role: str) -> set[str]:
    out = {role}
    for child in ROLE_INHERITS.get(role, []):
        out |= _expand_roles(child)
    return out

def require_role(role: str):
    role = role.strip().lower()
    wanted_roles = _expand_roles(role)
    wanted_groups = {ROLE_GROUPS[r] for r in wanted_roles if r in ROLE_GROUPS}

    def check(user):
        if user.is_superuser or user.is_staff:
            return True
        return user.is_authenticated and user.groups.filter(name__in=wanted_groups).exists()

    return user_passes_test(check)