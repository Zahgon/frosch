"""

    frosch - Better runtime errors

    Patrick Haller
    betterthannothing.blog
    patrickhaller40@googlemail.com

    License MIT

"""
import importlib
import string
from typing import Optional, Union

from pygments.style import Style

from .type_hooks import HookLoader


class ThemeNotExistsError(Exception):
    """Thrown when trying to import a theme from pygments which does not exist"""


class ConfigManager:
    """Used to parse and store configs from various ways of setting"""

    def __init__(self):
        self.message = None
        self.title = None
        self._theme = None
        self.dt_hooks = None

    def set_notifier(self, title: str, message: str):
        """Setter for notifcation message"""
        pass

    def has_notifier(self):
        """Returns True if message and/or title is set"""
        pass

    def from_kwargs(self, **kwargs):
        """Set all given kwargs as attributes, if attr exists"""
        for key, value in kwargs.items():
            if hasattr(self, key):
                self.__setattr__(key, value)
        return self

    @classmethod
    def default(cls):
        """Constructor with default values"""
        _cls = cls()
        _cls.theme = "monokai"
        return _cls

    @property
    def theme(self):
        """Returns theme object of pygments"""
        pass

    @theme.setter
    def theme(self, theme: Union[str, Style]):  # pylint: disable=E1136
        """Sets theme object of pygments for given string or already defined custom style"""
        pass

    @staticmethod
    def _get_theme_from_string(theme_string: str) -> Style:
        """Import the according theme from pygments"""
        pass

    @staticmethod
    def _capitalize_theme(theme_string: str) -> str:
        """Capitalize the theme correctly for import from pygments"""
        pass

    @staticmethod
    def _get_special_themes(
        theme_string: str,
    ) -> Optional[str]:  # pylint: disable=E1136
        """Some theme names cannot be converted programmaticaly
        (or is just to much time to catch all cases), there
        map theme manually"""
        pass

    def initialize_datatype_hook_loader(self) -> HookLoader:
        """Initialize the loader, eventually with custom user created hooks"""
        if self.dt_hooks:
            assert dict == type(self.dt_hooks)
            hook_loader = HookLoader.with_hooks(self.dt_hooks)
        else:
            hook_loader = HookLoader()

        return hook_loader
