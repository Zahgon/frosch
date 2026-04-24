"""

    frosch - Better runtime errors

    Patrick Haller
    betterthannothing.blog
    patrickhaller40@googlemail.com

    License MIT

"""
import ast
from bdb import Bdb
import builtins
import linecache
import traceback

from collections import ChainMap
from types import TracebackType
from typing import Any, List

from asttokens.util import Token
from cheap_repr import cheap_repr
from stack_data import Source
from yapf.yapflib.yapf_api import FormatCode


class ParseError(Exception):
    """Thrown in crashing line cannot be parsed with ast.parse"""


class MissingStacktraceError(Exception):
    """Thrown when traceback cannot be found"""


class Variable:
    """Dataclass for a variable in error throwing line of program"""

    def __init__(self, id_: str, col_offset: int, value: Any = None):
        self.name = id_
        self.col_offset = col_offset
        self.value = value

    def __repr__(self):
        """str representation of a Variable object"""
        return f"Variable({self.name!r}, {self.col_offset}, {self.value!r})"

    def __eq__(self, other: object) -> bool:
        """Mainly for testing purpose"""
        if not isinstance(other, Variable):
            return NotImplemented
        return self.__hash__() == other.__hash__()

    def __hash__(self):
        """We don't care for unique hashes"""
        return hash((self.name, self.col_offset, self.value))

    @property
    def type(self):
        """Property for the type of a value"""
        pass

    def tree_str(self):
        """Python>3.8 variable declaration format with types"""
        if self.value is None:
            return f"{self.name} = None"
        return (
            f"{self.name}: {type(self.value).__qualname__} = {cheap_repr(self.value)}"
        )


class ParsedException:
    """Handling all data relevant to parsing and formatting the received exception raising"""

    def __init__(self, traceback_: TracebackType, error_type, error_message):
        self.traceback = traceback_
        self.error_type = error_type
        self.error_message = error_message

        # Get last stack where crash occuredtrace
        stack = traceback.extract_tb(traceback_)

        try:
            self.last_stack = stack[-1]
        except IndexError as error:
            raise MissingStacktraceError("No stacktrace can be extracted") from error

        self.line = self._get_source_line()
        self.variables = self._get_variables()

    def _get_source_line(self):
        """Get source line which causes the program to crash it also gets formatted into one line
        """
        pass

    def _get_variables(self):
        """Get a list of variable objects holding all vars contained in the source line"""
        pass

    def _extract_tokens_from_stack(self):
        """Load file of stack and get the relevant tokens from statement"""
        pass

    def _get_vars_from_tb(self) -> List[Variable]:
        """Extract all variables from a line and a given traceback"""
        pass


def extrace_statement_from_source(source: Source, last_stack) -> List[List[Token]]:
    """Get frame infos and get code pieces (from stack_data) by line
    of crash """
    pass


def extract_source_code(tokens: List[List[Token]]) -> str:
    """Get all strings of the tokens and flatten into on list"""
    pass


def debug_variables(
    variables: List[Variable], locals_: dict, globals_: dict
) -> List[Variable]:
    """Evaluate for every given variable the value and type"""
    pass


def parse_error_line(line: str) -> List[Variable]:
    """Parse a line of python code and extract all (variable) names from it"""
    pass


def format_line(line: str) -> str:
    """Try format a source code line"""
    pass


def retrieve_post_mortem_stack_infos(traceback_: TracebackType):
    """Retrieve post mortem all local and global
    variables of given traceback"""
    pass
