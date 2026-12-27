#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
this package contain:

* Functions for most operation and comparison and collision detection.

* Math functions.

* Classes of All Vectors, Matrix and Colors having all of those functions
as methods.
"""

#--- Enable Feature Python
from __future__ import division

__author__ = "azzayou (azzayou9@gmail.com)"  # it's ME :D
__copyright__ = "Copyright (c) 2026 azzayou"
__licence__ = "MIT"
__version__ = "0.1.0"

#--- Import Python Library
import copy  # for: copy, deepcopy
import re  # for: match

#--- Import Files
try:  # in case it imported directly
    from pyvmc.pyvmc_functions import *  # here also imported Sequence, Iterable
except ModuleNotFoundError:  # in case it installed
    from .pyvmc_functions import *  # here also imported Sequence, Iterable

# no functions.
# classes.

MATRIX_START_LETTER_ATTRIB = "a"
MATRIX_PATTERN_ATTRIB = r"%s\d+_\d+" % MATRIX_START_LETTER_ATTRIB

# Info: `EM` / `em` stand for ``Error Message``
EM_UNSUPPORTED_TYPE_OPERATION = "Unsupported %s operation %s with %s"
EM_NO_ATTRIBUTE = "%s object has no attribute %s"
EM_WRONG_MATRIX_PATTERN_ATTRIB = (
        "Matrix pattern should be like %s," % MATRIX_PATTERN_ATTRIB
        + " got: %s")


class FixList(object):
    """Fixed length of Sequence.
    for handling Fixed length of Sequence.

    Example:

    >>> test = FixList(i**2 for i in range(10))  # accept any iterable :D
    >>> test
    [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
    >>> lst = FixList([1,2,3,4])
    >>> lst
    [1, 2, 3, 4]
    >>> lst[1]
    2
    >>> lst[2:]
    [3, 4]
    >>> lst[3] = "I am CHANGED"
    >>> lst
    [1, 2, 3, 'I am CHANGED']
    >>> lst.index("I am CHANGED")
    3
    >>> lst[:3] = ("a", "b", "c")  # change multiple at once.
    >>> lst
    ['a', 'b', 'c', 'I am CHANGED']
    >>> lst[1:] = (2, 3, 4)
    >>> lst
    ['a', 2, 3, 4]
    """
    def __new__(cls, *args, **kwargs):
        return object.__new__(cls)

    def __init__(self, iterable, *args, **kwargs):
        """Create Instance of FixList."""
        self._data = list(iterable)
        self.__length = len(self._data)

    def __str__(self):
        return str(self._data)

    def __repr__(self):
        return repr(self._data)

    def __bool__(self):
        return bool(self._data)

    def __len__(self):
        return self.__length

    def __getitem__(self, index):
        return self._data[index]

    def __setitem__(self, index, new_value):
        self._data[index] = new_value

    def __iter__(self):
        return iter(self._data)

    def __reversed__(self):
        return reversed(self._data)

    def __contains__(self, value):
        if self:
            return any((v is value) or (v == value) for v in self)
        return False

    def __copy__(self):
        return self.__class__(copy.copy(self._data))

    def __deepcopy__(self, memo=None):
        return self.__class__(copy.deepcopy(self._data, memo=memo))

    #--------- Methods
    def index(self, value, start=0, stop=None):
        """Return first index of `value`.
        Raises ValueError if the `value` is not present.
        """
        # Info: from Sequence.index in CPython implementation. with some changes
        if start < 0:
            start = max(len(self) + start, 0)
        if stop is not None and stop < 0:
            stop += len(self)
        i = start
        for v in self[start:stop]:
            if (v is value) or (v == value):
                return i
            i += 1
        raise ValueError

    def count(self, value):
        """Return number of Occurrences of a `value`."""
        # Info: from Sequence.count in CPython implementation.
        return sum(1 for v in self if (v is value) or (v == value))


Sequence.register(FixList)


class Color(FixList):
    """Color RGBA (Red, Green, Blue, Alpha (opacity)).
    all color value of RGBA Should use any integer with in range [0, 255].

    Examples:

    >>> blank = Color()  # by default, it's Blank
    >>> blank
    [Red=0, Green=0, Blue=0, Alpha=0]
    >>> color1 = Color((200, 155, 1, 255))
    >>> color1
    [Red=200, Green=155, Blue=1, Alpha=255]
    >>> print(color1)
    [r=200, g=155, b=1, a=255]
    >>> print(color1.r, color1.g, color1.b, color1.a)
    200 155 1 255
    >>> color1.a -= 50  # you can modify any color value.
    >>> color1.a
    205
    >>> color1.a += 100000  # WARNING: color value always between [0, 255]
    >>> color1.a
    255
    >>> color1.a = 1/2  # WARNING: color value always be integer
    >>> color1.a  # in case new value is float it will cut off the float number.
    0
    >>> color1.color_normalize
    (0.7843137254901961, 0.6078431372549019, 0.00392156862745098, 0.0)
    >>> color1.rgb
    (200, 155, 1)
    >>> color1.rgb_normalize
    (0.7843137254901961, 0.6078431372549019, 0.00392156862745098)
    >>> try:
    ...     Color((300, 1, 2, 3))
    ... except ValueError as error:
    ...     print(error)
    Expect all values be integer between [0, 255], got: [r=300, g=1, b=2, a=3]
    """
    COLOR_SPECIAL_STR = "[r=%s, g=%s, b=%s, a=%s]"
    COLOR_SPECIAL_REPR = "[Red=%s, Green=%s, Blue=%s, Alpha=%s]"

    def __init__(self, red_green_blue_alpha=None, *args, **kwargs):
        """Create Instance of Color.

        Warning: ``red_green_blue_alpha`` Must be Iterable of 4 integer
        between [0, 255]. Or it will raise ValueError.
        raise IndexError in case length of iterable is Not Equal To 4.
        """
        specific_length = 4
        if red_green_blue_alpha:
            super(Color, self).__init__(red_green_blue_alpha)
            #---- check
            check_is_length_obj(specific_length, self)
            isnt_valid = lambda x: not (isinstance(x, int) and (0 <= x <= 255))
            if any(isnt_valid(v) for v in self):
                raise ValueError(
                    "Expect all values be integer between [0, 255], got: %s"
                    % str(self))
            #---- end check
        else:
            super(Color, self).__init__(vector_zero(specific_length))

    def __str__(self):
        return self.COLOR_SPECIAL_STR % tuple(self)

    def __repr__(self):
        return self.COLOR_SPECIAL_REPR % tuple(self)

    def __format__(self, format_spec):
        return self.COLOR_SPECIAL_STR % tuple(
            map(lambda c: format(c, format_spec), self))

    def __setitem__(self, index, new_value):
        if isinstance(new_value, Iterable):
            self._data[index] = (int(max(0, min(x, 255))) for x in new_value)
        else:
            self._data[index] = int(max(0, min(new_value, 255)))

    #--------- Properties
    @property
    def r(self):
        """Color Red."""
        return self[0]

    @r.setter
    def r(self, value):
        self[0] = value

    @property
    def g(self):
        """Color Green"""
        return self[1]

    @g.setter
    def g(self, value):
        self[1] = value

    @property
    def b(self):
        """Color Blue."""
        return self[2]

    @b.setter
    def b(self, value):
        self[2] = value

    @property
    def a(self):
        """Color Alpha (a.k.a. opacity)."""
        return self[3]

    @a.setter
    def a(self, value):
        self[3] = value

    @property
    def color_normalize(self):
        """Return tuple of normalized color values between [0, 1]."""
        return self.r / 255, self.g / 255, self.b / 255, self.a / 255

    @property
    def rgb(self):
        """Return tuple of color rgb values (Red, Green, Blue)."""
        return self.r, self.g, self.b

    @property
    def rgb_normalize(self):
        """Return Same as ``color_normalize`` But only return RGB colors."""
        return self.r / 255, self.g / 255, self.b / 255

    #--------- Methods
    def from_hex(self, hex_code):
        """Change Color value from sting of hex code.

        Warning: ``hex_code`` Must be str/bytes of either 8 characters
        Or 9 if it's start with `#` Or 10 if it's start with `0x`,
        Or 4 of Unicode (e.g. "\x12\x34\xff\xff", b"\x12\x34\xff\xff").
        if Not raise ValueError.

        Examples:

        >>> color = Color((255, 255, 255, 255))
        >>> color
        [Red=255, Green=255, Blue=255, Alpha=255]
        >>> color.from_hex("0xaaffddff")
        >>> print(color)
        [r=170, g=255, b=221, a=255]
        >>> color.from_hex("#505040ee")
        >>> print(color)
        [r=80, g=80, b=64, a=238]
        >>> color.from_hex("881100ff")
        >>> print(color)
        [r=136, g=17, b=0, a=255]
        >>> color.from_hex("\xe3\xd4\x12\xff")
        >>> print(color)
        [r=227, g=212, b=18, a=255]
        >>> color.from_hex(b"0x11223344")
        >>> print(color)
        [r=17, g=34, b=51, a=68]
        >>> color.from_hex(b"#ff9922ff")
        >>> print(color)
        [r=255, g=153, b=34, a=255]
        >>> color.from_hex(b"ffffffff")
        >>> print(color)
        [r=255, g=255, b=255, a=255]
        >>> color.from_hex(b"\x01\x01\x01\x01")
        >>> print(color)
        [r=1, g=1, b=1, a=1]
        """
        if len(hex_code) == 4:
            if isinstance(hex_code, str):
                self[:] = (int_from_str(s, base=16) for s in hex_code)
            else:  # bytes
                self[:] = (s for s in hex_code)
        elif 10 >= len(hex_code) >= 8:
            the_0x = "0x" if isinstance(hex_code, str) else b"0x"
            hashtag = "#" if isinstance(hex_code, str) else b"#"
            if hex_code.startswith(the_0x):
                hex_code = hex_code[2:]
            elif hex_code.startswith(hashtag):
                hex_code = hex_code[1:]
            self[:] = (int_from_str(hex_code[i:i + 2], base=16)
                          for i in (0, 2, 4, 6))  # range(0, 8, 2)
        else:
            message = "Expect str/bytes of 4 hex code, got: %s"
            raise ValueError(message % str(hex_code))

    def from_tuple_hex(self, tuple_hex_code):
        """change Color value based on tuple of 4 hex code (str/bytes).

        Examples:

        >>> color = Color((200, 200, 200, 255))
        >>> print(color)
        [r=200, g=200, b=200, a=255]
        >>> color.from_tuple_hex(("0xff", "0xff", "0xff", "0xff"))
        >>> print(color)
        [r=255, g=255, b=255, a=255]
        >>> color.from_tuple_hex(("50", "50", "40", "ee"))
        >>> print(color)
        [r=80, g=80, b=64, a=238]
        >>> color.from_tuple_hex(("\xe3", "\xd4", "\x12", "\xff"))
        >>> print(color)
        [r=227, g=212, b=18, a=255]
        >>> color.from_tuple_hex((b"ee", b"f0", b"0f", b"ff"))
        >>> print(color)
        [r=238, g=240, b=15, a=255]
        >>> color.from_tuple_hex((b"0x00", b"0x00", b"0x00", b"0xff"))
        >>> print(color)
        [r=0, g=0, b=0, a=255]
        >>> color.from_tuple_hex((b"\x01", b"\x01", b"\x01", b"\x01"))
        >>> print(color)
        [r=1, g=1, b=1, a=1]
        """
        self[:] = (int_from_str(s, base=16) for s in tuple_hex_code)


# Note: all those are from Raylib in:
# https://www.raylib.com/cheatsheet/cheatsheet.html#colors
# with some tiny modification of values. THANKS TO RAYLIB :D
LIGHTGRAY = Color((200, 200, 200, 255))
GRAY = Color((130, 130, 130, 255))
DARKGRAY = Color((80, 80, 80, 255))
YELLOW = Color((255, 255, 0, 255))
GOLD = Color((255, 200, 0, 255))
ORANGE = Color((255, 160, 0, 255))
PINK = Color((255, 110, 195, 255))
RED = Color((255, 0, 0, 255))
MAROON = Color((190, 35, 55, 255))
GREEN = Color((0, 255, 0, 255))
LIME = Color((0, 160, 50, 255))
DARKGREEN = Color((0, 120, 45, 255))
SKYBLUE = Color((100, 190, 255, 255))
BLUE = Color((0, 0, 255, 255))
DARKBLUE = Color((0, 0, 175, 255))
PURPLE = Color((200, 120, 255, 255))
VIOLET = Color((135, 60, 190, 255))
DARKPURPLE = Color((110, 30, 125, 255))
BEIGE = Color((210, 175, 130, 255))
BROWN = Color((125, 105, 80, 255))
DARKBROWN = Color((75, 65, 45, 255))
WHITE = Color((255, 255, 255, 255))
BLACK = Color((0, 0, 0, 255))
BLANK = Color((0, 0, 0, 0))
MAGENTA = Color((255, 0, 255, 255))
RAYWHITE = Color((245, 245, 245, 255))
ALL_COLORS = [LIGHTGRAY, GRAY, DARKGRAY, YELLOW, GOLD, ORANGE, RED, MAROON,
              PINK, MAGENTA, PURPLE, VIOLET, DARKPURPLE, SKYBLUE, BLUE,
              DARKBLUE, GREEN, LIME, DARKGREEN, BEIGE, BROWN, DARKBROWN, WHITE,
              RAYWHITE, BLACK, BLANK]


class Vector(FixList):
    """Any length of a Vector to handle Sequence of Numbers (float or int).

    Examples:

    >>> v1 = Vector([1,2,3])
    >>> v2 = Vector([1,2,10])
    >>> v3 = Vector([-1,2,10])
    >>> v4 = Vector([-1,1,2])
    >>> v1, v2, v3, v4
    ([1, 2, 3], [1, 2, 10], [-1, 2, 10], [-1, 1, 2])
    >>> print(v1, v2, v3, v4)
    [1, 2, 3] [1, 2, 10] [-1, 2, 10] [-1, 1, 2]
    >>> print(len(v1), len(v2), len(v3), len(v4))
    3 3 3 3
    >>> v1 > v2
    False
    >>> v1 > v3  # it must all comparison match to return True
    False
    >>> v1 > v4
    True
    >>> v1 == v2
    False
    >>> v1 != v2  # it must all comparison match to return True
    False
    >>> v1 > 1  # you can also compare with number with all value in vector
    False
    >>> v1 >= 1
    True
    >>> v1 + v2
    [2, 4, 13]
    >>> v2 - v4
    [2, 1, 8]
    >>> v3 * v1
    [-1, 4, 30]
    >>> v2 / v4
    [-1.0, 2.0, 5.0]
    >>> v2 // v4 # floor division
    [-1, 2, 5]
    >>> v4 % v2
    [0, 1, 2]
    >>> v1 ** v2
    [1, 4, 59049]
    >>> pow(v1, v3, mod=10)  # mod is like ``%`` operation
    [1, 4, 9]
    >>> result1 = v1 + v2
    >>> print(result1, type(result1).__name__)
    [2, 4, 13] Vector
    >>> result2 = v1 + (-10, 84, 2)  # any Sequence with same length
    >>> print(result2, type(result2).__name__)
    [-9, 86, 5] Vector
    >>> result3 = (-10, 84, 2) + v1
    >>> print(result3, type(result3).__name__)
    [-9, 86, 5] Vector
    >>> V = Vector([1, 210, -1])
    >>> V.dot_product(v1, v2, v3)
    1379
    >>> V.magnitude
    210.0047618507733
    >>> V
    [1, 210, -1]
    >>> V.normalize()
    >>> V
    [0.004761796785877586, 0.9999773250342929, -0.004761796785877586]
    >>> V = Vector((1, 2.6, -3.1))  # new one :D
    >>> -V
    [-1, -2.6, 3.1]
    >>> r_abs = abs(V)
    >>> print(r_abs, type(r_abs).__name__)
    [1, 2.6, 3.1] Vector
    >>> r_round = round(V)
    >>> print(r_round, type(r_round).__name__)
    [1, 3, -3] Vector
    >>> from math import ceil
    >>> r_ceil = ceil(V)
    >>> print(r_ceil, type(r_ceil).__name__)
    [1, 3, -3] Vector
    >>> from math import floor
    >>> r_floor = floor(V)
    >>> print(r_floor, type(r_floor).__name__)
    [1, 2, -4] Vector
    >>> from math import trunc
    >>> r_trunc = trunc(V)
    >>> print(r_trunc, type(r_trunc).__name__)
    [1, 2, -3] Vector
    >>> r_pow = pow(V, -1)
    >>> print(r_pow, type(r_pow).__name__)
    [1.0, 0.3846153846153846, -0.3225806451612903] Vector
    >>> r_divmod = divmod(V, 5)
    >>> print(r_divmod, type(r_divmod).__name__)
    [(0, 1), (0.0, 2.6), (-1.0, 1.9)] list
    >>> V = Vector([0.999999999, 0.999999999, 0.999999999])
    >>> V.is_close_vector((1, 1, 1))  # check if all number is close to vector
    True
    >>> V.is_close_value(1)  # check if all number is close to value
    True
    >>> V.is_close_zero()  # check if all number is close to zero
    False
    """

    def __format__(self, format_spec):
        return string_format_vector(self, format_spec)

    #--------- Operation
    def method_add(self, other):
        """Addition between a Vector and other.

        Warning: ``other`` Must be either Number (float or int) or another
        Vector (Sequence of Numbers) both Must have same length.
        in case if it wrong type it will raise TypeError.
        """
        if is_number(other):
            return self.__class__(vector_add_values(self, other))
        elif is_vector(other):
            return self.__class__(vector_add_vectors(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Addition", self.__class__.__name__, type(other)))

    def method_sub(self, other):
        """Subtraction between a Vector and other.

        Warning: ``other`` Must be either Number (float or int) or another
        Vector (Sequence of Numbers) both Must have same length.
        in case if it wrong type it will raise TypeError.
        """
        if is_number(other):
            return self.__class__(vector_sub_values(self, other))
        elif is_vector(other):
            return self.__class__(vector_sub_vectors(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Subtraction", self.__class__.__name__, type(other)))

    def method_mul(self, other):
        """Multiplication between a Vector and other.

        Warning: ``other`` Must be either Number (float or int) or another
        Vector (Sequence of Numbers) both Must have same length.
        in case if it wrong type it will raise TypeError.
        """
        if is_number(other):
            return self.__class__(vector_mul_values(self, other))
        elif is_vector(other):
            return self.__class__(vector_mul_vectors(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Multiplication", self.__class__.__name__, type(other)))

    def method_truediv(self, other, reverse=False):
        """True Division between a Vector and other.

        Warning: ``other`` Must be either Number (float or int) or another
        Vector (Sequence of Numbers) both Must have same length.
        in case if it wrong type it will raise TypeError.

        Note: if ``reverse`` is True the operation order will be
        (vector / value). Otherwise, the operation order will be
        (value / vector).
        """
        if is_number(other):
            return self.__class__(
                vector_truediv_value(self, other, reverse=reverse))
        elif is_vector(other):
            if reverse:
                return self.__class__(vector_truediv_vector(other, self))
            return self.__class__(vector_truediv_vector(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "True Division", self.__class__.__name__, type(other)))

    def method_floordiv(self, other, reverse=False):
        """Floor Division between a Vector and other.

        Warning: ``other`` Must be either Number (float or int) or another
        Vector (Sequence of Numbers) both Must have same length.
        in case if it wrong type it will raise TypeError.

        Note: if ``reverse`` is True the operation order will be
        (vector // value). Otherwise, the operation order will be
        (value // vector).
        """
        if is_number(other):
            return self.__class__(
                vector_floordiv_value(self, other, reverse=reverse))
        elif is_vector(other):
            if reverse:
                return self.__class__(vector_floordiv_vector(other, self))
            return self.__class__(vector_floordiv_vector(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Floor Division", self.__class__.__name__, type(other)))

    def method_mod(self, other, reverse=False):
        """Mod between a Vector and other.

        Warning: ``other`` Must be either Number (float or int) or another
        Vector (Sequence of Numbers) both Must have same length.
        in case if it wrong type it will raise TypeError.

        Note: if ``reverse`` is True the operation order will be
        (vector % value). Otherwise, the operation order will be
        (value % vector).
        """
        if is_number(other):
            return self.__class__(
                vector_mod_value(self, other, reverse=reverse))
        elif is_vector(other):
            if reverse:
                return self.__class__(vector_mod_vector(other, self))
            return self.__class__(vector_mod_vector(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Mod", self.__class__.__name__, type(other)))

    def method_pow(self, power, mod=None, reverse=False):
        """Power between a Vector and other.

        Warning: ``other`` Must be either Number (float or int) or another
        Vector (Sequence of Numbers) both Must have same length.
        in case if it wrong type it will raise TypeError.

        Note: ``mod`` is same as parameter `mod` from builtins function `pow`.

        Note: if ``reverse`` is True the operation order will be
        (vector ** value). Otherwise, the operation order will be
        (value ** vector).
        """
        if is_number(power):
            return self.__class__(
                vector_pow_value(self, power, mod=mod, reverse=reverse))
        elif is_vector(power):
            if reverse:
                return self.__class__(vector_pow_vector(power, self, mod=mod))
            return self.__class__(vector_pow_vector(self, power, mod=mod))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Power", self.__class__.__name__, type(power)))

    def method_divmod(self, other, reverse=False):
        """Divmod between a Vector and other.

        Warning: ``other`` Must be either Number (float or int) or another
        Vector (Sequence of Numbers) both Must have same length.
        in case if it wrong type it will raise TypeError.

        Note: if ``reverse`` is True the operation order will be
        divmod(vector, value). Otherwise, the operation order will be
        divmod(value, vector).
        """
        if is_number(other):
            return list(vector_divmod_value(self, other, reverse=reverse))
        elif is_vector(other):
            if reverse:
                return list(vector_divmod_vector(other, self))
            return list(vector_divmod_vector(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Divmod", self.__class__.__name__, type(other)))

    def method_round(self, ndigits=None):
        """Return Round Vector."""
        return self.__class__(vector_round(self, ndigits=ndigits))

    def method_ceil(self):
        """Return Ceil of Vector."""
        return self.__class__(vector_ceil(self))

    def method_floor(self):
        """Return Floor of Vector."""
        return self.__class__(vector_floor(self))

    def method_trunc(self):
        """Return Truncates of Vector."""
        return self.__class__(vector_trunc(self))

    def __add__(self, other):
        try:
            return self.method_add(other)
        except TypeError:
            return NotImplemented

    __radd__ = method_add

    def __sub__(self, other):
        try:
            return self.method_sub(other)
        except TypeError:
            return NotImplemented

    __rsub__ = method_sub

    def __mul__(self, other):
        try:
            return self.method_mul(other)
        except TypeError:
            return NotImplemented

    __rmul__ = method_mul

    def __truediv__(self, other):
        try:
            return self.method_truediv(other)
        except TypeError:
            return NotImplemented

    def __rtruediv__(self, other):
        return self.method_truediv(other, reverse=True)

    def __floordiv__(self, other):
        try:
            return self.method_floordiv(other)
        except TypeError:
            return NotImplemented

    def __rfloordiv__(self, other):
        return self.method_floordiv(other, reverse=True)

    def __mod__(self, other):
        try:
            return self.method_mod(other)
        except TypeError:
            return NotImplemented

    def __rmod__(self, other):
        return self.method_mod(other, reverse=True)

    def __pow__(self, power, modulo=None):
        try:
            return self.method_pow(power, mod=modulo)
        except TypeError:
            return NotImplemented

    def __rpow__(self, power, modulo=None):
        return self.method_pow(power, mod=modulo, reverse=True)

    def __divmod__(self, other):
        try:
            return self.method_divmod(other)
        except TypeError:
            return NotImplemented

    def __rdivmod__(self, other):
        return self.method_divmod(other, reverse=True)

    __round__ = method_round
    __ceil__ = method_ceil
    __floor__ = method_floor
    __trunc__ = method_trunc

    def __lt__(self, other):
        if is_number(other):
            return is_vector_lt_value(self, other)
        elif isinstance(other, Sequence):
            return is_vector_lt_vector(self, other)
        else:
            return False

    def __le__(self, other):
        if is_number(other):
            return is_vector_le_value(self, other)
        elif isinstance(other, Sequence):
            return is_vector_le_vector(self, other)
        else:
            return False

    def __eq__(self, other):
        if is_number(other):
            return is_vector_eq_value(self, other)
        elif isinstance(other, Sequence):
            return is_vector_eq_vector(self, other)
        else:
            return False

    def __ne__(self, other):
        if is_number(other):
            return is_vector_ne_value(self, other)
        elif isinstance(other, Sequence):
            return is_vector_ne_vector(self, other)
        else:
            return False

    def __gt__(self, other):
        if is_number(other):
            return is_vector_gt_value(self, other)
        elif isinstance(other, Sequence):
            return is_vector_gt_vector(self, other)
        else:
            return False

    def __ge__(self, other):
        if is_number(other):
            return is_vector_ge_value(self, other)
        elif isinstance(other, Sequence):
            return is_vector_ge_vector(self, other)
        else:
            return False

    def __abs__(self):
        return self.__class__(vector_abs(self))

    def __neg__(self):
        return self.__class__(vector_negative(self))

    def __pos__(self):
        return self

    #--------- Properties
    @property
    def magnitude(self):
        """Return Euclidean norm (or magnitude)."""
        return magnitude_vector(self)

    @property
    def magnitude_sq(self):
        """Return Square of Euclidean norm (or magnitude)."""
        return magnitude_vector_sq(self)

    @property
    def is_normalized(self):
        """Return True if vector is normalized, otherwise False."""
        return is_vector_normalized(self)

    @property
    def is_negative_not_zero(self):
        """Return True if vector is normalized, otherwise False."""
        return is_vector_negative_not_zero(self)

    @property
    def is_negative(self):
        """Return True if vector is normalized, otherwise False."""
        return is_vector_negative(self)

    @property
    def is_eq_zero(self):
        """Return True if vector is normalized, otherwise False."""
        return is_vector_eq_zero(self)

    @property
    def is_ne_zero(self):
        """Return True if vector is normalized, otherwise False."""
        return is_vector_ne_zero(self)

    @property
    def is_positive_not_zero(self):
        """Return True if vector is normalized, otherwise False."""
        return is_vector_positive_not_zero(self)

    @property
    def is_positive(self):
        """Return True if vector is normalized, otherwise False."""
        return is_vector_positive(self)

    #--------- Methods
    def to_vector(self):
        """Return Vector from Vector (self).

        Note: this methods for child classes (subclasses).
        """
        return Vector(self)

    def to_vector2(self):
        """Return Vector2 from Vector (self).

        Warning: length of Vector Must be 2. Or it will raise IndexError.
        """
        return Vector2(self)

    def to_vector3(self):
        """Return Vector3 from Vector (self).

        Warning: length of Vector Must be 3. Or it will raise IndexError.
        """
        return Vector3(self)

    def to_vector4(self):
        """Return Vector4/Quaternion from Vector (self).

        Warning: length of Vector Must be 4. Or it will raise IndexError.
        """
        return Vector4(self)

    def to_matrix(self, size):
        """Return Matrix will specified size from Vector (self).

        Warning: vector Must have same length of number of rows * columns.
        Or it will raise IndexError.
        """
        return Matrix(matrix_from_vector(self, size))

    def clamp_values(self, min_value, max_value):
        """Clamp Vector."""
        self[:] = vector_clamp_values(self, min_value, max_value)

    def clamp_vectors(self, min_vector, max_vector):
        """Clamp Vector using vectors.

        Warning: in case vectors doesn't have same length.
        it will raise IndexError.
        """
        self[:] = vector_clamp_vectors(self, min_vector, max_vector)

    def normalize(self):
        """Normalizing Vector."""
        self[:] = vector_normalize(self)

    def direction_to(self, vector):
        """Return Normalized Vector of direction to a Vector.

        Warning: in case vectors doesn't have same length.
        it will raise IndexError.

        Examples:

        >>> point_v1 = Vector([10, 10])
        >>> point_v2 = Vector([1, 1])
        >>> direction_v1 = point_v1.direction_to(point_v2)
        >>> print(direction_v1, type(direction_v1).__name__)
        [0.7071067811865476, 0.7071067811865476] Vector
        >>> direction_v2 = point_v2.direction_to(point_v1)
        >>> print(direction_v2, type(direction_v2).__name__)
        [-0.7071067811865476, -0.7071067811865476] Vector
        >>> direction_v3 = point_v1.direction_to((100, -1))  # any sequence.
        >>> print(direction_v3, type(direction_v3).__name__)
        [-0.9926135178975278, 0.12131942996525341] Vector
        """
        return self.__class__(vector_direction(self, vector))

    def reflect_with(self, vector):
        """Return Reflect any Vector with Normal Vector.
        formula used for Reflect: v - 2(v·n)n.

        Warning: in case Vectors doesn't have same length.
        it will raise IndexError.

        Info: https://en.wikipedia.org/wiki/Reflection_(mathematics)

        Examples:

        >>> v1 = Vector([10, 2])
        >>> v2 = Vector([0.5, 0])
        >>> reflect_v1 = v1.reflect_with(v2)
        >>> print(reflect_v1, type(reflect_v1).__name__)
        [5.0, 2.0] Vector
        >>> reflect_v2 = v2.reflect_with(v1)
        >>> print(reflect_v2, type(reflect_v2).__name__)
        [-99.5, -20.0] Vector
        >>> reflect_v3 = v1.reflect_with((-3, 1.5))
        >>> print(reflect_v3, type(reflect_v3).__name__)
        [-152.0, 83.0] Vector
        """
        return self.__class__(vector_reflect_vector(self, vector))

    def midpoint_with(self, vector):
        """Return Midpoint between 2 Vectors (Must have same length).

        Warning: in case vectors doesn't have same length.
        it will raise IndexError.

        Warning: in case vector doesn't have same length.
        it will raise IndexError.

        Examples:

        >>> point_v1 = Vector([7, 9])
        >>> point_v2 = Vector([1, 2])
        >>> mid_point1 = point_v1.midpoint_with(point_v2)
        >>> print(mid_point1, type(mid_point1).__name__)
        [4.0, 5.5] Vector
        >>> mid_point2 = point_v2.midpoint_with(point_v1)
        >>> print(mid_point2, type(mid_point2).__name__)
        [4.0, 5.5] Vector
        >>> mid_point3 = point_v1.midpoint_with((-1, 2))  # any sequence.
        >>> print(mid_point3, type(mid_point3).__name__)
        [3.0, 5.5] Vector
        """
        return self.__class__(vector_midpoint(self, vector))

    def dot_product(self, *any_vectors):
        """Return Dot Product between Vectors (Must have same length).

        Examples:

        >>> v1 = Vector([7, 9])
        >>> v2 = Vector([0.5, 2])
        >>> print(v1.dot_product(v2))
        21.5
        >>> print(v2.dot_product(v1))
        21.5
        >>> print(v1.dot_product([-2, 0.5]))  # can work with any sequence
        -9.5
        >>> print(v1.dot_product(range(2)))  # yap range are Sequence :]
        9
        """
        return dot_product_vectors(self, *any_vectors)

    def distance_sq_to(self, to_v):
        """Return Square of Distance between 2 Vectors (Must have same length).

        Warning: in case Vectors don't have same length.
        it will raise IndexError.

        Examples:

        >>> v1 = Vector([1, 1])
        >>> v2 = Vector([-10, -10])
        >>> print(v1.distance_sq_to(v2))
        242
        >>> print(v2.distance_sq_to(v1))
        242
        >>> print(v1.distance_sq_to((10, 10)))  # can work with any sequence
        162
        >>> print(v1.distance_sq_to(range(10,12)))  # range also Sequence
        181
        """
        return distance_vectors_sq(self, to_v)

    def distance_to(self, to_v):
        """Return Distance to another Vector (Must have same length of self).

        Warning: in case Vectors don't have same length.
        it will raise IndexError.

        Examples:

        >>> v1 = Vector([1, 1])
        >>> v2 = Vector([-10, -10])
        >>> print(v1.distance_to(v2))
        15.556349186104045
        >>> print(v2.distance_to(v1))
        15.556349186104045
        >>> print(v1.distance_to((10, 10)))  # can work with any sequence
        12.727922061357855
        >>> print(v1.distance_to(range(10,12)))  # range also Sequence :]
        13.45362404707371
        """
        return distance_vectors(self, to_v)

    ## those just are alias for functions
    is_close_vector = is_vector_close_vector

    is_close_value = is_vector_close_value

    is_close_zero = is_vector_close_zero

    is_nan_or_inf = is_inf_or_nan = is_vector_nan_or_inf

    is_nan = is_vector_nan

    is_inf = is_vector_inf


class Vector2(Vector):
    """Vector For 2D (x, y).

    Examples:
    >>> V2 = Vector2([10, 20])
    >>> V2
    [x=10, y=20]
    >>> V = Vector([-2, 9.7])
    >>> V
    [-2, 9.7]
    >>> result1 = V + V2
    >>> print(result1, type(result1).__name__)  # ALWAYS SAME CLASS OF LEFT
    [8, 29.7] Vector
    >>> result2 = V2 + V
    >>> print(result2, type(result2).__name__)  # ALWAYS SAME CLASS OF LEFT
    [x=8, y=29.7] Vector2
    >>> result3 = V2 + V2 + V
    >>> print(result3, type(result3).__name__)  # ALWAYS SAME CLASS OF LEFT
    [x=18, y=49.7] Vector2
    >>> result4 = V2 + V + V2
    >>> print(result4, type(result4).__name__)  # ALWAYS SAME CLASS OF LEFT
    [x=18, y=49.7] Vector2
    >>> result5 = V + V2 + V2
    >>> print(result5, type(result5).__name__)
    [18, 49.7] Vector
    """
    VECTOR2_SPECIAL_STR = "[x=%s, y=%s]"
    # VECTOR2_SPECIAL_REPR  # not used

    def __init__(self, any_vector2=None, *args, **kwargs):
        """Create Instance of Vector2.

        Warning: ``any_vector2`` Must be Iterable of 2 Numbers (float or
        integer). Or it will raise IndexError.

        Note: if ``any_vector2`` is None Or not specified.
        Create Vector2 full of zero.
        """
        specific_length = 2
        if any_vector2:
            super(Vector2, self).__init__(any_vector2)
            check_is_length_obj(specific_length, self)
        else:
            super(Vector2, self).__init__(vector_zero(specific_length))

    def __str__(self):
        return self.VECTOR2_SPECIAL_STR % tuple(self)

    __repr__ = __str__

    def __format__(self, format_spec):
        return self.VECTOR2_SPECIAL_STR % tuple(
            map(lambda value: format(value, format_spec), self))

    #--------- Properties
    @property
    def x(self):
        """Return position Vector2 in X-axis."""
        return self[0]

    @x.setter
    def x(self, value):
        self[0] = value

    @property
    def x_int(self):
        """Return position Vector2 in X-axis as an integer."""
        return int(self.x)

    @property
    def y(self):
        """Return position Vector2 in Y-axis."""
        return self[1]

    @y.setter
    def y(self, value):
        self[1] = value

    @property
    def y_int(self):
        """Return position Vector2 in Y-axis as an integer."""
        return int(self.y)

    #--------- Methods
    def angle_with(self, vector2, center=None):
        """Return Angle (in radians range in [-pi, pi]) Between 2 Vector2 (x, y)
         based on ``center``.

        Warning: ``center`` Must not Equal To any ``v1`` or ``v2``.
         Or it will raise ValueError.

        Note: if ``center`` is None Or not specified. it will be [x=0, y=0].

        Note: output will return angle in radius between [-pi, pi].

        Examples:

        >>> v1 = Vector2((0, 1))
        >>> v2 = Vector2((1, 0))
        >>> c = Vector2((0.5, 0.5))
        >>> print(v1.angle_with(v2))
        -1.5707963267948966
        >>> print(v2.angle_with(v1))
        1.5707963267948966
        >>> print(v1.angle_with((10 ,10)))  # work with any sequence
        -0.7853981633974483
        >>> print(v1.angle_with(v2, center=c))
        3.141592653589793
        >>> print(v1.angle_with(v2, center=(-1, -1)))  # work with any sequence
        -0.6435011087932844
        """
        return angle_v2(self, vector2, center=center)

    def cross_product(self, vector2):
        """Cross Product Between 2 Vector2 (x, y).
        Return a Vector3 (First 2 Numbers are always zero 0).
        """
        return Vector3(cross_product_v2(self, vector2))


Point2D = Vector2


class Vector3(Vector):
    """Vector For 3D (x, y, z).

    Examples:

    >>> V3 = Vector3([10, 20, 30])
    >>> V3
    [x=10, y=20, z=30]
    >>> V = Vector([-2, 9.7, 0.2])
    >>> V
    [-2, 9.7, 0.2]
    >>> result1 = V - V3
    >>> print(result1, type(result1).__name__)  # ALWAYS SAME CLASS OF LEFT
    [-12, -10.3, -29.8] Vector
    >>> result2 = V3 - V
    >>> print(result2, type(result2).__name__)  # ALWAYS SAME CLASS OF LEFT
    [x=12, y=10.3, z=29.8] Vector3
    >>> result3 = V3 - V3 - V
    >>> print(result3, type(result3).__name__)  # ALWAYS SAME CLASS OF LEFT
    [x=2, y=-9.7, z=-0.2] Vector3
    >>> result4 = V3 - V - V3
    >>> print(result4, type(result4).__name__)  # ALWAYS SAME CLASS OF LEFT
    [x=2, y=-9.7, z=-0.1999999999999993] Vector3
    >>> result5 = V - V3 - V3
    >>> print(result5, type(result5).__name__)
    [-22, -30.3, -59.8] Vector
    """
    VECTOR3_SPECIAL_STR = "[x=%s, y=%s, z=%s]"
    # VECTOR3_SPECIAL_REPR  # not used

    def __init__(self, any_vector3=None, *args, **kwargs):
        """Create Instance of Vector3.

        Warning: ``any_vector3`` Must be Iterable of 3 Numbers (float or
        integer). Or it will raise IndexError.

        Note: if ``any_vector3`` is None Or not specified.
        Create Vector3 full of zero.
        """
        specific_length = 3
        if any_vector3:
            super(Vector3, self).__init__(any_vector3)
            check_is_length_obj(specific_length, self)
        else:
            super(Vector3, self).__init__(vector_zero(specific_length))

    def __str__(self):
        return self.VECTOR3_SPECIAL_STR % tuple(self)

    __repr__ = __str__

    def __format__(self, format_spec):
        return self.VECTOR3_SPECIAL_STR % tuple(
            map(lambda value: format(value, format_spec), self))

    #--------- Properties
    @property
    def x(self):
        """Return position Vector3 in X-axis."""
        return self[0]

    @x.setter
    def x(self, value):
        self[0] = value

    @property
    def x_int(self):
        """Return position Vector3 in X-axis as an integer."""
        return int(self.x)

    @property
    def y(self):
        """Return position Vector3 in Y-axis."""
        return self[1]

    @y.setter
    def y(self, value):
        self[1] = value

    @property
    def y_int(self):
        """Return position Vector3 in Y-axis as an integer."""
        return int(self.y)

    @property
    def z(self):
        """Return position Vector3 in Z-axis."""
        return self[2]

    @z.setter
    def z(self, value):
        self[2] = value

    @property
    def z_int(self):
        """Return position Vector3 in Z-axis as an integer."""
        return int(self.z)

    #--------- Methods
    def angle_with(self, vector3, center=None):
        """Return Angle Between 2 Vector3 (x, y, z) based on center.

        Warning: ``center`` Must not Equal To any ``v1`` or ``v2``.
         Or it will Raise ValueError.

        Note: ``center`` (by default None)
        | * if it's None or not specified. center will be [x=0, y=0, z=0].
        | * if it's specified use it (it should be any Vector2 (x, y, z)).

        Note: output will return angle in radius between [-pi, pi].

        Examples:

        >>> v1 = Vector3((0, 1, 0))
        >>> v2 = Vector3((1, 0, 1))
        >>> c = Vector3((0.5, 0.5, 0.5))
        >>> print(v1.angle_with(v2))
        1.5707963267948966
        >>> print(v2.angle_with(v1))
        1.5707963267948966
        >>> print(v1.angle_with((10, 10, 10)))  # work with any sequence
        0.9553166181245093
        >>> print(v1.angle_with(v2, center=c))
        3.141592653589793
        >>> print(v1.angle_with(v2, center=(-1, -1, -1)))  # work with any sequence
        0.6154797086703873
        """
        return angle_v3(self, vector3, center=center)

    def cross_product(self, vector3):
        """Cross Product Between 2 Vector3 (x, y, z). Return a Vector3."""
        return Vector3(cross_product_v3(self, vector3))


Point3D = Vector3


class Euler(Vector):
    """Euler Angles (yaw, pitch, roll) (all in radians).

    Note: this use Tait–Bryan Angles Only (no repeat axis).
    """
    EULER_SPECIAL_STR = "[yaw=%s, pitch=%s, roll=%s]"
    EULER_SPECIAL_REPR = "Euler(yaw=%s, pitch=%s, roll=%s, order=\"%s\")"

    def __init__(self, yaw_pitch_roll, order, *args, **kwargs):
        """Create Instance of Euler.

        Warning: ``yaw_pitch_roll`` Must be Iterable of 3 Numbers (float or
        integer) all in radians. Or it will raise IndexError.

        Warning: ``order`` must be string for order axis rotation for
        Euler Angles (a.k.a. Tait–Bryan angles) either uppercase or lowercase
        or mixed (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
        Or it will raise ValueError.
        """
        specific_length = 3
        if yaw_pitch_roll:
            super(Euler, self).__init__(yaw_pitch_roll)
            check_is_length_obj(specific_length, self)
        else:
            super(Euler, self).__init__(vector_zero(specific_length))
        order = order.upper()
        check_is_order_euler_supported(order)
        self.__order = order

    def __str__(self):
        return self.EULER_SPECIAL_STR % tuple(self)

    def __repr__(self):
        return self.EULER_SPECIAL_REPR % (self.yaw, self.pitch, self.roll,
                                          self.order)

    def __format__(self, format_spec):
        return self.EULER_SPECIAL_STR % tuple(
            map(lambda value: format(value, format_spec), self))

    #--------- Properties
    @property
    def order(self):
        """Order of axis rotation of Euler angles (Read Only) (Upper case)."""
        return self.__order

    @property
    def yaw(self):
        """Yaw in radians."""
        return self[0]

    @yaw.setter
    def yaw(self, value):
        self[0] = value

    @property
    def yaw_degrees(self):
        """Return Yaw in degrees (Read Only)."""
        return degrees(self.yaw)

    @property
    def pitch(self):
        """Return Pitch in radians."""
        return self[1]

    @pitch.setter
    def pitch(self, value):
        self[1] = value

    @property
    def pitch_degrees(self):
        """Return Pitch in degrees (Read Only)."""
        return degrees(self.pitch)

    @property
    def roll(self):
        """Return Roll in radians."""
        return self[2]

    @roll.setter
    def roll(self, value):
        self[2] = value

    @property
    def roll_degrees(self):
        """Return Roll in degrees (Read Only)."""
        return degrees(self.roll)

    #--------- Methods
    def change_order(self, new_order):
        """this will change Order of Euler angles (Tait–Bryan angles).

        Warning: ``new_order`` must be string for order axis rotation for
        Euler Angles (a.k.a. Tait–Bryan angles) either  uppercase or lowercase
        or mixed (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
        Or it will raise ValueError.
        """
        self[:] = euler_from_euler(self.yaw, self.pitch, self.roll, self.order,
                                   new_order)
        self.__order = new_order.upper()

    def to_matrix_3x3(self):
        """Return Matrix 3x3 from Euler Angles (self).

        Warning: Be Careful about Gimbal Lock.
        """
        return Matrix_3x3(
            matrix_3x3_from_euler(self.yaw, self.pitch, self.roll, self.order))

    def to_quaternion(self):
        """Return Quaternion (a.k.a. Vector4) from Euler Angles (self)."""
        return Vector4(
            quaternion_from_euler(self.yaw, self.pitch, self.roll, self.order))

    def to_axis_angle(self):
        """Return to Axis (Vector3) and angle from Euler Angles (self).

        Warning: Be Careful about Gimbal Lock.
        """
        v, angle = axis_angle_from_euler(self.yaw, self.pitch, self.roll,
                                         self.order)
        return Vector3(v), angle

    def from_matrix_3x3(self, matrix_3x3):
        """Convert Any Matrix (3x3) To Euler Angles (yaw, pitch, roll).

        Note: ``yaw`` and ``roll`` will be between [-pi, pi],
        and ``pitch`` will be between [-pi/2, pi/2].
        """
        self[:] = euler_from_matrix_3x3(matrix_3x3, self.order)

    def from_quaternion(self, quaternion):
        """Convert Quaternion (a.k.a. Vector4 (x, y, z, w)) To Euler angles.

        Warning: be Careful about ZeroDivision if ``quaternion`` Equal To 0.

        Note: both of ``yaw`` and ``roll`` will be between [-pi, pi],
        and ``pitch`` will be between [-pi/2, pi/2].
        """
        self[:] = euler_from_quaternion(quaternion, self.order)

    def from_axis_angle(self, axis, angle):
        """Convert Axis (x, y, z) and angle (in radians) To Euler angles.

        Warning: be Careful about ZeroDivision in case ``axis`` Equal To 0.

        Note: both of ``yaw`` and ``roll`` will be between [-pi, pi],
        and ``pitch`` will be between [-pi/2, pi/2].
        """
        self[:] = euler_from_axis_angle(axis, angle, self.order)

    def from_euler(self, yaw, pitch, roll, input_order):
        """Convert Euler Angles from Euler Angles with specific order.

        Warning: all of input ``yaw`` and ``pitch`` and ``roll`` all in radians.
         also be Careful about Gimbal Lock.

        Warning: ``input_order`` must be string for order axis rotation for
        Euler Angles (a.k.a. Tait–Bryan angles) either uppercase or lowercase
        or mixed (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX','zyx', 'Zyx', etc...).
        Or it will raise ValueError.
        """
        self[:] = euler_from_euler(yaw, pitch, roll, input_order, self.order)


class Vector4(Vector):
    """Vector For 4D Also known as Quaternion (x, y, z, w).

    Examples:

    >>> V4 = Vector4([10, 20, 30, 40])
    >>> V4
    [x=10, y=20, z=30, w=40]
    >>> V = Vector([-2, 0.7, 0.2, -0.8])
    >>> V
    [-2, 0.7, 0.2, -0.8]
    >>> result1 = V * V4
    >>> print(result1, type(result1).__name__)  # ALWAYS SAME CLASS OF LEFT
    [-20, 14.0, 6.0, -32.0] Vector
    >>> result2 = V4 * V
    >>> print(result2, type(result2).__name__)  # ALWAYS SAME CLASS OF LEFT
    [x=-20, y=14.0, z=6.0, w=-32.0] Vector4
    >>> result3 = V4 * V4
    >>> print(result3, type(result3).__name__)
    [x=100, y=400, z=900, w=1600] Vector4
    """
    VECTOR4_SPECIAL_STR = "[x=%s, y=%s, z=%s, w=%s]"

    # VECTOR4_SPECIAL_REPR  # not used

    def __init__(self, any_vector4=None):
        """Create Instance of Vector4.

        Warning: ``any_vector4`` Must be Iterable of 4 Numbers (float or
         integer). Or it will raise IndexError.

        Note: if ``any_vector4`` is None Or not specified.
        Create Vector4 full of zero.
        """
        specific_length = 4
        if any_vector4:
            super(Vector4, self).__init__(any_vector4)
            check_is_length_obj(specific_length, self)
        else:
            super(Vector4, self).__init__(vector_zero(specific_length))

    def __str__(self):
        return self.VECTOR4_SPECIAL_STR % tuple(self)

    __repr__ = __str__

    def __format__(self, format_spec):
        return self.VECTOR4_SPECIAL_STR % tuple(
            map(lambda value: format(value, format_spec), self))

    #--------- Properties
    @property
    def x(self):
        """Return position Vector4 in X-axis."""
        return self[0]

    @x.setter
    def x(self, value):
        self[0] = value

    @property
    def x_int(self):
        """Return position Vector4 in X-axis as an integer."""
        return int(self.x)

    @property
    def y(self):
        """Return position Vector4 in Y-axis."""
        return self[1]

    @y.setter
    def y(self, value):
        self[1] = value

    @property
    def y_int(self):
        """Return position Vector4 in Y-axis as an integer."""
        return int(self.y)

    @property
    def z(self):
        """Return position Vector4 in Z-axis."""
        return self[2]

    @z.setter
    def z(self, value):
        self[2] = value

    @property
    def z_int(self):
        """Return position Vector4 in Z-axis as an integer."""
        return int(self.z)

    @property
    def w(self):
        """Return position Vector4 in W-axis."""
        return self[3]

    @w.setter
    def w(self, value):
        self[3] = value

    @property
    def w_int(self):
        """Return position Vector4 in W-axis as an integer."""
        return int(self.w)

    #--------- Methods
    def mul_quaterion(self, other):
        """Return result of Multiplication between 2 Quaternion (Vector4)."""
        return Vector4(quaternion_multiply(self, other))

    def identity(self):
        """Identity the Quaternion (a.k.a. Vector4)."""
        self[:] = quaternion_identity()

    def opposite(self):
        """opposite rotation of Quaternion/Vector4 (-x, -y, -z, w)."""
        self[:] = quaternion_opposite(self)

    def to_axis_angle(self):
        """Return axis (Vector3) and angle (in radians[0, 2*pi])
        from Quaternion (a.k.a. Vector4) (self).
        """
        v, angle = axis_angle_from_quaternion(self)
        return Vector3(v), angle

    def to_euler(self, order):
        """Return Euler Angles from Quaternion (a.k.a. Vector4).

        Warning: be Careful about ZeroDivision in case Quaternion Equal To 0.

        Warning: ``order`` must be string for order axis rotation for
        Euler angles (a.k.a. Tait–Bryan angles) either uppercase or
        lowercase or mixed (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx',
        etc...). or it will raise ValueError.

        Note: in the output both of ``yaw`` and ``roll`` are between [-pi, pi],
        and ``pitch`` is between [-pi/2, pi/2].
        """
        return Euler(euler_from_quaternion(self, order), order)

    def to_matrix_3x3(self):
        """Return Matrix (3x3) from Quaternion (a.k.a. Vector4).

        Warning: Be CAREFUL with ZeroDivision (in case Quaternion Equal To 0).
        """
        return Matrix_3x3(matrix_3x3_from_quaternion(self))

    def from_axis_angle(self, axis, angle):
        """Convert axis (x, y, z) and angle (in radians) To Quaternion."""
        self[:] = quaternion_from_axis_angle(axis, angle)

    def from_euler(self, yaw, pitch, roll, order):
        """Convert Euler angles (yaw, pitch, roll) (all in radians) To
        Quaternion.

        Warning: ``order`` must be string for order axis rotation for
        Euler angles (a.k.a. Tait–Bryan angles) either uppercase or lowercase
        or mixed (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
        Or it will raise ValueError.
        """
        self[:] = quaternion_from_euler(yaw, pitch, roll, order)

    def from_matrix_3x3(self, matrix_3x3):
        """Convert a Matrix (3x3) To Quaternion."""
        self[:] = quaternion_from_matrix_3x3(matrix_3x3)


Quaternion = Point4D = Vector4


class Matrix(FixList):
    """Any Matrix NxM (rows x columns).
    Matrix should be like: [[a0_0, a0_1, ..., a0_M], ..., [aN_0, ...,aN_M]]
    """

    def __init__(self, iterable_vectors, *args, **kwargs):
        super(Matrix, self).__init__(map(lambda v: list(v), iterable_vectors))

    def __str__(self):
        return string_matrix(str(self._data))

    __repr__ = __str__

    def __format__(self, format_spec):
        return string_format_matrix(self._data, format_spec)

    def __getitem__(self, index):
        _item = matrix_getitem(self._data, index)
        if isinstance(index, tuple):
            if isinstance(index[0], int):
                if isinstance(_item, Iterable):
                    return Vector(_item)
                return _item
            return Matrix(_item)
        elif isinstance(index, slice):
            return Matrix(_item)
        return Vector(_item)

    def __setitem__(self, index, new_value):
        matrix_setitem(self._data, index, new_value)

    def __getattr__(self, name):
        if re.match(MATRIX_PATTERN_ATTRIB, name):
            length_letter = len(MATRIX_START_LETTER_ATTRIB)
            underscore_index = name.find("_", length_letter)
            if underscore_index != -1:
                first_index = int(name[length_letter:underscore_index])
                second_index = int(name[underscore_index + 1:])  # +1 for `_`
                return self[first_index][second_index]
            raise AttributeError(EM_WRONG_MATRIX_PATTERN_ATTRIB % name)
        raise AttributeError(EM_NO_ATTRIBUTE % (self.__class__.__name__, name))

    def __setattr__(self, name, value):
        if re.match(MATRIX_PATTERN_ATTRIB, name):
            length_letter = len(MATRIX_START_LETTER_ATTRIB)
            underscore_index = name.find("_", length_letter)
            if underscore_index != -1:
                first_index = int(name[length_letter:underscore_index])
                second_index = int(name[underscore_index + 1:])  # +1 for `_`
                self[first_index][second_index] = value
                return None
            raise AttributeError(EM_WRONG_MATRIX_PATTERN_ATTRIB % name)
        return super(Matrix, self).__setattr__(name, value)

    #--------- Operation
    def method_add(self, other):
        """Addition between 2 Matrices. (all must have same sizes)."""
        if is_matrix(other):
            return self.__class__(matrix_add_matrices(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Addition", self.__class__.__name__, type(other)))

    def method_sub(self, other):
        """Subtraction between 2 Matrices. (all must have same sizes)."""
        if is_matrix(other):
            return self.__class__(matrix_sub_matrices(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Subtraction", self.__class__.__name__, type(other)))

    def method_mul(self, other, reverse=False):
        """Multiplication between Matrix and Other.

        Warning: ``other`` Must be either Number (float or integer) Or Vector
        (Sequence of Numbers) Or Matrix (Sequence of Vectors).
        in case if it wrong type it will raise TypeError.

        Warning: ``other`` in case if it's Number or Vector
        And ``reverse`` is False not specified.
        Or it will raise NotImplementedError.

        Note: if ``reverse`` is False the operation order will be
        (matrix * other). Otherwise, the operation order will be
        (other * matrix).
        """
        if is_number(other):
            if reverse:
                return Matrix(matrix_mul_value(other, self))
            raise NotImplementedError("NOT IMPLEMENTED for matrix * value")
        elif is_vector(other):
            if reverse:
                return Vector(matrix_mul_vector(other, self))
            raise NotImplementedError("NOT IMPLEMENTED for matrix * vector")
        elif is_matrix(other):
            if reverse:
                return Matrix(matrix_mul_matrix(other, self))
            return Matrix(matrix_mul_matrix(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "Multiplication", self.__class__.__name__, type(other)))

    def method_truediv(self, other, reverse=False):
        """True Division between 2 Matrices.

        Note: if ``reverse`` is False the operation order will be
        (matrix / other). Otherwise, the operation order will be
        (other / vector).
        """
        if is_matrix(other):
            if reverse:
                return self.__class__(matrix_truediv_matrix(other, self))
            return self.__class__(matrix_truediv_matrix(self, other))
        raise TypeError(EM_UNSUPPORTED_TYPE_OPERATION % (
            "True Division", self.__class__.__name__, type(other)))

    def method_round(self, ndigits=None):
        """Return Round Matrix."""
        return self.__class__(matrix_round(self, ndigits=ndigits))

    def method_ceil(self):
        """Return Ceil of Matrix."""
        return self.__class__(matrix_ceil(self))

    def method_floor(self):
        """Return Floor of Matrix."""
        return self.__class__(matrix_floor(self))

    def method_trunc(self):
        """Return Truncates Matrix."""
        return self.__class__(matrix_trunc(self))

    def __add__(self, other):
        try:
            return self.method_add(other)
        except TypeError:
            return NotImplemented

    __radd__ = method_add

    def __sub__(self, other):
        try:
            return self.method_sub(other)
        except TypeError:
            return NotImplemented

    __rsub__ = method_sub

    def __mul__(self, other):
        try:
            return self.method_mul(other)
        except TypeError:
            return NotImplemented

    def __rmul__(self, other):
        return self.method_mul(other, reverse=True)

    def __truediv__(self, other):
        try:
            return self.method_truediv(other)
        except TypeError:
            return NotImplemented

    def __rtruediv__(self, other):
        return self.method_truediv(other, reverse=True)

    __round__ = method_round
    __ceil__ = method_ceil
    __floor__ = method_floor
    __trunc__ = method_trunc

    #--------- Property
    @property
    def num_rows(self):
        """Return integer Number of number rows (Read Only)."""
        return len(self)

    @property
    def num_columns(self):
        """Return integer Number of number columns (Read Only)."""
        return len(self[0])

    @property
    def size(self):
        """Return Size of Matrix NxM (rows x columns) (Read Only)."""
        return self.num_rows, self.num_columns

    @property
    def is_size_square(self):
        """Return True if number of row Equal To number of columns.
        Otherwise, Return False.
        """
        return self.num_rows == self.num_columns

    @property
    def transpose(self):
        """Return transposed Matrix."""
        return self.__class__(matrix_transpose(self))

    @property
    def trace(self):
        """Return trace of any Matrix."""
        return trace_matrix(self)

    @property
    def determinant(self):
        """Return determinant of any square Matrix NxN (Rows x Columns).

        Warning: if Matrix is NOT a Square Matrix NxN. it will raise ValueError.
        """
        return determinant_matrix(self)

    #--------- Methods
    def to_vector(self):
        """Return Vector after Convert Matrix to Vector."""
        return Vector(vector_from_matrix(self))

    def to_matrix(self):
        """Convert to Matrix.

        Note: this methods for child classes (subclasses).
        """
        return Matrix((x for x in v) for v in self)

    def to_matrix_2x2(self):
        """Convert to Matrix 2x2.

        Warning: size of Matrix Must be (2x2). Or it will raise ValueError.
        """
        return Matrix_2x2((x for x in v) for v in self)

    def to_matrix_3x3(self):
        """Convert to Matrix 3x3.

        Warning: size of Matrix Must be (3x3). Or it will raise ValueError.
        """
        return Matrix_3x3((x for x in v) for v in self)

    def to_matrix_4x4(self):
        """Convert to Matrix 4x4.

        Warning: size of Matrix Must be (4x4). Or it will raise ValueError.
        """
        return Matrix_4x4((x for x in v) for v in self)

    def clamp_values(self, min_value, max_value):
        """Clamp Matrix."""
        self[:, :] = matrix_clamp_values(self, min_value, max_value)

    def clamp_vectors(self, min_vector, max_vector):
        """Clamp Matrix using vectors."""
        self[:, :] = matrix_clamp_vectors(self, min_vector, max_vector)

    def clamp_matrices(self, min_matrix, max_matrix):
        """Clamp Matrix using matrices."""
        self[:, :] = matrix_clamp_matrices(self, min_matrix, max_matrix)

    def identity(self):
        """identity Matrix NxM (Rows x Columns)."""
        self[:, :] = ((int(i == j) for j in range(self.num_columns))
                      for i in range(self.num_rows))

    def adjugate(self):
        """adjugate The square Matrix NxN (Rows x Columns).

        Warning: if Matrix is NOT a Square Matrix NxN. it will raise ValueError.
        """
        self[:, :] = matrix_adjugate(self)

    def inverse(self):
        """inverse The square Matrix NxN (Rows x Columns).

        Warning: if matrix is singular (don't have inverse) that is case its
        determinant is Equal To 0. it will raise ValueError.
        """
        self[:, :] = matrix_inv(self)


class Matrix_2x2(Matrix):
    """Any Matrix (2x2) (Rows x Columns).
    Matrix should be like: [[a0_0, a0_1], [a1_0, a1_1]]
    """

    def __init__(self, any_matrix_2x2=None, *args, **kwargs):
        """Create Instance of Matrix_2x2.

        Warning: size of ``any_matrix_2x2`` Must be (2x2).
        Or it will raise IndexError.

        Note: if ``any_matrix_2x2`` is None or not specified.
        Create Matrix 2x2 full of zero.
        """
        specific_size = (2, 2)
        if any_matrix_2x2:
            super(Matrix_2x2, self).__init__(any_matrix_2x2)
            check_is_size_matrix(specific_size, self)
        else:
            super(Matrix_2x2, self).__init__(matrix_zero(specific_size))

    def from_scale(self, scale_v2):
        """Make identity Matrix (2x2) with scale."""
        self[:, :] = matrix_2x2_from_scale(scale_v2)

    def from_direction_scale(self, direction_v2, scale):
        """Make scaling Matrix (2x2) from direction and scale."""
        self[:, :] = matrix_2x2_from_direction_scale(direction_v2, scale)


class Matrix_3x3(Matrix):
    """Any Matrix (3x3) (Rows x Columns).
    Matrix should be like:
    [[a0_0, a0_1, a0_2],
    [a1_0, a1_1, a1_2],
    [a2_0, a2_1, a2_2]]
    """

    def __init__(self, any_matrix_3x3=None, *args, **kwargs):
        """Create Instance of Matrix_3x3.

        Warning: size of ``any_matrix_3x3`` Must be (3x3).
        Or it will raise IndexError.

        Note: if ``any_matrix_3x3`` is None or not specified.
        Create Matrix 3x3 full of zero.
        """
        specific_size = (3, 3)
        if any_matrix_3x3:
            super(Matrix_3x3, self).__init__(any_matrix_3x3)
            check_is_size_matrix(specific_size, self)
        else:
            super(Matrix_3x3, self).__init__(matrix_zero(specific_size))

    #--------- Methods
    def x_rotation_it(self, angle, transpose=False):
        """Make Matrix (3x3) from Angle (in radians) rotation in X-axis.

        Note: if ``transpose`` is False (default), result will be:
         [[1,         0,          0],
          [0, cos_angle, -sin_angle],
          [0, sin_angle,  cos_angle]]
        if ``transpose`` is True, Return transpose of it.
        """
        self[:, :] = matrix_3x3_from_x_rotation(angle, transpose=transpose)

    def from_y_rotation(self, angle, transpose=False):
        """Make Matrix (3x3) from Angle (in radians) rotation in Y-axis.

        Note: if ``transpose`` is False (default), result will be:
         [[ cos_angle,  0,  sin_angle],
          [         0,  1,          0],
          [-sin_angle,  0,  cos_angle]]
        if ``transpose`` is True, Return transpose of it.
        """
        self[:, :] = matrix_3x3_from_y_rotation(angle, transpose=transpose)

    def from_z_rotation(self, angle, transpose=False):
        """Make Matrix (3x3) from Angle (in radians) rotation in Z-axis.

        Note: if ``transpose`` is False (default), result will be:
         [[cos_angle, -sin_angle,  0],
         [sin_angle,  cos_angle,  0],
         [        0,          0,  1]]
        if ``transpose`` is True, Return transpose of it.
        """
        self[:, :] = matrix_3x3_from_z_rotation(angle, transpose=transpose)

    def from_euler(self, yaw, pitch, roll, order):
        """Make Matrix (3x3) from Euler Angles (yaw, pitch, roll).

        Warning: ``yaw`` and ``pitch`` and ``roll`` all in radians.
        also be Careful about Gimbal Lock.

        Warning: ``order`` must be string for order axis rotation for Euler angles
        (a.k.a. Tait–Bryan angles) either uppercase or lowercase or mixed
        (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
        or it will raise ValueError.
        """
        self[:, :] = matrix_3x3_from_euler(yaw, pitch, roll, order)

    def from_axis_angle(self, axis, angle):
        """Make Matrix (3x3) from Axis with Angle (in radians)."""
        self[:, :] = matrix_3x3_from_axis_angle(axis, angle)

    def from_quaternion(self, quaternion):
        """Make Matrix (3x3) from Quaternion (x, y, z, w)."""
        self[:, :] = matrix_3x3_from_quaternion(quaternion)

    def from_scale(self, scale_v3):
        """Make an identity Matrix with scale."""
        self[:, :] = matrix_3x3_from_scale(scale_v3)

    def from_direction_scale(self, direction_v3, scale):
        """Make scaling Matrix (3x3) from direction and scale."""
        self[:, :] = matrix_3x3_from_direction_scale(direction_v3, scale)


class Matrix_4x4(Matrix):
    """Any Matrix (4x4) (Rows x Columns).
    Matrix should be like:
    [[a0_0, a0_1, a0_2, a0_3],
    [a1_0, a1_1, a1_2, a1_3],
    [a2_0, a2_1, a2_2, a2_3],
    [a3_0, a3_1, a3_2, a3_3]]
    """

    def __init__(self, any_matrix_4x4=None, *args, **kwargs):
        """Create Instance of Matrix_4x4.

        Warning: size of ``any_matrix_4x4`` Must be (4x4).
        Or it will raise IndexError.

        Note: ``any_matrix_4x4`` (by default None)
        | * if it's None or not specified Create Empty Matrix 4x4 (full of zero)
        | * if it's specified Create Matrix 4x4 from it.
        """
        specific_size = (4, 4)
        if any_matrix_4x4:
            super(Matrix_4x4, self).__init__(any_matrix_4x4)
            check_is_size_matrix(specific_size, self)
        else:
            super(Matrix_4x4, self).__init__(
                matrix_zero(specific_size))

    #--------- Methods
    def look_at(self, eye, target, up, transpose=False):                                                                                                                                            # look at me :]. I am here ^-^
        """Make View Matrix (4x4) according to OpenGL standards.

        Note: if ``transpose`` is True, Return transpose of OpenGL standards.
        """
        self[:, :] = matrix_4x4_look_at(eye, target, up, transpose=transpose)

    def from_orthogonal_projection_bounds(self, left, right, bottom, top,
                                          near, far, transpose=False):
        """Make Orthogonal Projection Matrix (4x4) with specified bounds.

        Warning: ``left`` Must be Less Than ``right``,
        ``bottom`` Must be Less Than ``top``,
        ``near`` Must be Less Than ``far``, Or it will raise ValueError.

        Note: if ``transpose`` is False (default), result will be:
        A = 2 / (right - left); B = 2 / (top - bottom);
        C = -2 / (far - near); D = (right + left) / (right - left);
        E = (top + bottom) / (top - bottom); F = (far + near) / (far - near);
         [[A, 0, 0, 0],
         [0, B, 0, 0],
         [0, 0, C, 0],
         [D, E, F, 1]]
        if ``transpose`` is True, transpose of it.
        """
        self[:, :] = matrix_4x4_orthogonal_projection_bounds(
            left, right, bottom, top, near, far, transpose=transpose)

    def from_perspective_projection_bounds(self, left, right, bottom, top, near, far,
                                           transpose=False):
        """Make perspective projection Matrix (4x4) using the specified bounds.

        Warning: left Must be Less Than right, bottom Must be Less Than top,
        near Must be Less Than far, Or it will raise ValueError.

        Note: if ``transpose`` is False (default), result will be:
        A = 2*near/(right-left); B = 2*near/(top-bottom);
        C = (right+left)/(right-left); D = (top+bottom)/(top-bottom);
        E = -(far+near)/(far-near); F = -2*far*near/(far-near);
         [[A, 0, 0, 0],
         [0, B, 0, 0],
         [C, D, E, -1],
         [0, 0, F, 0]]
        if ``transpose`` is True, transpose of it.
        """
        self[:, :] = matrix_4x4_perspective_projection_bounds(
            left, right, bottom, top, near, far, transpose=transpose)

    def from_perspective_projection(self, angle, aspect, near, far, transpose=False):
        """Make perspective projection Matrix (4x4).

        Warning: near Must be Less Than far. Or it will raise ValueError.

        Note: angle in radians.

        Note: if ``transpose`` is False (default), result will be:
        A = 1 / (tan(angle/2) * aspect); B = 1 / tan(angle/2);
        C = 1 / (2*near*tan(angle/2)*aspect); D = 1 / (2 * near * tan(angle/2));
        E = -(far + near) / (far - near); F = -(2 * far * near) / (far - near);
         [[A, 0, 0, 0],
         [0, B, 0, 0],
         [C, D, E, -1],
         [0, 0, F, 0]]
        if ``transpose`` is True, transpose of it.
        """
        self[:, :] = matrix_4x4_perspective_projection(
            angle, aspect, near, far, transpose=transpose)

    def from_translation(self, translation_v3, transpose=False):
        """Make identity Matrix (4x4) with the translation.

        Note: if ``transpose`` is False (default), result will be:
         [[1, 0, 0, 0],
         [0, 1, 0, 0],
         [0, 0, 1, 0],
         [translation[0], translation[1], translation[2], 1]]
        if ``transpose`` is True, just transpose of it.
        """
        self[:, :] = matrix_4x4_from_translation(
            translation_v3, transpose=transpose)
