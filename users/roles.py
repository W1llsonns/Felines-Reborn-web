ROLE_GROUPS = {
    "tester": "Testers",
    "moderator": "Moderators",
    "gm": "GMs",
    "admin": "Admins",
}

ROLE_INHERITS = {
    "admin": ["gm", "moderator", "tester"],
    "gm": ["moderator", "tester"],
    "moderator": ["tester"],
    "tester": [],
}