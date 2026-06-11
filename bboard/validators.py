#Практическая39
import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _

class RegexPasswordValidator:
    def __init__(self, regex_pattern=r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).+$'):
        self.regex_pattern = regex_pattern

    def validate(self, password, user=None):
        if not re.match(self.regex_pattern, password):
            raise ValidationError(
                _("Пароль должен содержать как минимум одну строчную букву, одну заглавную букву и одну цифру."),
                code='password_no_match',
            )

    def get_help_text(self):
        return _("Ваш пароль должен содержать как минимум одну строчную букву, одну заглавную букву и одну цифру.")