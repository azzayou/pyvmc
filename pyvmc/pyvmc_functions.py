#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Functions for most Operation and Comparison for Vectors and Matrices.
also for Backwards-Compatibility of math function and builtins classes.
and for checks and collision detection. and more...

Info: for Enable or Disable Backwards-Compatibility please check functions:
`_math_backward_compatibility` and `_builtin_backward_compatibility`.

Info: Quaternion order is (x, y, z, w).

Info: Euler angles Support Tait–Bryan Angles Only (no repeat axis)
and it's follow this order ``yaw`` and ``pitch`` and ``roll``.

Info: Vector is Sequence of Numbers (float or integer).

Info: Matrix is Sequence of Sequences of Numbers (float or integer).
Or in other Word Sequence of Vectors.

Info: ``yaw`` and ``pitch`` and ``roll`` is equivalent
to ``Heading`` and ``Attitude`` and ``Bank`` also equivalent
to ``α`` (φ) and ``β`` (θ) and ``γ`` (ψ) . (it's just different name :D).
"""

#--- Enable Feature Python
from __future__ import division

#--- Import Python library
import math  # for: cos, acos, sin, asin, tan, atan2, copysign, isinf, isnan,
# ceil, floor, trunc, factorial

try:  # use `__import__` for avoid warning from type checkers and IDEs
    builtins_module = __import__("builtins")
except ImportError:  # fall back to Python 2
    builtins_module = __import__("__builtin__")

try:  # use `__import__` for avoid warning from type checkers and IDEs
    collections_module = __import__("collections.abc")
    Sequence = collections_module.abc.Sequence
    Iterable = collections_module.abc.Iterable
except ImportError:  # fall back to Python 2
    collections_module = __import__("collections")
    Sequence = collections_module.Sequence
    Iterable = collections_module.Iterable

# classes only for backwards-compatibility: zip, map, enumerate, range, sentinel
# functions.

Numbers_Tuple = (float, int)
AnyIndex_Tuple = (int, slice)
EulerAnglesOrders = ["XYZ", "XZY", "YXZ", "YZX", "ZXY", "ZYX"]

e = 2.718281828459045
pi = 3.141592653589793
tau = 6.283185307179586
epsilon = 1e-15
inf = float('inf')
nan = float('nan')

# Info: `EM` / `em` stand for ``Error Message``
EM_UNSUPPORTED_EULER_ORDER = (
 "Support Tait–Bryan Angles Only like one of {},".format(str(EulerAnglesOrders))
 + " But Not %s")
EM_NOT_TUPLE_INDEX = "Expect tuple of 2 index (integers or/and slices), got: %s"
EM_WRONG_SIZE_MATRIX = "Expect size of matrix be (%ix%i)."
EM_WRONG_LENGTH_OBJ = "Expect length of object be %i."
EM_NOT_SQUARE_MATRIX = "Expect square of matrix NxN."
EM_NOT_SAME_LENGTH = "Expect all object has same length."
EM_ZERO_DIVISION = "Division By Zero."
EM_ZERO_MOD = "Modulo By Zero."
# EM_ZERO_POW_ZERO = "Undefined Zero Power of Zero"  # not used


#------------------------------ Check Functions --------------------------------
def check_is_order_euler_supported(order):
    """Check if order for Euler angles is Supported. if it is Return it.
    Otherwise, Raise ValueError.
    """
    if order not in EulerAnglesOrders:
        raise ValueError(EM_UNSUPPORTED_EULER_ORDER % order)
    return order


def check_is_tuple_index(index):
    """Check if index is a Tuple of 2 integer Or/And slices. if it is Return it.
    Otherwise, Raise IndexError.
    """
    if any(not isinstance(x, AnyIndex_Tuple) for x in index) or len(index) != 2:
        raise IndexError(EM_NOT_TUPLE_INDEX % str(index))
    return index


def check_is_size_matrix(expected_size, any_matrix):
    """Check if Matrix has same size as expected. if it is Return the size.
    Otherwise, Raise IndexError.
    """
    num_r, num_c = expected_size
    if any(num_c != len(r) for r in any_matrix) or len(any_matrix) != num_r:
        raise IndexError(EM_WRONG_SIZE_MATRIX % (num_r, num_c))
    return num_r, num_c


def check_is_length_obj(expected_length, sized_obj, *sized_objects):
    """Check if all object has same length as expected. if it is Return length.
    Otherwise, Raise IndexError.
    """
    if expected_length != len(sized_obj):
        raise IndexError(EM_WRONG_LENGTH_OBJ % expected_length)
    if sized_objects:
        if any(expected_length != len(obj) for obj in sized_objects):
            raise IndexError(EM_WRONG_LENGTH_OBJ % expected_length)
    return expected_length


def check_is_square_matrix(any_matrix):
    """Check if Matrix is Square Matrix. if it is Return number of row/column.
    Otherwise, Raise IndexError.
    """
    num_row = len(any_matrix)
    if any(num_row != len(row) for row in any_matrix):
        raise IndexError(EM_NOT_SQUARE_MATRIX)
    return num_row


#--------------------------- Backwards-Compatibility ----------------------------
def _builtin_backward_compatibility(type_or_class):
    """Return builtin class (has same name of giving argument) if it has all
    functionality in new Python implementation.
    Otherwise, Return giving argument (class/type).

    Warning: ``type_or_class`` Must be a class/type. Or it will raise TypeError.

    Note: if in global scope define variable called ``PYVMC_FORCE_BUILTIN``.
    if it's value is True. Force to return builtins or None if it doesn't exist.
    if it's value is False. Force to return giving argument (class/type).
    if it's value is None, or it's not defined. function will behave normally.
    """
    #---- check
    if not isinstance(type_or_class, type):
        raise TypeError("Expect Type or Class Not `%s`." % str(type_or_class))
    #---- end check
    name_class = type_or_class.__name__
    #---- config
    __force_builtin = globals().get("PYVMC_FORCE_BUILTIN", None)
    if __force_builtin is not None:
        if __force_builtin:
            return getattr(builtins_module, name_class, None)
        return type_or_class
    #---- end config
    if (((name_class == "zip") or (name_class == "map"))
            and hasattr(builtins_module, name_class)):
        import inspect
        builtin_class = getattr(builtins_module, name_class)
        class_kwargs = inspect.getfullargspec(builtin_class).kwonlyargs
        lst_kwargs = ["strict"]
        if all((kw in class_kwargs) for kw in lst_kwargs):
            return builtin_class
    elif (((name_class == "enumerate") or (name_class == "range"))
            and hasattr(builtins_module, name_class)):
        builtin_class = getattr(builtins_module, name_class)
        if isinstance(builtin_class, type):
            return builtin_class
    elif (name_class == "sentinel") and hasattr(builtins_module, name_class):
        return getattr(builtins_module, name_class)
    return type_or_class


@_builtin_backward_compatibility
class zip(object):
    _NOT_BUILTIN = object()
    """DON'T MODIFY THIS VALUE. THIS FOR CHECK ONLY."""

    def __new__(cls, *iterables, **kwargs):
        """Return Iterator of n-length tuples,
        where n is the number of iterables passed as positional arguments.
        The i-th element in every tuple comes from the i-th iterable argument.
        This continues until the shortest argument is exhausted.

        If `strict` is true and one of the arguments is exhausted before the others,
        raise a ValueError.

        Info: added for backwards-compatibility.

        Examples:

        >>> list(zip('abcdefg', range(3), range(4)))
        [('a', 0, 0), ('b', 1, 1), ('c', 2, 2)]
        """
        instance = object.__new__(cls)
        instance.__iterators = tuple(iter(item) for item in iterables)
        instance.__strict = kwargs.get("strict", False)
        return instance

    def __iter__(self):
        stop = object()
        tuple_items = tuple(next(item, stop) for item in self.__iterators)
        while all((x is not stop) for x in tuple_items):
            #---- check
            if self.__strict and (stop in tuple_items):
                raise ValueError("Not all arguments have same length.")
            #---- end check
            yield tuple_items
            tuple_items = tuple(next(item, stop) for item in self.__iterators)

    def __next__(self):
        stop = object()
        tuple_items = tuple(next(item, stop) for item in self.__iterators)
        if stop in tuple_items:
            if self.__strict:
                raise ValueError("Not all arguments have same length.")
            raise StopIteration
        return tuple_items


@_builtin_backward_compatibility
class map(object):
    _NOT_BUILTIN = object()
    """DON'T MODIFY THIS VALUE. THIS FOR CHECK ONLY."""

    def __new__(cls, func, *iterables, **kwargs):
        """Return Iterator that computes the function using arguments from each
        of the iterables. Stops when the shortest iterable is exhausted.

        If `strict` is true and one of the arguments is exhausted before the others,
        raise a ValueError.

        Info: added for backwards-compatibility.

        Examples:

        >>> list(map(lambda x: x**2, range(10, 15)))
        [100, 121, 144, 169, 196]
        >>> list(map(lambda x1, x2: x1 + x2, [-9, 2.5, 10], range(4)))
        [-9, 3.5, 12]
        """
        instance = object.__new__(cls)
        instance.__func = func
        instance.__iterators = tuple(iter(item) for item in iterables)
        instance.__strict = kwargs.get("strict", False)
        return instance

    def __iter__(self):
        stop = object()
        tuple_items = tuple(next(item, stop) for item in self.__iterators)
        while all((x is not stop) for x in tuple_items):
            #---- check
            if self.__strict and (stop in tuple_items):
                raise ValueError("Not all arguments have same length.")
            #---- end check
            yield self.__func(*tuple_items)
            tuple_items = tuple(next(item, stop) for item in self.__iterators)

    def __next__(self):
        stop = object()
        tuple_items = tuple(next(item, stop) for item in self.__iterators)
        if stop in tuple_items:
            if self.__strict:
                raise ValueError("Not all arguments have same length.")
            raise StopIteration
        return self.__func(*tuple_items)


@_builtin_backward_compatibility
class enumerate(object):
    _NOT_BUILTIN = object()
    """DON'T MODIFY THIS VALUE. THIS FOR CHECK ONLY."""

    def __new__(cls, iterable, start=0):
        """Return an enumerate object.

        iterable: an object supporting iteration.
        The enumerate object yields pairs containing a count from start,
        which defaults to zero and a value yielded by the iterable argument.
        enumerate is useful for obtaining an indexed list:
        (0, seq[0]), (1, seq[1]), (2, seq[2]), ...

        Info: added for backwards-compatibility.

        Examples:

        >>> list(enumerate("abcdefg"))
        [(0, 'a'), (1, 'b'), (2, 'c'), (3, 'd'), (4, 'e'), (5, 'f'), (6, 'g')]
        """
        #---- check
        if not isinstance(start, int):
            raise TypeError("start Must be an integer.")
        #---- end check
        instance = object.__new__(cls)
        instance.__iterator = iter(iterable)
        instance.__count = start
        return instance

    def __iter__(self):
        for item in self.__iterator:
            yield self.__count, item
            self.__count += 1

    def __next__(self):
        current_count = self.__count
        self.__count += 1
        return current_count, next(self.__iterator)


@_builtin_backward_compatibility
class range(object):
    _NOT_BUILTIN = object()
    """DON'T MODIFY THIS VALUE. THIS FOR CHECK ONLY."""

    def __new__(cls, start, stop=_NOT_BUILTIN, step=1):
        """range([start,] stop[, step]) -> range object

        Return an object that produces a sequence of integers from start
        (inclusive) to stop (exclusive) by step.
        range(i, j) produces i, i+1, i+2, ..., j-1. start defaults to 0,
        and stop is omitted! range(4) produces 0, 1, 2, 3. These are exactly
        the valid indices for a list of 4 elements. When step is given,
        it specifies the increment (or decrement).

        Info: added for backwards-compatibility.
        """
        if stop is range._NOT_BUILTIN:
            start, stop = 0, start
        #---- check
        for x in (start, stop, step):
            if not isinstance(x, int):
                raise TypeError(
                    "`%s` object cannot be interpreted as an integer"
                    % type(x).__name__)
        if not step:  # == 0
            raise ValueError("step Must Not be zero.")
        #---- end check
        instance = object.__new__(cls)
        instance.__start = start
        instance.__stop = stop
        instance.__step = step
        return instance

    @property
    def start(self):
        """The value of the start parameter
        (or 0 if the parameter was not supplied)
        """
        return self.__start
    @property
    def stop(self):
        """The value of the stop parameter"""
        return self.__stop
    @property
    def step(self):
        """The value of the step parameter
        (or 1 if the parameter was not supplied)
        """
        return self.__step

    def __str__(self):
        if self.step == 1:
            return "range(%d, %d)" % (self.start, self.stop)
        return "range(%d, %d, %d)" % (self.start, self.stop, self.step)

    __repr__ = __str__

    def __getitem__(self, index):
        if isinstance(index, slice):
            start, stop, step = index.indices(len(self))
            new_start = self.start + start * self.step
            new_step = self.step * step
            new_stop = new_start + (stop - start) * new_step
            return range(new_start, new_stop, new_step)
        elif isinstance(index, int):
            if 0 <= index < len(self):
                return (self.start - self.stop) * self.step * index
            raise IndexError("index of `range object` is out of range.")
        raise TypeError("range indices must be integer or slice, not %s"
                        % type(index).__name__)

    def __len__(self):
        step_1 = (self.step - 1 if self.step > 0 else self.step + 1)
        return max((self.stop - self.start + step_1) // self.step, 0)

    def __iter__(self):
        counter = self.start
        while (counter < self.stop if self.step > 0 else counter > self.stop):
            yield counter
            counter += self.step

    def __reversed__(self):
        counter = self.stop
        while (counter > self.start if self.step > 0 else counter < self.start):
            counter -= self.step
            yield counter

    def __contains__(self, value):
        if isinstance(value, int):
            if self.start <= value < self.stop:
                return ((value - self.start) % self.step) == 0
        return False

    def index(self, value, start=0, stop=None):
        """Return first index of value.
        Raises ValueError if the value is not present.
        """
        # Info: from Sequence.index in CPython implementation. with some changes
        if start < 0:
            start = max(len(self) + start, 0)
        if stop is not None and stop < 0:
            stop += len(self)
        if value in self[start:stop]:
            return (value - start) // abs(self.step)
        raise ValueError("%s not in range." % str(value))

    def count(self, value):
        """Return number of occurrences of value."""
        # range always either has one number or it doesn't.
        return int(value in self)


if hasattr(range, "_NOT_BUILTIN"):
    # Note: register only if custom class is defined.
    Sequence.register(range)


@_builtin_backward_compatibility
class sentinel(object):
    _NOT_BUILTIN = object()
    """DON'T MODIFY THIS VALUE. THIS FOR CHECK ONLY."""

    def __new__(cls, name, *args, **kwargs):
        """Create a unique sentinel object with the given name.

        Info: added for backwards-compatibility.
        """
        repr_str = kwargs.get("repr", name)
        #---- check
        if not isinstance(name, str):
            raise TypeError("name Must be a string.")
        elif not isinstance(repr_str, str):
            raise TypeError("repr Must be a string.")
        #---- end check
        instance = object.__new__(cls)
        instance.__name__ = name
        instance.__repr = repr_str
        return instance

    def __str__(self):
        return self.__name__

    def __repr__(self):
        return self.__repr

    def __copy__(self):
        return self

    def __deepcopy__(self, memo=None):
        return self


def _math_backward_compatibility(func):
    """Return math function (has same name of giving argument) if it has all
    functionality in new Python implementation.
    Otherwise, Return giving argument (Function).

    Warning: ``func`` Must be a Function. Or it will raise TypeError.

    Note: if in global scope define variable called ``PYVMC_FORCE_MATH``.
    if it's value is True. Force to return math function or None if it doesn't
    exist.
    if it's value is False. Force to return giving argument (Function).
    if it's value is None, or it's not defined. function will behave normally.
    """
    #---- check
    if not isinstance(func, type(_math_backward_compatibility)):  # FunctionType
        raise TypeError("Expect Function type/class Not %s" % type(func))
    #---- end check
    function_name = func.__name__
    #---- config
    __force_math = globals().get("PYVMC_FORCE_MATH", None)
    if __force_math is not None:
        if __force_math:
            return getattr(math, function_name, None)
        return func
    #---- end config
    if hasattr(math, function_name):
        return getattr(math, function_name)
    return func


@_math_backward_compatibility
def isclose(a, b, rel_tol=1e-09, abs_tol=0.0):
    """Determine whether two floating-point numbers are close in value.
    Return True if ``a`` is close in value to ``b``, and False otherwise.

    ``rel_tol`` : maximum difference for being considered "close",
    relative to the magnitude of the input values.

    ``abs_tol`` : maximum difference for being considered "close",
    regardless of the magnitude of the input values.

    For the values to be considered close, the difference between them
    must be smaller than at least one of the tolerances.
    -inf, inf and NaN behave similarly to the IEEE 754 Standard.
    That is, NaN is not close to anything, even itself.
    inf and -inf are only close to themselves.

    Info: added for backwards-compatibility and for PEP 485.
    """
    if math.isnan(a) or math.isnan(b):
        return False
    if math.isinf(a) and math.isinf(b):
        return a == b  # True only if both inf or -inf
    return abs(a - b) <= max(rel_tol * max(abs(a), abs(b)), abs_tol)


@_math_backward_compatibility
def cbrt(x):
    """Return the cube root of x.

    Info: added for backwards-compatibility.
    """
    return pow(x, 1 / 3)


@_math_backward_compatibility
def exp2(x):
    """Return 2 raised to the power of x.

    Info: added for backwards-compatibility.
    """
    return pow(2, x)


@_math_backward_compatibility
def isfinite(x):
    """Return True if x is neither an infinity nor a NaN, otherwise False.

    Info: added for backwards-compatibility.
    """
    return not (math.isinf(x) or math.isnan(x))


@_math_backward_compatibility
def ulp(x):
    """Return the value of the least significant bit of the float x.

    info: ULP stands for “Unit in the Last Place”.

    Info: added for backwards-compatibility.
    """
    x = abs(x)
    if math.isnan(x) or math.isinf(x):
        return x
    import sys  # for: float_info
    exp = 1
    if x >= 1:
        while (x >= 2) and (exp < sys.float_info.max_exp):
            x, exp = x / 2, exp + 1
    else:
        while (x < 1) and (exp > sys.float_info.min_exp):
            x, exp = x * 2, exp - 1
    return pow(2, exp - sys.float_info.mant_dig)


@_math_backward_compatibility
def dist(p, q):
    """Return the Euclidean distance between two points p and q,
    each given as a sequence (or iterable) of coordinates.
    The two points must have the same dimension.

    Info: added for backwards-compatibility.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(it, None) for it in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                message = "both points must have the same number of dimensions"
                raise ValueError(message)
            #---- end check
            yield next_items
            next_items = tuple(next(it, None) for it in iterators)
    return sum(pow(x1 - x2, 2) for x1, x2 in func_strict_zip(p, q)) ** 0.5


@_math_backward_compatibility
def comb(n, k):
    """Return the number of ways to choose k items from n items without
    repetition and without order.

    Return n! / (k! * (n - k)!) when ``k <= n``. Return zero when ``k > n``.

    Raises TypeError if either of the arguments are not integers.
    Raises ValueError if either of the arguments are negative.

    Info: added for backwards-compatibility.
    """
    #---- check
    if n < 0 or k < 0:
        raise ValueError("Expect both n and k be Positive or Zero (>=0).")
    #---- end check
    elif n < k:
        return 0
    result = n
    i, i_max = 1, min(k, n - k)
    while i < i_max:
        result *= (n - i) / (i + 1)
        i += 1
    return int(result)


@_math_backward_compatibility
def gcd(*integers):
    """Return the greatest common divisor of the specified integer arguments.
    If any of the arguments is nonzero,then the returned value is the largest
    positive integer that is a divisor of all arguments.
    If all arguments are zero, then the returned value is 0.
    gcd() without arguments returns 0.

    Info: added for backwards-compatibility.
    """
    if not integers:
        return 0
    #---- check
    elif any(not isinstance(x, int) for x in integers):
        raise TypeError("Expect integers Only.")
    #---- end check
    result = integers[0]
    for n in integers[1:]:
        while n:
            result, n = n, result % n
    return abs(result)


@_math_backward_compatibility
def isqrt(n):
    """Return the integer square root of the nonnegative integer n.
    This is the floor of the exact square root of n,
    or equivalently the greatest integer a such that a² ≤ n.

    For some applications,
    it may be more convenient to have the least integer a such that n ≤ a²,
    or in other words the ceiling of the exact square root of n. For positive n,
    this can be computed using a = 1 + isqrt(n - 1).

    Info: added for backwards-compatibility.
    """
    #---- check
    if (not isinstance(n, int)) or n < 0:
        raise ValueError("Expect n to be Positive or Zero integer (>=0).")
    #---- end check
    result = n ** 0.5
    while not result.is_integer():
        n -= 1
        result = n ** 0.5
    return int(result)


@_math_backward_compatibility
def lcm(*integers):
    """Return the least common multiple of the specified integer arguments.
    If all arguments are nonzero, then the returned value is the smallest
    positive integer that is a multiple of all arguments.
    If any of the arguments is zero, then the returned value is 0.
    lcm() without arguments returns 1.

    Info: added for backwards-compatibility.
    """
    if not integers:
        return 1
    #---- check
    elif any(not isinstance(x, int) for x in integers):
        raise TypeError("Expect integers Only.")
    #---- end check
    result = integers[0]
    for n in integers[1:]:
        copy_n = n
        copy_result = result
        while n:
            result, n = n, result % n
        result = (copy_result * copy_n) // result
    return abs(result)


@_math_backward_compatibility
def perm(n, k=None):
    """Return the number of ways to choose k items from n items without
    repetition and with order.

    Evaluates to n! / (n - k)! when k <= n and evaluates to zero when k > n.

    If k is not specified or is None, then Returns n!.

    Raises TypeError if either of the arguments are not integers.
    Raises ValueError if either of the arguments are negative.

    Info: added for backwards-compatibility.
    """
    if k is None:
        k = n
    #---- check
    if n < 0 or k < 0:
        raise ValueError("Expect both n and k be Positive or Zero (>=0).")
    #---- end check
    if n < k:
        return 0
    result = 1
    while k:
        result *= n
        n, k = n-1, k-1
    return result


@_math_backward_compatibility
def signbit(x):
    """Return True if the sign of x is negative and False otherwise.

    This is useful to detect the sign bit of zero, infinity and NaN.
    """
    import struct  # for: pack
    return struct.pack('>f', x)[0] > 127


@_math_backward_compatibility
def prod(iterable, start=1):
    """Calculate the product of all the elements in the input iterable.
    The default start value for the product is 1.

    When the iterable is empty, return the start value.
    This function is intended specifically for use with numeric values and may
    reject non-numeric types.
    """
    for n in iterable:
        start *= n
    return start


@_math_backward_compatibility
def sumprod(p, q):
    """Return the sum of products of values from two iterables p and q.

    For float and mixed int/float inputs,
    the intermediate products and sums are computed with extended precision.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(it, None) for it in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                message = "both points must have the same number of dimensions"
                raise ValueError(message)
            #---- end check
            yield next_items
            next_items = tuple(next(it, None) for it in iterators)
    return sum(x1 * x2 for x1, x2 in func_strict_zip(p, q))


@_math_backward_compatibility
def erf(x):
    """Return the error function at x.

    Info: https://en.wikipedia.org/wiki/Error_function

    Info: added for backwards-compatibility.
    """
    # Info: https://en.wikipedia.org/wiki/Error_function#Bounds_and_numerical_approximations
    # use same method to calculate ``erfc`` then convert it to ``erf``:
    # erfc(x) = 1 - erf(x)  <=> erf(x) = 1 - erfc(x)
    is_neg = (x < 0)
    x, x_sq = abs(x), x * x
    result = 0.56418958354775629 / (x + 2.06955023132914151)
    P1 = (2.71078540045147805, 5.80755613130301624, 3.47469513777439592,
          12.0740203640631411, 4.00561509202259545, 9.30596659485887898,
          5.16722705817812584, 9.12661617673673262, 5.95908795446633271,
          9.19435612886969243)
    P2 = (3.47954057099518960, 12.06166887286239555, 3.72068443960225092,
          8.44319781003968454, 3.90225704029924078, 6.36161630953880464,
          4.03296893109262491, 5.13578530585681539, 4.11240942957450885,
          4.48640329523408675)
    i, i_max = 0, len(P1)
    while i < i_max:
        result *= (x_sq + P1[i]*x + P1[i+1]) / (x_sq + P2[i]*x + P2[i+1])
        i += 2
    result *= math.exp(-x_sq)
    if is_neg:
        return result - 1  # same as: 1 - (2 - result)
    return 1 - result


@_math_backward_compatibility
def erfc(x):
    """Return Complementary error function at x.

    Info: https://en.wikipedia.org/wiki/Error_function#Complementary_error_function

    Info: added for backwards-compatibility.
    """
    # Info: https://en.wikipedia.org/wiki/Error_function#Approximation_with_elementary_functions
    is_neg = (x < 0)
    x, x_sq = abs(x), x * x
    result = 0.56418958354775629 / (x + 2.06955023132914151)
    P1 = (2.71078540045147805, 5.80755613130301624, 3.47469513777439592,
          12.0740203640631411, 4.00561509202259545, 9.30596659485887898,
          5.16722705817812584, 9.12661617673673262, 5.95908795446633271,
          9.19435612886969243)
    P2 = (3.47954057099518960, 12.06166887286239555, 3.72068443960225092,
          8.44319781003968454, 3.90225704029924078, 6.36161630953880464,
          4.03296893109262491, 5.13578530585681539, 4.11240942957450885,
          4.48640329523408675)
    i, i_max = 0, len(P1)
    while i < i_max:
        result *= (x_sq + P1[i]*x + P1[i+1]) / (x_sq + P2[i]*x + P2[i+1])
        i += 2
    result *= math.exp(-x_sq)
    if is_neg:
        return 2 - result
    return result


@_math_backward_compatibility
def gamma(x):
    """Return Gamma function at x.

    Info: https://en.wikipedia.org/wiki/Gamma_function

    Info: added for backwards-compatibility.
    """
    x = float(x)
    if x.is_integer():
        #---- check
        if x <= 0:
            raise ValueError("Expect a Noninteger or Positive integer (>0),"
                             " got: %s" % str(x))
        #---- end check
        return math.factorial(int(x))
    # Info: https://rosettacode.org/wiki/Gamma_function#C
    A = 13  # using `13` instead because it gives more accurate result.
    k_factor = 1.0
    result = 2.5066282746310005  # this is accurate value of: (2 * pi) ** 0.5
    k = 1
    while k < A:
        result += math.exp(A - k) * pow(A - k, k - 0.5) / (k_factor * (x + k))
        k_factor *= -k
        k += 1
    result *= math.exp(-(x + A)) * pow(x + A, x + 0.5) / x
    return result


@_math_backward_compatibility
def lgamma(x):
    """Return the natural logarithm of the absolute value of
    the Gamma function at x.

    Info: https://en.wikipedia.org/wiki/Gamma_function#Log-gamma_function

    Info: added for backwards-compatibility.
    """
    #---- check
    if x <= 0:
        raise ValueError("Expected a Positive integer (>0), got: %s" % x)
    #---- end check
    # Info: https://en.wikipedia.org/wiki/Lanczos_approximation
    half_add_log2pi = 0.9189385332046727  # 0.5 + math.log(2*pi)
    G = 7
    P = (0.99999999999980993, 676.5203681218851, -1259.1392167224028,
         771.32342877765313, -176.61502916214059, 12.507343278686905,
         -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7)
    series = P[0] + sum(p / (x + i) for i, p in enumerate(P[1:]))
    t = x + G - 0.5
    return half_add_log2pi + ((x - 0.5) * math.log(t)) - t + math.log(series)


#----------------------------- Important Function ------------------------------
def supported_euler_orders():
    """Return All Supported order axis for Euler Angles."""
    return EulerAnglesOrders


def xor(a, b):
    """``a`` XOR ``b`` is equivalent to: ((not a) and not b) or (a and b)."""
    return ((not a) and not b) or (a and b)


def degrees(x):
    """Convert angle ``x`` from radians to degrees."""
    return x * 57.295779513082321  # this is accurate value of (180/pi)


def radians(x):
    """Convert angle ``x`` from degrees to radians."""
    return x * (1.745329251994329 * 0.01)  # this is accurate value of (pi/180)


def clamp(value, max_value, min_value):
    """Clamp any value (float or integer) between maximal and minimal."""
    return max(min_value, min(value, max_value))


def lerp(a, b, factor):
    """Return calculation of linear interpolation a value between two values
    ``a`` and ``b`` based on a specific ``factor``.
    """
    return a + (factor * (b - a))


def inv_lerp(a, b, factor):
    """Return calculation of inverse linear interpolation a value between two
    values ``a`` and ``b`` based on a specific ``factor``.

    Warning: Be Careful about ZeroDivision (in case ``a`` is Equal To ``b``).
    """
    return (factor - a) / (b - a)


def remap(value, from_range, to_range):
    """Remap a value from range to another range.

    Warning: ``value`` Must be in the range ``form_range``, also ``form_range``
    and ``to_range`` Must be any Vector2 (min, max).
    Or it will raise ValueError.

    Examples:

    >>> value1 = 10
    >>> range1 = [0, 100]
    >>> range2 = [0, pi]
    >>> print(remap(value1, range1, range2))
    0.3141592653589793
    >>> value2 = -50
    >>> range3 = (-100, 100)  # work with any Sequence of Numbers :D
    >>> range4 = [0, 100]
    >>> print(remap(value2, range3, range4))
    25.0
    >>> try:
    ...     print(remap(value2, range1, range2))
    ... except ValueError as error:
    ...     print(error)
    Value `-50` is Out of Range between [0, 100]
    >>> try:
    ...     not_valid_range = [100, -100]
    ...     print(remap(0, not_valid_range, range1))
    ... except ValueError as error:
    ...     print(error)
    Invalid range `[100, -100]`
    """
    x_min, x_max = from_range
    y_min, y_max = to_range
    #---- check
    if x_min > x_max:
        raise ValueError("Invalid range `%s`" % str(from_range))
    if y_min > y_max:
        raise ValueError("Invalid range `%s`" % str(to_range))
    if not (x_min <= value <= x_max):
        raise ValueError(
            "Value `%s` is Out of Range between %s" % (value, str(from_range)))
    #---- end check
    x_ratio = 1 / (x_max - x_min)
    return y_min + ((y_max - y_min) * x_ratio * (value - x_min))


def permutations(iterable, algorithm=2):
    """Return Permutations of iterable based on ``algorithm`` choosing.

    Warning: if ``algorithm`` is Not integer between [1, 10].
    it will raise ValueError.

    Note: for ``algorithm`` can be one of:
    1=Lexicographic ordering.
    2=Steinhaus–Johnson–Trotter algorithm (default).
    3=Heap's algorithm.
    4=Ehrlich's star-transposition algorithm.
    5=Zaks' prefix reversal algorithm.
    6=Sawada-Williams' algorithm.
    7=Corbett's algorithm.
    8=Single-track ordering.
    9=Single-track Gray code.
    10=Nested swaps generating algorithm.

    Info: https://en.wikipedia.org/wiki/Permutation

    Examples:

    >>> items = [1, 2, 3, 4]
    >>> lexicographic = permutations(items, algorithm=1)
    >>> steinhaus = permutations(items)
    >>> heaps = permutations(items, algorithm=3)
    >>> for lex, stein, heap in zip(lexicographic, steinhaus, heaps):
    ...     print(lex, " | ", stein, " | ", heap)
    [1, 2, 3, 4]  |  [1, 2, 3, 4]  |  [1, 2, 3, 4]
    [1, 2, 4, 3]  |  [1, 2, 4, 3]  |  [2, 1, 3, 4]
    [1, 3, 2, 4]  |  [1, 4, 2, 3]  |  [3, 1, 2, 4]
    [1, 3, 4, 2]  |  [4, 1, 2, 3]  |  [1, 3, 2, 4]
    [1, 4, 2, 3]  |  [4, 1, 3, 2]  |  [2, 3, 1, 4]
    [1, 4, 3, 2]  |  [1, 4, 3, 2]  |  [3, 2, 1, 4]
    [2, 1, 3, 4]  |  [1, 3, 4, 2]  |  [4, 2, 1, 3]
    [2, 1, 4, 3]  |  [1, 3, 2, 4]  |  [2, 4, 1, 3]
    [2, 3, 1, 4]  |  [3, 1, 2, 4]  |  [1, 4, 2, 3]
    [2, 3, 4, 1]  |  [3, 1, 4, 2]  |  [4, 1, 2, 3]
    [2, 4, 1, 3]  |  [3, 4, 1, 2]  |  [2, 1, 4, 3]
    [2, 4, 3, 1]  |  [4, 3, 1, 2]  |  [1, 2, 4, 3]
    [3, 1, 2, 4]  |  [4, 3, 2, 1]  |  [1, 3, 4, 2]
    [3, 1, 4, 2]  |  [3, 4, 2, 1]  |  [3, 1, 4, 2]
    [3, 2, 1, 4]  |  [3, 2, 4, 1]  |  [4, 1, 3, 2]
    [3, 2, 4, 1]  |  [3, 2, 1, 4]  |  [1, 4, 3, 2]
    [3, 4, 1, 2]  |  [2, 3, 1, 4]  |  [3, 4, 1, 2]
    [3, 4, 2, 1]  |  [2, 3, 4, 1]  |  [4, 3, 1, 2]
    [4, 1, 2, 3]  |  [2, 4, 3, 1]  |  [4, 3, 2, 1]
    [4, 1, 3, 2]  |  [4, 2, 3, 1]  |  [3, 4, 2, 1]
    [4, 2, 1, 3]  |  [4, 2, 1, 3]  |  [2, 4, 3, 1]
    [4, 2, 3, 1]  |  [2, 4, 1, 3]  |  [4, 2, 3, 1]
    [4, 3, 1, 2]  |  [2, 1, 4, 3]  |  [3, 2, 4, 1]
    [4, 3, 2, 1]  |  [2, 1, 3, 4]  |  [2, 3, 4, 1]
    >>> ehrlichs = permutations(items, algorithm=4)
    >>> zaks = permutations(items, algorithm=5)
    >>> sawada = permutations(items, algorithm=6)
    >>> for ehrlich, zak, saw in zip(ehrlichs, zaks, sawada):
    ...     print(ehrlich, " | ", zak, " | ", saw)
    [1, 2, 3, 4]  |  [1, 2, 3, 4]  |  [3, 4, 2, 1]
    [2, 1, 3, 4]  |  [2, 1, 3, 4]  |  [4, 2, 1, 3]
    [3, 1, 2, 4]  |  [3, 1, 2, 4]  |  [2, 4, 1, 3]
    [1, 3, 2, 4]  |  [1, 3, 2, 4]  |  [4, 1, 3, 2]
    [2, 3, 1, 4]  |  [2, 3, 1, 4]  |  [1, 3, 2, 4]
    [3, 2, 1, 4]  |  [3, 2, 1, 4]  |  [3, 2, 4, 1]
    [4, 2, 1, 3]  |  [4, 1, 2, 3]  |  [2, 3, 4, 1]
    [1, 2, 4, 3]  |  [1, 4, 2, 3]  |  [3, 4, 1, 2]
    [2, 1, 4, 3]  |  [2, 4, 1, 3]  |  [4, 1, 2, 3]
    [4, 1, 2, 3]  |  [4, 2, 1, 3]  |  [1, 2, 3, 4]
    [1, 4, 2, 3]  |  [1, 2, 4, 3]  |  [2, 1, 3, 4]
    [2, 4, 1, 3]  |  [2, 1, 4, 3]  |  [1, 3, 4, 2]
    [3, 4, 1, 2]  |  [3, 4, 1, 2]  |  [3, 1, 4, 2]
    [4, 3, 1, 2]  |  [4, 3, 1, 2]  |  [1, 4, 2, 3]
    [1, 3, 4, 2]  |  [1, 3, 4, 2]  |  [4, 2, 3, 1]
    [3, 1, 4, 2]  |  [3, 1, 4, 2]  |  [2, 4, 3, 1]
    [4, 1, 3, 2]  |  [4, 1, 3, 2]  |  [4, 3, 1, 2]
    [1, 4, 3, 2]  |  [1, 4, 3, 2]  |  [3, 1, 2, 4]
    [2, 4, 3, 1]  |  [2, 3, 4, 1]  |  [1, 2, 4, 3]
    [3, 4, 2, 1]  |  [3, 2, 4, 1]  |  [2, 1, 4, 3]
    [4, 3, 2, 1]  |  [4, 2, 3, 1]  |  [1, 4, 3, 2]
    [2, 3, 4, 1]  |  [2, 4, 3, 1]  |  [4, 3, 2, 1]
    [3, 2, 4, 1]  |  [3, 4, 2, 1]  |  [3, 2, 1, 4]
    [4, 2, 3, 1]  |  [4, 3, 2, 1]  |  [2, 3, 1, 4]
    >>> corbetts = permutations(items, algorithm=7)
    >>> for corb in corbetts:
    ...     print(corb)
    [4, 3, 2, 1]
    [3, 2, 1, 4]
    [2, 1, 4, 3]
    [1, 4, 3, 2]
    [4, 1, 3, 2]
    [1, 3, 2, 4]
    [3, 2, 4, 1]
    [2, 4, 1, 3]
    [4, 2, 1, 3]
    [2, 1, 3, 4]
    [1, 3, 4, 2]
    [3, 4, 2, 1]
    [4, 2, 3, 1]
    [2, 3, 1, 4]
    [3, 1, 4, 2]
    [1, 4, 2, 3]
    [4, 1, 2, 3]
    [1, 2, 3, 4]
    [2, 3, 4, 1]
    [3, 4, 1, 2]
    [4, 3, 1, 2]
    [3, 1, 2, 4]
    [1, 2, 4, 3]
    [2, 4, 3, 1]
    """
    result = []
    if algorithm == 1:  # Lexicographic ordering
        # Info: https://rosettacode.org/wiki/Permutations#version_1
        pool = tuple(iterable)
        length = len(pool)
        indices = list(range(length))
        result.append([pool[i] for i in indices])
        k = math.factorial(length)
        while k:
            k -= 1

            i = length - 2
            while indices[i] > indices[i + 1]:
                i -= 1

            j = length - 1
            while indices[j] < indices[i]:
                j -= 1
            indices[j], indices[i] = indices[i], indices[j]
            i += 1

            j = length - 1
            while j > i:
                indices[i], indices[j] = indices[j], indices[i]
                i, j = i + 1, j - 1
            result.append([pool[i] for i in indices])
    elif algorithm == 2:  # Steinhaus–Johnson–Trotter algorithm
        # Info: https://rosettacode.org/wiki/Permutations_by_swapping#Python:_Iterative_version_of_the_recursive
        result = [[]]
        for j in iterable:
            result = [item[:k] + [j] + item[k:]
                     for i, item in enumerate(result)
                     for k in (range(len(item) + 1) if i%2
                               else range(len(item), -1, -1))]
    elif algorithm == 3:  # Heap's algorithm
        # Info: https://rosettacode.org/wiki/Permutations#C#
        pool = list(iterable)
        length = len(pool)
        result.append(pool.copy())
        state = [0] * length
        i = 0
        while i < length:
            if state[i] < i:
                left = (0 if i % 2 == 0 else state[i])
                pool[left], pool[i] = pool[i], pool[left]
                result.append(pool.copy())
                state[i] += 1
                i = 1
                continue
            state[i] = 0
            i += 1
    elif algorithm == 4:  # Ehrlich's star-transposition algorithm
        # Info: https://docs.rs/ecgen-rs/latest/src/ecgen/perm.rs.html
        pool = list(iterable)
        length = len(pool)
        result.append(pool.copy())
        b = list(range(length))
        c, k = [0] * length, 1
        while k < length:
            c[k-1] += 1
            pool[0], pool[b[k]] = pool[b[k]], pool[0]
            b[1:k] = reversed(b[1:k])
            result.append(pool.copy())
            k = 1
            while c[k-1] == k:
                c[k-1] = 0
                k += 1
    elif algorithm == 5:  # Zaks' prefix reversal algorithm
        # like Ehrlich's algorithm But: for each step pool is reversed directly
        pool = list(iterable)
        length = len(pool)
        result.append(pool.copy())
        c, k = [0] * length, 1
        while k < length:
            c[k-1] += 1
            pool[0], pool[k] = pool[k], pool[0]
            pool[1:k] = reversed(pool[1:k])
            result.append(pool.copy())
            k = 1
            while c[k-1] == k:
                c[k-1] = 0
                k += 1
    elif algorithm == 6:  # Sawada-Williams' algorithm
        # Info: http://socs.uoguelph.ca/~sawada/papers/sigmaTauCycle.pdf
        pool = list(iterable)
        length = len(pool)
        if length < 2:
            return iter(pool)
        indices = list(range(length, 0, -1))
        k = math.factorial(length)
        indices[0], indices[1] = indices[1], indices[0]  # Tau
        while k:
            result.append([pool[i-1] for i in indices])
            k -= 1
            i = indices.index(length)
            if i == 0:
                r = indices[2]
            elif i == (length - 1):
                r = indices[0]
            else:
                r = indices[i + 1]
            if all((indices[i] == length - i) for i in range(length)):
                indices.append(indices.pop(0))  # Sigma
            elif (r < length - 1 and indices[1] == r + 1) or (r == length - 1 and indices[1] == 2):
                indices[0], indices[1] = indices[1], indices[0]  # Tau
            else:
                indices.append(indices.pop(0))  # Sigma
    elif algorithm == 7:  # Corbett's algorithm
        # Info: https://www.math.mcgill.ca/~haron/Papers/Conference/CorbettFinal.pdf
        # Note: there no code source it for implementation of this algorithm.
        # except for `StaircaseLoopless` and `CorbettLoopless`(this I am using)
        pool = list(iterable)
        if not pool:
            return iter([])
        pool.reverse()
        length = len(pool)
        def corbett_loopless(n):
            """Return Corbett's Hamilton sequence using `CorbettLoopless`."""
            r = [(n - (j - 1) // 2 if j%2 else (j // 2) + 1)
                 for j in range(n+1)]
            f = list(range(1, n + 1))
            a = [0] * n
            while True:
                j = f[0]
                yield r[j]
                if j == n:
                    break
                f[0] = 1
                a[j] += 1
                if a[j] == n - j:
                    a[j] = 0
                    f[j - 1] = f[j]
                    f[j] = j + 1
        for index in corbett_loopless(length):
            result.append(pool.copy())
            pool = pool[1:index] + pool[0:1] + pool[index:]
    elif algorithm == 8: pass  # TODO add Single-track ordering
    elif algorithm == 9: pass  # TODO add Single-track Gray code
    elif algorithm == 10: pass  # TODO add Nested swaps generating algorithm
    else:
        raise ValueError("Expect integer between [1, 10], got: %s" % algorithm)
    return iter(result)


def int_from_str(str_or_bytes, base, default_int_max_str=1000):
    """Convert string/bytes to integer. it's work like builtin class int.
    But also support for Unicode (string/bytes).

    Note: ``default_int_max_str``: raise ValueError.
    If length of ``str_or_bytes`` be Greater than ``default_int_max_str``.
    But in new Python (3.11+) this will be handled by `int` builtin function.
    check: https://nvd.nist.gov/vuln/detail/cve-2020-10735

    Examples:

    >>> int_from_str("\x3f", base=16)
    63
    >>> int_from_str("B", base=16)
    11
    >>> int_from_str("\x42", base=16)
    11
    >>> int_from_str("\xee\xff", base=16)  # equivalent to 0xeeff
    61183
    >>> int_from_str(b"i", base=16)
    105
    >>> int_from_str(b"\x69", base=16)
    105
    >>> int_from_str(b"\x72\x47", base=16)  # equivalent to 0x7247
    29255
    """
    #---- check
    import sys  # for: get_int_max_str_digits `CVE-2020-10735`
    if not hasattr(sys, "get_int_max_str_digits"):
        length_str = len(str_or_bytes)
        if length_str > default_int_max_str:
            raise ValueError("Exceeds the limit (%d) for integer"
                             " string/bytes length of: %d" % (
                length_str, default_int_max_str))
    #---- end check
    try:  # for str/bytes like: "0xff", "ff", "0o70"
        return int(str_or_bytes, base=base)
    except ValueError:  # hex code like: "\x0f" or b"\x0f"
        try:  # In Python 2 (both of `bytes` and `str` are same class/type)
            return int(str_or_bytes.encode("hex"), base=base)
        except (AttributeError, LookupError):
            if isinstance(str_or_bytes, str):
                hex_codes = "".join("%02x" % ord(s) for s in str_or_bytes)
            else:  # hex code bytes like: b"\x0f\x23"
                hex_codes = "".join("%02x" % s for s in str_or_bytes)
            return int("0x%s" % hex_codes, base=base)


int_from_bytes = int_from_str  # :D


#------------------------------ Check Functions --------------------------------
def is_same_sign(a, b, *c):
    """Return True if values all positive or all negative or all Zero.
    Otherwise, Return False.

    Examples:

    >>> a1 = 10
    >>> b1 = -10
    >>> is_same_sign(a1, b1)
    False
    >>> a2 = 5
    >>> b2 = 1
    >>> is_same_sign(a2, b2)
    True
    >>> a3 = -0.2
    >>> b3 = -1
    >>> is_same_sign(a3, b3)
    True
    >>> a3 = -0
    >>> b3 = 0
    >>> is_same_sign(a3, b3)  # because 0 is Equal To -0
    True
    >>> a4 = -1
    >>> b4 = -1000
    >>> c4 = -9
    >>> is_same_sign(a4, b4, c4)  # you can check for multiple values at once
    True
    >>> a5 = -0
    >>> b5 = 0
    >>> c5 = 0
    >>> is_same_sign(a5, b5, c5)  # Don't forget 0 is Equal To -0
    True
    >>> a6 = 10
    >>> b6 = 1.02
    >>> c6 = 0
    >>> is_same_sign(a6, b6, c6)  # Zero is NOT positive nor a negative number
    False
    """
    if c:
        # in case of zero Or all has same value
        is_all_eq = all((a == b == x) for x in c)
        is_all_pos = all(((a > 0) and (b > 0) and (x > 0)) for x in c)
        is_all_neg = all(((a < 0) and (b < 0) and (x < 0)) for x in c)
    else:
        is_all_eq = (a == b)  # in case of zero Or all has same value
        is_all_pos = (a > 0 and b > 0)
        is_all_neg = (a < 0 and b < 0)
    return is_all_eq or is_all_pos or is_all_neg


def is_sequence(obj):
    """Return True if object is instance of Sequence And
    Not (str, unicode (if in Python 2), bytes, bytearray).
    Otherwise, Return False.

    Examples:

    >>> sequence1, sequence2, sequence3 = [1, 2, 3], (1, 2, 4, 5), range(10)
    >>> is_sequence(sequence1), is_sequence(sequence2), is_sequence(sequence3)
    (True, True, True)
    >>> not_sequence1 = map(lambda x: x**0.5, range(10))
    >>> ## in Python 2 ``map`` is return list is Sequence.
    >>> ## But Python 3 ``map`` return instance of ``map``  is Not Sequence.
    >>> iterator = iter(x for x in range(4))
    >>> is_sequence(iterator)
    False
    """
    try:
        # use `eval` for avoid Warning from type checkers and IDEs
        not_wanted = eval("(str, unicode, bytes, bytearray)")
    except NameError:
        not_wanted = (str, bytes, bytearray)
    return isinstance(obj, Sequence) and not isinstance(obj, not_wanted)


def is_has_only(iterable, expect_value, use_is=False):
    """Return True if Iterable has Only the expected value.
    Otherwise, Return False.

    Note: if ``use_is`` is True. function will use `is` for checking. Otherwise,
    use `==` for checking if All values are expected values.
    """
    if use_is:
        return all(value is expect_value for value in iterable)
    return all(value == expect_value for value in iterable)


def is_contain_only(iterable, expect_types, use_issubclass=False):
    """Return True if Iterable contain Only at least one of the expected types.
    Otherwise, Return False.

    Note: if ``use_issubclass`` is True. function will use `issubclass` for
    checking. Otherwise, use `isinstance` for checking if All values are
    expected values.
    """
    if use_issubclass:
        return all(issubclass(type(obj), expect_types) for obj in iterable)
    return all(isinstance(obj, expect_types) for obj in iterable)


def is_number(obj, not_nan=False, not_inf=False):
    """Return True if the object is a Number (float or integer).
    Otherwise, Return False.

    Note: if ``not_nan`` is True And ``obj`` is ``float("nan")``. Return False.
    Otherwise, Return True.

    Note: if ``not_inf`` is True And ``obj`` is ``float("inf")``. Return False.
    Otherwise, Return True.

    Examples:

    >>> NaN = float("nan")
    >>> Inf = float("inf")
    >>> is_number("ARE YOU SERIOUS THIS IS NOT A NUMBER >:C !")
    False
    >>> is_number(1)
    True
    >>> is_number(1.1)
    True
    >>> is_number(NaN), is_number(-NaN)
    (True, True)
    >>> is_number(Inf), is_number(-Inf)
    (True, True)
    >>> is_number(NaN, not_nan=True), is_number(-NaN, not_nan=True)
    (False, False)
    >>> is_number(Inf, not_inf=True), is_number(-Inf, not_inf=True)
    (False, False)
    """
    is_nan = not_nan and math.isnan(obj)
    is_inf = not_inf and math.isinf(obj)
    return isinstance(obj, Numbers_Tuple) and not (is_nan or is_inf)


def is_all_numbers(iterable, not_nan=False, not_inf=False):
    """Return True if Iterable Not contain Only Numbers (float or integer).
    Otherwise, Return False.

    Note: if ``not_nan`` is True And any of iterable is ``float("nan")``.
    Return False. Otherwise, Return True.

    Note: if ``not_inf`` is True And any of iterable is ``float("inf")``.
    Return False. Otherwise, Return True.

    Examples:

    >>> not_all_numbers = [1, 2, 3, "F+"]  # someone failed on exam :C
    >>> print(is_all_numbers(not_all_numbers))
    False
    >>> all_numbers = [1.1, 2, 3000, float("inf"), float("nan"), 6, 7, 8, 9]
    >>> print(is_all_numbers(all_numbers))
    True
    >>> print(is_all_numbers(all_numbers, not_nan=True))
    False
    >>> print(is_all_numbers(all_numbers, not_inf=True))
    False
    """
    return all(is_number(x, not_nan=not_nan, not_inf=not_inf) for x in iterable)


def is_all_same_length(iterable, specific_length=None):
    """Return True if all Sized object have same length Or Equal To
    ``specific_length`` if specified. Otherwise, Return False.
    """
    if specific_length is not None:
        return all(specific_length == len(obj) for obj in iterable)
    iterator = iter(iterable)
    length = len(next(iterator))
    return all(length == len(obj) for obj in iterator)


def is_vector(obj, specific_length=None):
    """Return True if object is a Vector. Otherwise, Return False.

    Note: if ``specific_length`` is specified. function will also check for
    object have length Equal To it.

    Info: `Vector` is Sequence of Numbers (float or integer).

    Examples:

    >>> vector1 = (1, 2, 3, 4)
    >>> is_vector(vector1)
    True
    >>> is_vector(vector1, specific_length=3)  # you want to be specific length
    False
    >>> vector2 = [1, 2, 3]  # any Sequence of Number is Vector
    >>> is_vector(vector2)
    True
    >>> is_vector(vector2, specific_length=3)
    True
    >>> class CustomSequence(Sequence):
    ...     def __init__(self, *numbers, **kwargs):
    ...         self._data = list(numbers)
    ...     def __len__(self):
    ...         return len(self._data)
    ...     def __getitem__(self, index):
    ...         return self._data[index]
    ...     def __setitem__(self, key, value):
    ...         self._data[key] = value
    >>> vector3 = CustomSequence(1, 2, 3, 4)
    >>> is_vector(vector3)  # Sequence of Numbers (float or integer)
    True
    >>> is_vector(vector3, specific_length=100)  # :| seriously ?
    False
    >>> vector4 = range(10)
    >>> is_vector(vector4)  # range also are Sequence
    True
    >>> not_vector1 = map(lambda x: x**2, range(100))
    >>> # in Python 2 ``map`` is return list (Sequence).
    >>> # But Python 3 ``map`` return instance of ``map`` (not Sequence)
    >>> # is_vector(not_vector1) # output in Python2: True | but Python3: False
    >>> not_vector2 = (x**2 for x in range(100))  # Generator is Not Sequence
    >>> is_vector(not_vector2)
    False
    >>> NOT_VECTOR = "12344"  # ARE YOU KIDDING MEE !!?!
    >>> is_vector(NOT_VECTOR)
    False
    """
    if is_sequence(obj):
        expected_len = len(obj) if specific_length is None else specific_length
        return is_all_numbers(obj) and (len(obj) == expected_len)
    return False


def is_matrix(obj, specific_rows=None, specific_columns=None):
    """Return True if object is Matrix. Otherwise, Return False.

    Warning: this is heavy function Don't use it A LOT !!!

    Note: if ``specific_rows`` is specified. function will also check for
    object have number row Equal To it.

    Note: if ``specific_columns`` is specified. function will also check for
    object have number column Equal To it.

    Info: `Matrix` is Sequence of Sequences of Numbers (float or integer)
    In other word Sequence of Vectors (all have of same length).

    Examples:

    >>> not_matrix1 = [[1,2,3], [1,2], [1,2,3]]  # rows have different length
    >>> is_matrix(not_matrix1)
    False
    >>> matrix1 = [[1,2,3], [1,2,3], [1,2,3]]
    >>> is_matrix(matrix1)
    True
    >>> not_matrix2 = [[1,], [1,], [1,2]]  # rows have different length
    >>> is_matrix(not_matrix2)
    False
    >>> matrix2 = [[1,], [1,], [1,]]
    >>> is_matrix(matrix2)
    True
    >>> matrix3 = [[1,2,3,4], [1,2,3,4], [1,2,3,4]]  # it has 3 rows, 4 columns.
    >>> is_matrix(matrix3, specific_rows=3)
    True
    >>> is_matrix(matrix3, specific_rows=4)
    False
    >>> is_matrix(matrix3, specific_columns=4)  # you also can specify one only.
    True
    >>> is_matrix(matrix3, specific_columns=3)
    False
    >>> is_matrix(matrix3, specific_rows=3, specific_columns=4)
    True
    >>> is_matrix(matrix3, specific_rows=3, specific_columns=3)
    False
    """
    if is_sequence(obj):
        len_row = len(obj) if specific_rows is None else specific_rows
        len_col = len(obj[0]) if specific_columns is None else specific_columns
        return (all(is_vector(v, specific_length=len_col) for v in obj)
                and (len(obj) == len_row))
    return False


#------------------------------ Vector Functions -------------------------------
def vector_add_vectors(any_vector, *more_vectors):
    """Addition between Vectors (Must have same length).

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Examples:

    >>> v1_add = (-7, 2)
    >>> v2_add = (10, -5)
    >>> v3_add = (-1, 7)
    >>> v4_add = (-26, 0)
    >>> v5_add = (50, -1)
    >>> result1 = vector_add_vectors(v1_add, v2_add, v3_add, v4_add, v5_add)
    >>> print(list(result1))
    [26, 3]
    >>> try:
    ...     no_result = vector_add_vectors((1, 2), (1, 2, 3))
    ... except IndexError:
    ...     print("Those Vectors Don't Have Same Length >:C")
    Those Vectors Don't Have Same Length >:C
    """
    length = check_is_length_obj(len(any_vector), *more_vectors)
    if more_vectors:
        return iter(any_vector[i] + sum(v[i] for v in more_vectors) for i in range(length))
    return iter(any_vector)


def vector_add_values(any_vector, values):
    """Addition between a Vector and values.

    Examples:

    >>> v1_add = (-7, 2)
    >>> values_add = [10, 7, -26]
    >>> result1 = vector_add_values(v1_add, values_add)
    >>> print(list(result1))
    [-16, -7]
    >>> result2 = vector_add_values(v1_add, 10)
    >>> print(list(result2))
    [3, 12]
    """
    if isinstance(values, Iterable):
        return iter(x + sum(values) for x in any_vector)
    return iter(x + values for x in any_vector)


def vector_sub_vectors(any_vector, *more_vectors):
    """Subtract between Vectors (Must have same length).

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Examples:

    >>> v1_sub = (-7, 2)
    >>> v2_sub = (10, -5)
    >>> v3_sub = (-1, 7)
    >>> v4_sub = (-26, 0)
    >>> v5_sub = (50, -1)
    >>> result1 = vector_sub_vectors(v1_sub, v2_sub, v3_sub, v4_sub, v5_sub)
    >>> print(list(result1))
    [-40, 1]
    >>> try:
    ...     print(vector_sub_vectors((1, 2), (1, 2, 3)))
    ... except IndexError:
    ...     print("Those Vectors Don't Have Same Length.")
    Those Vectors Don't Have Same Length.
    """
    length = check_is_length_obj(len(any_vector), *more_vectors)
    if more_vectors:
        return iter(any_vector[i] - sum(v[i] for v in more_vectors) for i in range(length))
    return iter(any_vector)


def vector_sub_values(any_vector, values, reverse=False):
    """Subtract between a Vector and values.

    Note: if ``reverse`` is True the operation order will be (vector - values).
    Otherwise, the operation order will be (values - vector).

    Examples:

    >>> v1_sub = (-7, 2)
    >>> values_sub = [5, -17, 25]
    >>> result1 = vector_sub_values(v1_sub, values_sub)
    >>> print(list(result1))
    [-20, -11]
    >>> result2 = vector_sub_values(v1_sub, values_sub, reverse=True)
    >>> print(list(result2))
    [4, -5]
    >>> result3 = vector_sub_values(v1_sub, 5)
    >>> print(list(result3))
    [-12, -3]
    >>> result4 = vector_sub_values(v1_sub, 5, reverse=True)
    >>> print(list(result4))
    [12, 3]
    """
    if reverse:
        if isinstance(values, Iterable):
            iterator = iter(values)
            value = next(iterator) - sum(iterator)
            return iter(value - x for x in any_vector)
        return iter(values - x for x in any_vector)
    if isinstance(values, Iterable):
        return iter(x - sum(values) for x in any_vector)
    return iter(x - values for x in any_vector)


def vector_mul_vectors(any_vector, *more_vectors):
    """Multiplication between Vectors (Must have same length).

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Examples:

    >>> v1_mul = (-7, 2)
    >>> v2_mul = (10, -5)
    >>> v3_mul = (-1, 7)
    >>> v4_mul = (-26, 0)
    >>> v5_mul = (50, -1)
    >>> result1 = vector_mul_vectors(v1_mul, v2_mul, v3_mul, v4_mul, v5_mul)
    >>> print(list(result1))
    [-91000, 0]
    >>> result2 = vector_mul_vectors(v1_mul, v2_mul)
    >>> print(list(result2))
    [-70, -10]
    """
    check_is_length_obj(len(any_vector), *more_vectors)
    def func_mul(index):
        result = 1
        for v in more_vectors:
            result *= v[index]
        return result
    return iter(x * func_mul(i) for i, x in enumerate(any_vector))


def vector_mul_values(any_vector, values):
    """Multiplication between Vector and values.

    Examples:

    >>> v1_mul = (-7, 2)
    >>> values_mul = [-5, 7, -26]
    >>> result1 = vector_mul_values(v1_mul, values_mul)
    >>> print(list(result1))
    [-6370, 1820]
    >>> result2 = vector_mul_values(v1_mul, -5)
    >>> print(list(result2))
    [35, -10]
    """
    if isinstance(values, Iterable):
        value = 1
        for n in values:
            value *= n
        return iter(x * value for x in any_vector)
    return iter(x * values for x in any_vector)


def vector_truediv_vector(v1, v2):
    """True Division between Vectors (Must have same length).

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Examples:

    >>> v1_div = (-1, 7)
    >>> v2_div = (-26, 0)
    >>> try:
    ...     print(vector_truediv_vector(v1_div, v2_div))
    ... except ZeroDivisionError:
    ...     print("division by zero")
    division by zero
    >>> v1_div = (-7, 2)
    >>> v2_div = (10, -5)
    >>> result1 = vector_truediv_vector(v1_div, v2_div)
    >>> print(list(result1))
    [-0.7, -0.4]
    >>> try:
    ...     print(vector_truediv_vector(v1_div, (1, 2, 3)))
    ... except IndexError:
    ...     print("Those Vectors Don't Have Same Length.")
    Those Vectors Don't Have Same Length.
    """
    #---- check
    check_is_length_obj(len(v1), v2)
    if not all(v2):
        raise ZeroDivisionError(EM_ZERO_DIVISION)
    #---- end check
    return map(lambda x1, x2: x1 / x2, v1, v2)


def vector_truediv_value(any_vector, value, reverse=False):
    """True Division between a Vector and a Number (float or integer).

    Note: if ``reverse`` is True the operation order will be (vector / value).
    Otherwise, the operation order will be (value / vector).

    Examples:

    >>> v1_div = (-7, 2)
    >>> value1_div = -3
    >>> result1 = vector_truediv_value(v1_div, value1_div)
    >>> print(list(result1))
    [2.3333333333333335, -0.6666666666666666]
    >>> result2 = vector_truediv_value(v1_div, value1_div, reverse=True)
    >>> print(list(result2))
    [0.42857142857142855, -1.5]
    """
    if reverse:
        #---- check
        if not all(any_vector):
            raise ZeroDivisionError(EM_ZERO_DIVISION)
        #---- end check
        return iter(value / x for x in any_vector)
    #---- check
    if value == 0:
        raise ZeroDivisionError(EM_ZERO_DIVISION)
    #---- end check
    return iter(x / value for x in any_vector)


def vector_floordiv_vector(v1, v2):
    """Floor Division between Vectors (Must have same length).

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Examples:

    >>> v1_div = (-1, 7)
    >>> v2_div = (-26, 0)
    >>> try:
    ...     print(vector_truediv_vector(v1_div, v2_div))
    ... except ZeroDivisionError:
    ...     print("division by zero")
    division by zero
    >>> v1_div = (-7, 2)
    >>> v2_div = (10, -5)
    >>> result1 = vector_floordiv_vector(v1_div, v2_div)
    >>> print(list(result1))
    [-1, -1]
    >>> try:
    ...     print(vector_floordiv_vector(v1_div, (1, 2, 3)))
    ... except IndexError:
    ...     print("Those Vectors Don't Have Same Length. Please Stop do this:C")
    Those Vectors Don't Have Same Length. Please Stop do this:C
    """
    #---- check
    check_is_length_obj(len(v1), v2)
    if not all(v2):
        raise ZeroDivisionError(EM_ZERO_DIVISION)
    #---- end check
    return map(lambda x1, x2: x1 // x2, v1, v2)


def vector_floordiv_value(any_vector, value, reverse=False):
    """Floor Division between a Vector and a Number (float or integer).

    Note: if ``reverse`` is True the operation order will be (vector // value).
    Otherwise, the operation order will be (value // vector).

    Examples:

    >>> v1_div = (-7, 2)
    >>> value1_div = -1
    >>> result1 = vector_floordiv_value(v1_div, value1_div)
    >>> print(list(result1))
    [7, -2]
    >>> result2 = vector_floordiv_value(v1_div, value1_div, reverse=True)
    >>> print(list(result2))
    [0, -1]
    """
    if reverse:
        #---- check
        if not all(any_vector):
            raise ZeroDivisionError(EM_ZERO_DIVISION)
        #---- end check
        return iter(value // x for x in any_vector)
    #---- check
    if value == 0:
        raise ZeroDivisionError(EM_ZERO_DIVISION)
    #---- end check
    return iter(x // value for x in any_vector)


def vector_mod_vector(v1, v2):
    """Mod between 2 Vectors (Must have same length).

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Examples:

    >>> v1_mod = (190.7, 193)
    >>> v2_mod = (0.25, 4)
    >>> result1 = vector_mod_vector(v1_mod, v2_mod)
    >>> print(list(result1))
    [0.19999999999998863, 1]
    >>> try:
    ...     print(vector_mod_vector(v1_mod, (1, 2, 3)))
    ... except IndexError:
    ...     print("Those Vectors Don't Have Same Length.")
    Those Vectors Don't Have Same Length.
    >>> try:
    ...     print(vector_mod_vector(v1_mod, (0, 1)))
    ... except ZeroDivisionError:
    ...     print("NO ZERO MOD >:C.")
    NO ZERO MOD >:C.
    """
    #---- check
    check_is_length_obj(len(v1), v2)
    if not all(v2):
        raise ZeroDivisionError(EM_ZERO_MOD)
    #---- end check
    return map(lambda x1, x2: x1 % x2, v1, v2)


def vector_mod_value(any_vector, value, reverse=False):
    """Mod between a Vectors and a Number (float or integer).

    Note: if ``reverse`` is True the operation order will be (vector % value).
    Otherwise, the operation order will be (value % vector).

    Examples:

    >>> vector1 = (-7, 2)
    >>> value1 = -5
    >>> result1 = vector_mod_value(vector1, value1)
    >>> print(list(result1))
    [-2, -3]
    >>> result2 = vector_mod_value(vector1, value1, reverse=True)
    >>> print(list(result2))
    [-5, 1]
    """
    if reverse:
        #---- check
        if not all(any_vector):
            raise ZeroDivisionError(EM_ZERO_MOD)
        #---- end check
        return iter(value % x for x in any_vector)
    #---- check
    if value == 0:
        raise ZeroDivisionError(EM_ZERO_MOD)
    #---- end check
    return iter(x % value for x in any_vector)


def vector_pow_vector(v1, v2, mod=None):
    """Power (using pow) between 2 Vectors (Must have same length).

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Note: ``mod`` is same as parameter `mod` from builtins function ``pow``.

    Examples:

    >>> v1_pow = (7, 9)
    >>> v2_pow = (0.25, 3)
    >>> result1 = vector_pow_vector(v1_pow, v2_pow)
    >>> print(list(result1))
    [1.6265765616977856, 729]
    >>> try:
    ...     print(vector_pow_vector(v1_pow, (1, 2, 3)))
    ... except IndexError:
    ...     print("Those Vectors Don't Have Same Length.")
    Those Vectors Don't Have Same Length.
    """
    check_is_length_obj(len(v1), v2)
    return map(lambda x1, x2: pow(x1, x2, mod=mod), v1, v2)


def vector_pow_value(any_vector, value, mod=None, reverse=False):
    """Power (using pow) between a Vector and a Number (float or integer).

    Note: if ``reverse`` is True the operation order will be (vector ** value).
    Otherwise, the operation order will be (value ** vector).

    Note: ``mod`` is same as parameter `mod` from builtins function ``pow``.

    Examples:

    >>> vector1 = (3, 2)
    >>> value1 = 5
    >>> result1 = vector_pow_value(vector1, value1)
    >>> print(list(result1))
    [243, 32]
    >>> result2 = vector_pow_value(vector1, value1, reverse=True)
    >>> print(list(result2))
    [125, 25]
    """
    if reverse:
        return iter(pow(value, x, mod=mod) for x in any_vector)
    return iter(pow(x, value, mod=mod) for x in any_vector)


def vector_divmod_vector(v1, v2):
    """Divmod(floor division, mod) between 2 Vectors (Must have same length).

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Examples:

    >>> v1_divmod = (7, 9)
    >>> v2_divmod = (0.25, 3)
    >>> result1 = vector_divmod_vector(v1_divmod, v2_divmod)
    >>> print(list(result1))
    [(28.0, 0.0), (3, 0)]
    >>> try:
    ...     print(vector_divmod_vector(v1_divmod, (1, 2, 3)))
    ... except IndexError:
    ...     print("Those Vectors Don't Have Same Length.")
    Those Vectors Don't Have Same Length.
    """
    #---- check
    check_is_length_obj(len(v1), v2)
    if not all(v2):
        raise ZeroDivisionError(EM_ZERO_DIVISION)
    #---- end check
    return map(divmod, v1, v2)


def vector_divmod_value(any_vector, value, reverse=False):
    """Divmod(floor division, mod) between Vector and Number (float or integer).

    Note: if ``reverse`` is True the operation order will be
    divmod(vector, value). Otherwise, the operation order will be
    divmod(value, vector).

    Examples:

    >>> vector1 = (30, 42)
    >>> value1 = 5
    >>> result1 = vector_divmod_value(vector1, value1)
    >>> print(list(result1))
    [(6, 0), (8, 2)]
    >>> result2 = vector_divmod_value(vector1, value1, reverse=True)
    >>> print(list(result2))
    [(0, 5), (0, 5)]
    """
    if reverse:
        #---- check
        if not all(any_vector):
            raise ZeroDivisionError(EM_ZERO_DIVISION)
        #---- end check
        return iter(divmod(value, x) for x in any_vector)
    #---- check
    if value == 0:
        raise ZeroDivisionError(EM_ZERO_DIVISION)
    #---- end check
    return iter(divmod(x, value) for x in any_vector)


#---------------- Compassion With Vector
def is_vector_lt_vector(a, b):
    """Return True if Vector `a` is Less Than Vector `b`.
    Otherwise, Return False.

    Warning: in case vector doesn't have same length. it will raise ValueError.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(x, None) for x in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                raise ValueError(EM_NOT_SAME_LENGTH)
            #---- end check
            yield next_items
            next_items = tuple(next(x, None) for x in iterators)
    return all(x1 < x2 for x1, x2 in func_strict_zip(a, b))


def is_vector_le_vector(v1, v2):
    """Return True if Vector `a` is Less Than Or Equal To Vector `b`.
    Otherwise, Return False.

    Warning: if both Vectors don't have same length. it will raise ValueError.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(x, None) for x in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                raise ValueError(EM_NOT_SAME_LENGTH)
            #---- end check
            yield next_items
            next_items = tuple(next(x, None) for x in iterators)
    return all(x1 <= x2 for x1, x2 in func_strict_zip(v1, v2))


def is_vector_eq_vector(v1, v2):
    """Return True if Vector `a` is Equal To Vector `b`.
    Otherwise, Return False.

    Warning: if both Vectors don't have same length. it will raise ValueError.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(x, None) for x in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                raise ValueError(EM_NOT_SAME_LENGTH)
            #---- end check
            yield next_items
            next_items = tuple(next(x, None) for x in iterators)
    return all(x1 == x2 for x1, x2 in func_strict_zip(v1, v2))


def is_vector_ne_vector(v1, v2):
    """Return True if Vector `a` is Not Equal To Vector `b`.
    Otherwise, Return False.

    Warning: if both Vectors don't have same length. it will raise ValueError.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(x, None) for x in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                raise ValueError(EM_NOT_SAME_LENGTH)
            #---- end check
            yield next_items
            next_items = tuple(next(x, None) for x in iterators)
    return all(x1 != x2 for x1, x2 in func_strict_zip(v1, v2))


def is_vector_gt_vector(v1, v2):
    """Return True if Vector `a` is Greater Than Vector `b`.
    Otherwise, Return False.

    Warning: if both Vectors don't have same length. it will raise ValueError.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(x, None) for x in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                raise ValueError(EM_NOT_SAME_LENGTH)
            #---- end check
            yield next_items
            next_items = tuple(next(x, None) for x in iterators)
    return all(x1 > x2 for x1, x2 in func_strict_zip(v1, v2))


def is_vector_ge_vector(v1, v2):
    """Return True if Vector `a` is Greater Than Or Equal To Vector `b`.
    Otherwise, Return False.

    Warning: if both Vectors don't have same length. it will raise ValueError.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(x, None) for x in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                raise ValueError(EM_NOT_SAME_LENGTH)
            #---- end check
            yield next_items
            next_items = tuple(next(x, None) for x in iterators)
    return all(x1 >= x2 for x1, x2 in func_strict_zip(v1, v2))


#----------------- Compassion With Value
def is_vector_lt_value(any_vector, value):
    """Return True if all value of vector are Less Than specific Number.
    Otherwise, Return False.
    """
    return all(x < value for x in any_vector)


def is_vector_le_value(any_vector, value):
    """Return True if all value of vector are Less Than Or Equal To a Number.
    Otherwise, Return False.
    """
    return all(x <= value for x in any_vector)


def is_vector_eq_value(any_vector, value):
    """Return True if all value of vector are Equal To specific Number.
    Otherwise, Return False.
    """
    return all(x == value for x in any_vector)


def is_vector_ne_value(any_vector, value):
    """Return True if all value of vector are Not Equal To specific Number.
    Otherwise, Return False.
    """
    return all(x != value for x in any_vector)


def is_vector_gt_value(any_vector, value):
    """Return True if all value of vector are Greater Than specific Number.
    Otherwise, Return False.
    """
    return all(x > value for x in any_vector)


def is_vector_ge_value(any_vector, value):
    """Return True if all value of vector are Greater Than Or Equal To a Number.
    Otherwise, Return False.
    """
    return all(x >= value for x in any_vector)


#------------------ Compassion With Zero
def is_vector_negative_not_zero(any_vector):
    """Return True if all value of vector are Less Than 0.
    Otherwise, Return False.
    """
    return all(x < 0 for x in any_vector)


def is_vector_negative(any_vector):
    """Return True if all value of vector are Less Than Or Equal To 0.
    Otherwise, Return False.
    """
    return all(x <= 0 for x in any_vector)


def is_vector_eq_zero(any_vector):
    """Return True if All value of vector are Equal To 0.
    Otherwise, Return False.
    """
    return all(x == 0 for x in any_vector)


def is_vector_ne_zero(any_vector):
    """Return True if All value of vector are NOT Equal To 0.
    Otherwise, Return False.
    """
    return all(x != 0 for x in any_vector)


def is_vector_positive_not_zero(any_vector):
    """Return True if All value of vector are Greater Than 0.
    Otherwise, Return False.
    """
    return all(x > 0 for x in any_vector)


def is_vector_positive(any_vector):
    """Return True if All value of vector are Greater Than Or Equal To 0.
    Otherwise, Return False.
    """
    return all(x >= 0 for x in any_vector)


#-------------------- Compassion isclose
def is_vector_close_vector(v1, v2, rel_tol=1e-09, abs_tol=0.0):
    """Return True if All value in First Vector are Close To Second Vector.
    Otherwise, Return False.

    Warning: if both Vectors don't have same length. it will raise ValueError.
    """
    def func_strict_zip(iter1, iter2):
        iterators = (iter(iter1), iter(iter2))
        next_items = tuple(next(x, None) for x in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                raise ValueError(EM_NOT_SAME_LENGTH)
            #---- end check
            yield next_items
            next_items = tuple(next(x, None) for x in iterators)
    return all(isclose(x1, x2, rel_tol=rel_tol, abs_tol=abs_tol)
               for x1, x2 in func_strict_zip(v1, v2))


def is_vector_close_value(any_vector, value, rel_tol=1e-09, abs_tol=0.0):
    """Return True if All value of vector are Close To specific Number.
    Otherwise, Return False.
    """
    return all(isclose(x, value, rel_tol=rel_tol, abs_tol=abs_tol)
               for x in any_vector)


def is_vector_close_zero(any_vector, abs_tol=epsilon):
    """Return True if All value of vector are Close To 0.
    Otherwise, Return False.
    """
    return all(isclose(x, 0, abs_tol=abs_tol) for x in any_vector)


#---------------------------- Nan or Inf
def is_vector_nan_or_inf(any_vector, is_any=False):
    """Return True if value of Vector is ``float("nan")`` (Not a Number) or
    ``float("inf")`` (Infinite). Otherwise, Return False.

    Note: if ``is_any`` is True. Return True if Any value in Vector is
    ``float("nan")`` Or ``float("inf")``. Otherwise, Return False.
    if ``is_any`` is False. Return True if All value in Vector is
    ``float("nan")`` Or ``float("inf")``. Otherwise, Return False.
    """
    if is_any:
        return any((math.isnan(x) or math.isinf(x)) for x in any_vector)
    return all((math.isnan(x) or math.isinf(x)) for x in any_vector)


is_vector_inf_or_nan = is_vector_nan_or_inf  # :D


def is_vector_nan(any_vector, is_any=False):
    """Return True if value of Vector is ``float("nan")`` (Not a Number).
    Otherwise, Return False.

    Note: if ``is_any`` is True. Return True if Any value in Vector is
    ``float("nan")``. Otherwise, Return False.
    if ``is_any`` is False. Return True if All value in Vector is
    ``float("nan")``. Otherwise, Return False.
    """
    if is_any:
        return any(math.isnan(x) for x in any_vector)
    return all(math.isnan(x) for x in any_vector)


def is_vector_inf(any_vector, is_any=False):
    """Return True if value of Vector is ``float("inf")`` (Infinite).
    Otherwise, Return False.

    Note: if ``is_any`` is True. Return True if Any value in Vector is
    ``float("inf")``. Otherwise, Return False.
    if ``is_any`` is False. Return True if All value in Vector is
    ``float("inf")``. Otherwise, Return False.
    """
    if is_any:
        return any(math.isinf(x) for x in any_vector)
    return all(math.isinf(x) for x in any_vector)


#----------------------- Math Operations
def dot_product_vectors(any_vector, *more_vectors):
    """Return Dot Product between Vectors.

    Warning: if all Vectors don't have same length. it will raise ValueError.

    Examples:

    >>> v1 = (7, 9)
    >>> v2 = (0.5, 2)
    >>> v3 = (8, -3)
    >>> print(dot_product_vectors(v1, v2, v3))
    -26.0
    >>> v4 = [1, -90, 6]  # works between any Iterable
    >>> v5 = (10, 0.5, 7)
    >>> print(dot_product_vectors(v4, v5))
    7.0
    """
    def func_strict_zip(*iters):
        iterators = tuple(iter(it) for it in iters)
        next_items = tuple(next(x, None) for x in iterators)
        while all((x is not None) for x in next_items):
            #---- check
            if None in next_items:
                raise ValueError(EM_NOT_SAME_LENGTH)
            #---- end check
            yield next_items
            next_items = tuple(next(x, None) for x in iterators)
    def func_mul(*numbers):
        result = 1
        for n in numbers:
            result *= n
        return result
    return sum(func_mul(*v)
               for v in func_strict_zip(any_vector, *more_vectors))


def distance_vectors_sq(from_v1, to_v2):
    """Give Square of Distance Between 2 Vectors (Must have same length).

    Warning: in case Vectors don't have same length. it will raise IndexError.

    Examples:

    >>> v1_dist = (1, 70)
    >>> v2_dist = (-10, 5)
    >>> print(distance_vectors_sq(v1_dist, v2_dist))
    4346
    >>> v1_dist = [1, 20, 5]  # works with any Sequence
    >>> v2_dist = (0, -5, 10)
    >>> print(distance_vectors_sq(v1_dist, v2_dist))
    651
    """
    check_is_length_obj(len(from_v1), to_v2)
    return sum(map(lambda x1, x2: (x1 - x2) ** 2, from_v1, to_v2))


def distance_vectors(from_v1, to_v2):
    """Give Distance Between 2 Vectors (Must have same length).

    Warning: in case Vectors don't have same length. it will raise IndexError.

    Examples:

    >>> v1_dist = (1, 70)
    >>> v2_dist = (-10, 5)
    >>> print(distance_vectors(v1_dist, v2_dist))
    65.92419889539804
    >>> v1_dist = [1, 20, 5]  # works with any Sequence
    >>> v2_dist = (0, -5, 10)
    >>> print(distance_vectors(v1_dist, v2_dist))
    25.514701644346147
    """
    check_is_length_obj(len(from_v1), to_v2)
    return sum(map(lambda x1, x2: (x1 - x2) ** 2, from_v1, to_v2)) ** 0.5


def magnitude_vector_sq(any_vector):
    """Return Square of Euclidean norm (or magnitude) of Iterable of Numbers
    (float or integer).

    Examples:

    >>> v1 = (1, 70)
    >>> print(magnitude_vector_sq(v1))
    4901
    >>> v2 = [-10, 5, 2]
    >>> print(magnitude_vector_sq(v2))
    129
    >>> v3 = (0.2, 0.5)
    >>> result = magnitude_vector_sq(v3)  # float point :[
    >>> print(round(result, 15))
    0.29
    """
    return sum(x ** 2 for x in any_vector)


def magnitude_vector(any_vector):
    """Return Euclidean norm (or magnitude) of Iterable of Numbers
    (float or integer).

    Examples:

    >>> v1 = (1, 70)
    >>> print(magnitude_vector(v1))
    70.00714249274856
    >>> v2 = [-10, 5, 2]
    >>> print(magnitude_vector(v2))
    11.357816691600547
    >>> v3 = (0, 0)
    >>> print(magnitude_vector(v3))
    0.0
    """
    return sum(x ** 2 for x in any_vector) ** 0.5


def angle_vectors(v, u):
    """Return angle (in radians [0, pi]) between two Vectors in N-Dimension.

    Warning: if Vectors don't have same length. it will raise IndexError.

    Info: https://en.wikipedia.org/wiki/Angle#In_space

    Examples:

    >>> vector1, vector2 = (0, 1), (1, 1)
    >>> print(angle_vectors(vector1, vector2))  # output: pi/4
    0.7853981633974484
    >>> vector3, vector4 = (1, 1, 1), (-1, -1, -1)
    >>> print(angle_vectors(vector3, vector4))  # output: pi/4
    3.141592653589793
    """
    # Info: using formula `v.u = cos(O)*|u|*|v|` <=> `O = acos((v.u)/(|u|*|v|))`
    length = check_is_length_obj(len(v), u)
    dot_product = sum(v[i] * u[i] for i in range(length))
    v_magnitude = sum(x*x for x in v) ** 0.5
    u_magnitude = sum(x*x for x in u) ** 0.5
    return math.acos(max(-1, min(dot_product / (v_magnitude * u_magnitude), 1)))


def vector_normalize(any_vector):
    """Return a Normalized Vector.

    Note: if Euclidean norm (or Magnitude) of Vector Equal 0. Return as it is.

    Examples:

    >>> v1 = [1, 2]
    >>> result1 = vector_normalize(v1)  # Return an iterator (map)
    >>> print(list(result1))
    [0.4472135954999579, 0.8944271909999159]
    >>> v2 = (1.5, 10, -2)  # work with Any Sequence of Numbers (float or int)
    >>> result2 = vector_normalize(v2)
    >>> print(list(result2))
    [0.14552137502179976, 0.9701425001453319, -0.19402850002906638]
    >>> v3 = (0, 0, 0)
    >>> print(vector_normalize(v3))  # return it as it is
    (0, 0, 0)
    >>> v4 = [0, 0]
    >>> print(vector_normalize(v4))  # return it as it is
    [0, 0]
    """
    if any(any_vector):
        magnitude = sum(x ** 2 for x in any_vector) ** 0.5
        return iter(x / magnitude for x in any_vector)
    return any_vector


def is_vector_normalized(any_vector):
    """Return True if vector is normalized, Otherwise Return False."""
    return isclose(sum(x ** 2 for x in any_vector), 1)


def vector_direction(from_v1, to_v2):
    """Return Normalized Vector of direction between 2 Vectors.

    Warning: in case vectors doesn't have same length. it will raise IndexError.

    Examples:

    >>> point_v1 = (10, 10)
    >>> point_v2 = (1, 1)
    >>> direction_v1 = vector_direction(point_v1, point_v2)
    >>> print(list(direction_v1))
    [0.7071067811865476, 0.7071067811865476]
    >>> point_v3 = (-1, 5, 9)
    >>> point_v4 = (18, 0, -10)
    >>> direction_v2 = vector_direction(point_v3, point_v4)
    >>> print(list(direction_v2))
    [-0.6951736466013722, 0.18294043331615056, 0.6951736466013722]
    """
    check_is_length_obj(len(from_v1), to_v2)
    magnitude_sq = sum(map(lambda x1, x2: (x1 - x2) ** 2, from_v1, to_v2))
    if magnitude_sq:
        return map(lambda x1, x2: (x1 - x2) / (magnitude_sq ** 0.5), from_v1,
                   to_v2)
    return map(lambda x1, x2: x1 - x2, from_v1, to_v2)


def vector_reflect_vector(any_vector, normal_vector):
    """Return Reflect any Vector with Normal Vector.
    formula used for Reflect: v - 2(v·n)n.

    Warning: in case Vectors doesn't have same length. it will raise IndexError.

    Info: https://en.wikipedia.org/wiki/Reflection_(mathematics)

    Examples:

    >>> v1, n1 = [10, 2], [0.5, 0]
    >>> print(list(vector_reflect_vector(v1, n1)))
    [5.0, 2.0]
    >>> v2, n2 = [5, 0.4, -1], (0.5, -1, 2)  # work with any Sequence
    >>> print(list(vector_reflect_vector(v2, n2)))
    [4.9, 0.6, -1.4]
    """
    check_is_length_obj(len(any_vector), normal_vector)
    v_dot_n = sum(map(lambda v, n: v*n, any_vector, normal_vector))
    return map(lambda v, n: v - (2 * v_dot_n * n), any_vector, normal_vector)


def vector_midpoint(v1, v2):
    """Return Coordinate of midpoint between 2 Points/Vectors.

    Warning: in case vectors doesn't have same length. it will raise IndexError.

    Examples:

    >>> point_v1 = (7, 9)
    >>> point_v2 = (1, 2)
    >>> mid_point1 = vector_midpoint(point_v1, point_v2)
    >>> print(list(mid_point1))
    [4.0, 5.5]
    >>> point_v3 = (-1, 5, 9)
    >>> point_v4 = (18, 7, -10)
    >>> mid_point2 = vector_midpoint(point_v3, point_v4)
    >>> print(list(mid_point2))
    [8.5, 6.0, -0.5]
    """
    check_is_length_obj(len(v1), v2)
    return map(lambda x1, x2: (x1 + x2) / 2, v1, v2)


def vector_clamp_values(any_vector, min_value, max_value):
    """Return Clamp of Vector."""
    return iter(max(min_value, min(x, max_value)) for x in any_vector)


def vector_clamp_vectors(any_vector, min_vector, max_vector):
    """Return Clamp of Vector using vectors.

    Warning: in case vectors doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(any_vector), min_vector, max_vector)
    return map(lambda x, min_x, max_x: max(min_x, min(x, max_x)), any_vector,
               min_vector, max_vector)


def vector_round(any_vector, ndigits=None):
    """Return Round Vector."""
    return iter(round(x, ndigits=ndigits) for x in any_vector)


def vector_ceil(any_vector):
    """Return Ceiling of Vector."""
    return iter(math.ceil(x) for x in any_vector)


def vector_floor(any_vector):
    """Return Floor of Vector."""
    return iter(math.floor(x) for x in any_vector)

def vector_trunc(any_vector):
    """Return Truncates of Vector."""
    return iter(math.trunc(x) for x in any_vector)


def vector_negative(any_vector):
    """Return negative (changing sign) of Vector."""
    return iter(-x for x in any_vector)


def vector_abs(any_vector):
    """Return absolute of Vector."""
    return iter(abs(x) for x in any_vector)


def vector_zero(n):
    """Return Vector length ``n`` full of Zero."""
    return iter([0]*n)


def vector_from_matrix(any_matrix):
    """Return Vector from Any Matrix as List.

    Examples:

    >>> matrix1 = [[0, 1, 0], [0, 1, 2]]
    >>> print(list(vector_from_matrix(matrix1)))
    [0, 1, 0, 0, 1, 2]
    >>> matrix2 = [[0, 1, 0, -4], [0, 1, 2, 3], [1, 2, 7, 10], [9, 7, -1, 0]]
    >>> print(list(vector_from_matrix(matrix2)))
    [0, 1, 0, -4, 0, 1, 2, 3, 1, 2, 7, 10, 9, 7, -1, 0]
    """
    return iter(column for row in any_matrix for column in row)


def string_format_vector(any_vector, format_spec):
    """Return string formated of Vector.

    Examples:

    >>> vector1 = [1, 2, 3, 4, 5, 6]
    >>> print(string_format_vector(vector1, ".2f"))
    [1.00, 2.00, 3.00, 4.00, 5.00, 6.00]
    >>> vector2 = [1, 2, 3, 4, 5, 6]
    >>> print(string_format_vector(vector2, "3d"))
    [  1,   2,   3,   4,   5,   6]
    """
    return "[%s]" % ", ".join(format(x, format_spec) for x in any_vector)

#----------------------------- Vector2 Functions -------------------------------
pass  # placeholder

#----------------------------- Vector3 Functions -------------------------------
def vector3_cross_product_vector(v, u):
    """Return Cross Product between 2 Vectors {1, 2, 3}-Dimension.

    Warning: if Vectors don't have same length. it will raise IndexError.

    Warning: if any Vectors is not {1, 2, 3}-Dimension.
    it will raise ValueError.

    Info: https://en.wikipedia.org/wiki/Cross_product#Definition

    Examples:

    >>> v1_cross, v2_cross = [10], [-2]
    >>> print(vector3_cross_product_vector(v1_cross, v2_cross))
    (0, 0, 0)
    >>> v3_cross, v4_cross = (1, 2), (10, 7)
    >>> print(vector3_cross_product_vector(v3_cross, v4_cross))
    (0, 0, -13)
    >>> v5_cross, v6_cross = (1, 2, 10), (10, 7, 3)
    >>> print(vector3_cross_product_vector(v5_cross, v6_cross))
    (-64, 97, -13)
    """
    length = check_is_length_obj(len(v), u)
    if length == 1:
        return 0, 0, 0
    elif length == 2:
        return 0, 0, (v[0] * u[1]) - (v[1] * u[0])
    elif length == 3:
        return ((v[1] * u[2]) - (v[2] * u[1]),
                (v[2] * u[0]) - (v[0] * u[2]),
                (v[0] * u[1]) - (v[1] * u[0]))
    else:
        raise ValueError("Expected Vectors be either {1-2-3}-Dimension. got: %i"
                         % length)


def axis_angle_from_quaternion(quaternion):
    """Return Axis and Angle (in radians [0, 2*pi]) in Tuple from Quaternion."""
    axis, w = quaternion[:3], quaternion[3]
    angle = 2 * math.acos(w)
    num_sq = 1 - pow(w, 2)
    if num_sq:
        return tuple(x / (num_sq ** 0.5) for x in axis), angle
    return axis, angle


def axis_angle_from_matrix_3x3(any_matrix_3x3):
    """Return Axis and Angle (in radians [0, 2*pi]) in Tuple from Matrix 3x3."""
    # Doubles conversion: Matrix 3x3 -> Quaternion -> Axis Angle
    a0_0, a0_1, a0_2 = any_matrix_3x3[0]
    a1_0, a1_1, a1_2 = any_matrix_3x3[1]
    a2_0, a2_1, a2_2 = any_matrix_3x3[2]
    trace = a0_0 + a1_1 + a2_2
    if trace > 0:
        s = 0.5 / (trace + 1.0) ** 0.5
        axis = ((a2_1 - a1_2) * s, (a0_2 - a2_0) * s, (a1_0 - a0_1) * s)
        w = 0.25 / s
    elif (a0_0 > a1_1) and (a0_0 > a2_2):
        s = 2.0 * (1.0 + a0_0 - a1_1 - a2_2) ** 0.5
        axis = (0.25 * s, (a0_1 + a1_0) / s, (a0_2 + a2_0) / s)
        w = (a2_1 - a1_2) / s
    elif a1_1 > a2_2:
        s = 2.0 * (1.0 - a0_0 + a1_1 - a2_2) ** 0.5
        axis = ((a0_1 + a1_0) / s, 0.25 * s, (a1_2 + a2_1) / s)
        w = (a0_2 - a2_0) / s
    else:
        s = 2.0 * (1.0 - a0_0 - a1_1 + a2_2) ** 0.5
        axis = ((a0_2 + a2_0) / s, (a1_2 + a2_1) / s, 0.25 * s)
        w = (a1_0 - a0_1) / s
    w = max(-1, max(w, 1))
    angle = 2 * math.acos(w)
    num_sq = 1 - pow(w, 2)
    if num_sq:
        return tuple(x / (num_sq ** 0.5) for x in axis), angle
    return axis, angle


def axis_angle_from_euler(yaw, pitch, roll, order):
    """Return Axis and Angle (in radians [0, 2*pi]) in Tuple from Euler Angle.

    Warning: ``yaw`` and ``pitch`` and ``roll`` all in radians.
    also be Careful about Gimbal Lock.

    Warning: ``order`` must be string for order axis rotation for Euler angles
    (a.k.a. Tait–Bryan angles) either uppercase or lowercase or mixed
    (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
    or it will raise ValueError.
    """
    # Doubles conversion: Euler Angles -> Quaternion -> Axis angle
    order = check_is_order_euler_supported(order.upper())
    yaw, pitch, roll = (yaw % tau) / 2, (pitch % tau) / 2, (roll % tau) / 2
    # get function from ``math``
    cos, sin = math.cos, math.sin
    func_mul_quaternion = lambda a, b, c: (  # x, y, z
        (sin(a) * cos(b) * cos(c)) + (cos(a) * sin(b) * sin(c)),
        (cos(a) * sin(b) * cos(c)) - (sin(a) * cos(b) * sin(c)),
        (sin(a) * sin(b) * cos(c)) + (cos(a) * cos(b) * sin(c)),
        (cos(a) * cos(b) * cos(c)) - (sin(a) * sin(b) * sin(c)))
    if order == "XYZ":
        x, y, z, w = func_mul_quaternion(yaw, pitch, roll)
    elif order == "XZY":
        x, y, z, w = func_mul_quaternion(yaw, roll, pitch)
    elif order == "YXZ":
        x, y, z, w = func_mul_quaternion(pitch, yaw, roll)
    elif order == "YZX":
        x, y, z, w = func_mul_quaternion(roll, yaw, pitch)
    elif order == "ZXY":
        x, y, z, w = func_mul_quaternion(pitch, roll, yaw)
    else:  # order == "ZYX"
        x, y, z, w = func_mul_quaternion(roll, pitch, yaw)
    axis, w = (x, y, z), max(-1, min(w, 1))
    angle = 2 * math.acos(w)
    num_sq = 1 - pow(w, 2)
    if num_sq:
        return tuple(x1 / (num_sq ** 0.5) for x1 in axis), angle
    return axis, angle


def euler_from_matrix_3x3(any_matrix_3x3, order):
    """Return Euler Angle (yaw, pitch, roll) as Tuple from Matrix 3x3.

    Warning: ``order`` must be string for order axis rotation for Euler angles
    (a.k.a. Tait–Bryan angles) either uppercase or lowercase or mixed
    (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
    or it will raise ValueError.

    Note: in the output both of ``yaw`` and ``roll`` are between [-pi, pi],
    and ``pitch`` is between [-pi/2, pi/2] all in radians.
    """
    order = check_is_order_euler_supported(order.upper())
    a0_0, a0_1, a0_2 = any_matrix_3x3[0]
    a1_0, a1_1, a1_2 = any_matrix_3x3[1]
    a2_0, a2_1, a2_2 = any_matrix_3x3[2]
    # get function from ``math``
    atan2, asin = math.atan2, math.asin
    if order == "XYZ":
        pitch_value = max(-1, min(a0_2, 1))
        return atan2(-a1_2, a2_2), asin(pitch_value), atan2(-a0_1, a0_0)
    elif order == "XZY":
        pitch_value = max(-1, min(-a0_1, 1))
        return atan2(a2_1, a1_1), asin(pitch_value), atan2(a0_2, a0_0)
    elif order == "YXZ":
        pitch_value = max(-1, min(-a1_2, 1))
        return atan2(a0_2, a2_2), asin(pitch_value), atan2(a1_0, a1_1)
    elif order == "YZX":
        pitch_value = max(-1, min(a1_0, 1))
        return atan2(-a2_0, a0_0), asin(pitch_value), atan2(-a1_2, a1_1)
    elif order == "ZYX":
        pitch_value = max(-1, min(-a2_0, 1))
        return atan2(a1_0, a0_0), asin(pitch_value), atan2(a2_1, a2_2)
    else:  # ZXY
        pitch_value = max(-1, min(a2_1, 1))
        return atan2(-a0_1, a1_1), asin(pitch_value), atan2(-a2_0, a2_2)


def euler_from_quaternion(quaternion, order):
    """Return Euler Angle (yaw, pitch, roll) as Tuple from Quaternion.

    Warning: be Careful about ZeroDivision in case ``quaternion`` Equal To 0.

    Warning: ``order`` must be string for order axis rotation for Euler angles
    (a.k.a. Tait–Bryan angles) either uppercase or lowercase or mixed
    (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
    or it will raise ValueError.

    Note: in the output both of ``yaw`` and ``roll`` are between [-pi, pi],
    and ``pitch`` is between [-pi/2, pi/2] all in radians.
    """
    # Doubles conversion: Quaternion -> Matrix 3x3 -> Euler Angles.
    x, y, z, w = quaternion
    x_2, y_2, z_2, w_2 = x ** 2, y ** 2, z ** 2, w ** 2
    x_y, x_z, x_w = x * y, x * z, x * w
    y_z, y_w = y * z, y * w
    z_w = z * w
    inv = 1 / (x_2 + y_2 + z_2 + w_2)
    # get function from ``math``
    atan2, asin = math.atan2, math.asin
    if order == "XYZ":
        return (atan2(-2.0 * (y_z - x_w) * inv, (-x_2 - y_2 + z_2 + w_2) * inv),
                asin(max(-1, min(2.0 * (x_z + y_w) * inv, 1))),
                atan2(-2.0 * (x_y - z_w) * inv, (x_2 - y_2 - z_2 + w_2) * inv))
    elif order == "XZY":
        return (atan2(2.0 * (y_z + x_w) * inv, (-x_2 + y_2 - z_2 + w_2) * inv),
                asin(max(-1, min(-2.0 * (x_y - z_w) * inv, 1))),
                atan2(2.0 * (x_z + y_w) * inv, (x_2 - y_2 - z_2 + w_2) * inv))
    elif order == "YXZ":
        return (atan2(2.0 * (x_z + y_w) * inv, (-x_2 - y_2 + z_2 + w_2) * inv),
                asin(max(-1, min(-2.0 * (y_z - x_w) * inv, 1))),
                atan2(2.0 * (x_y + z_w) * inv, (-x_2 + y_2 - z_2 + w_2) * inv))
    elif order == "YZX":
        return (atan2(-2.0 * (x_z - y_w) * inv, (x_2 - y_2 - z_2 + w_2) * inv),
                asin(max(-1, min(2.0 * (x_y + z_w) * inv, 1))),
                atan2(-2.0 * (y_z - x_w) * inv, (-x_2 + y_2 - z_2 + w_2) * inv))
    elif order == "ZYX":
        return (atan2(2.0 * (x_y + z_w) * inv, (x_2 - y_2 - z_2 + w_2) * inv),
                asin(max(-1, min(-2.0 * (x_z - y_w) * inv, 1))),
                atan2(2.0 * (y_z + x_w) * inv, (-x_2 - y_2 + z_2 + w_2) * inv))
    else:  # ZXY
        return (atan2(-2.0 * (x_y - z_w) * inv, (-x_2 + y_2 - z_2 + w_2) * inv),
                asin(max(-1, min(2.0 * (y_z + x_w) * inv, 1))),
                atan2(-2.0 * (x_z - y_w) * inv, (-x_2 - y_2 + z_2 + w_2) * inv))


def euler_from_axis_angle(axis, angle, order):
    """Return Euler Angle (yaw, pitch, roll) as Tuple from Axis and Angle
    (in radians).

    Warning: be Careful about ZeroDivision in case ``axis`` Equal To 0.

    Warning: ``order`` must be string for order axis rotation for Euler angles
    (a.k.a. Tait–Bryan angles) either uppercase or lowercase or mixed
    (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
    or it will raise ValueError.

    Note: in the output both of ``yaw`` and ``roll`` are between [-pi, pi],
    and ``pitch`` is between [-pi/2, pi/2] all in radians.
    """
    # Doubles conversion: Axis angle -> Quaternion -> Euler Angles
    order = check_is_order_euler_supported(order.upper())
    angle = (angle % tau) / 2
    sin_angle = math.sin(angle)
    x, y, z = [n * sin_angle for n in axis]
    w = math.cos(angle)
    x_2, y_2, z_2, w_2 = x ** 2, y ** 2, z ** 2, w ** 2
    x_y, x_z, x_w = x * y, x * z, x * w
    y_z, y_w = y * z, y * w
    z_w = z * w
    inv = 1 / (x_2 + y_2 + z_2 + w_2)
    # get function from ``math``
    atan2, asin = math.atan2, math.asin
    if order == "XYZ":
        return (atan2(-2.0 * (y_z - x_w) * inv, (-x_2 - y_2 + z_2 + w_2) * inv),
                asin(max(-1, min(2.0 * (x_z + y_w) * inv, 1))),
                atan2(-2.0 * (x_y - z_w) * inv, (x_2 - y_2 - z_2 + w_2) * inv))
    elif order == "XZY":
        return (atan2(2.0 * (y_z + x_w) * inv, (-x_2 + y_2 - z_2 + w_2) * inv),
                asin(max(-1, min(-2.0 * (x_y - z_w) * inv, 1))),
                atan2(2.0 * (x_z + y_w) * inv, (x_2 - y_2 - z_2 + w_2) * inv))
    elif order == "YXZ":
        return (atan2(2.0 * (x_z + y_w) * inv, (-x_2 - y_2 + z_2 + w_2) * inv),
                asin(max(-1, min(-2.0 * (y_z - x_w) * inv, 1))),
                atan2(2.0 * (x_y + z_w) * inv, (-x_2 + y_2 - z_2 + w_2) * inv))
    elif order == "YZX":
        return (atan2(-2.0 * (x_z - y_w) * inv, (x_2 - y_2 - z_2 + w_2) * inv),
                asin(max(-1, min(2.0 * (x_y + z_w) * inv, 1))),
                atan2(-2.0 * (y_z - x_w) * inv, (-x_2 + y_2 - z_2 + w_2) * inv))
    elif order == "ZYX":
        return (atan2(2.0 * (x_y + z_w) * inv, (x_2 - y_2 - z_2 + w_2) * inv),
                asin(max(-1, min(-2.0 * (x_z - y_w) * inv, 1))),
                atan2(2.0 * (y_z + x_w) * inv, (-x_2 - y_2 + z_2 + w_2) * inv))
    else:  # ZXY
        return (atan2(-2.0 * (x_y - z_w) * inv, (-x_2 + y_2 - z_2 + w_2) * inv),
                asin(max(-1, min(2.0 * (y_z + x_w) * inv, 1))),
                atan2(-2.0 * (x_z - y_w) * inv, (-x_2 - y_2 + z_2 + w_2) * inv))


def euler_from_euler(yaw, pitch, roll, input_order, output_order):
    """Return Euler Angle (yaw, pitch, roll) as Tuple from another Euler Angle
    (all in radians).

    Warning: Be Careful about Gimbal Lock.

    Warning: ``input_order`` and ``output_order`` must be string for order axis
    rotation for Euler Angles (a.k.a. Tait–Bryan angles) either uppercase or
    lowercase or mixed (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
    or it will raise ValueError.
    """
    # Doubles conversion: Euler Angles -> Matrix 3x3 -> Euler Angles
    input_order = check_is_order_euler_supported(input_order.upper())
    output_order = check_is_order_euler_supported(output_order.upper())
    c_y, s_y = math.cos(yaw), math.sin(yaw)
    c_p, s_p = math.cos(pitch), math.sin(pitch)
    c_r, s_r = math.cos(roll), math.sin(roll)
    if input_order == "XYZ":
        matrix_3x3 = [[c_p * c_r, -c_p * s_r, s_p],
                      [(c_y * s_r) + (s_y * s_p * c_r),
                       (c_y * c_r) - (s_y * s_p * s_r), -s_y * c_p],
                      [(s_y * s_r) - (c_y * s_p * c_r),
                       (s_y * c_r) + (c_y * s_p * s_r), c_y * c_p]]
    elif input_order == "XZY":
        matrix_3x3 = [[c_p * c_r, -s_p, c_p * s_r],
                      [(c_y * s_p * c_r) + (s_y * s_r), c_y * c_p,
                       (c_y * s_p * s_r) - (s_y * c_r)],
                      [(s_y * s_p * c_r) - (c_y * s_r), s_y * c_p,
                       (s_y * s_p * s_r) + (c_y * c_r)]]
    elif input_order == "YXZ":
        matrix_3x3 = [
            [(s_y * s_p * s_r) + (c_y * c_r), (s_y * s_p * c_r) - (c_y * s_r),
             s_y * c_p], [c_p * s_r, c_p * c_r, -s_p],
            [(c_y * s_p * s_r) - (s_y * c_r), (c_y * s_p * c_r) + (s_y * s_r),
             c_y * c_p]]
    elif input_order == "YZX":
        matrix_3x3 = [[c_y * c_p, (s_y * s_r) - (c_y * s_p * c_r),
                       (s_y * c_r) + (c_y * s_p * s_r)],
                      [s_p, c_p * c_r, -c_p * s_r],
                      [-s_y * c_p, (c_y * s_r) + (s_y * s_p * c_r),
                       (c_y * c_r) - (s_y * s_p * s_r)]]
    elif input_order == "ZYX":
        matrix_3x3 = [[c_y * c_p, (c_y * s_p * s_r) - (s_y * c_r),
                       (c_y * s_p * c_r) + (s_y * s_r)],
                      [c_y * c_p, (s_y * s_p * s_r) + (c_y * c_r),
                       (s_y * s_p * c_r) - (c_y * s_r)],
                      [-s_p, c_p * s_r, c_p * c_r]]
    else:  # input_order == ZXY
        matrix_3x3 = [[(c_y * c_r) - (s_y * s_p * s_r), -s_y * c_p,
                       (c_y * s_r) + (s_y * s_p * c_r)],
                      [(s_y * c_r) + (c_y * s_p * s_r), c_y * c_p,
                       (s_y * s_p) - (c_y * s_p * c_r)],
                      [-s_y * c_p, s_p, c_p * c_r]]
    a0_0, a0_1, a0_2 = matrix_3x3[0]
    a1_0, a1_1, a1_2 = matrix_3x3[1]
    a2_0, a2_1, a2_2 = matrix_3x3[2]
    # get function from ``math``
    atan2, asin = math.atan2, math.asin
    if output_order == "XYZ":
        pitch_value = max(-1, min(a0_2, 1))
        return atan2(-a1_2, a2_2), asin(pitch_value), atan2(-a0_1, a0_0)
    elif output_order == "XZY":
        pitch_value = max(-1, min(-a0_1, 1))
        return atan2(a2_1, a1_1), asin(pitch_value), atan2(a0_2, a0_0)
    elif output_order == "YXZ":
        pitch_value = max(-1, min(-a1_2, 1))
        return atan2(a0_2, a2_2), asin(pitch_value), atan2(a1_0, a1_1)
    elif output_order == "YZX":
        pitch_value = max(-1, min(a1_0, 1))
        return atan2(-a2_0, a0_0), asin(pitch_value), atan2(-a1_2, a1_1)
    elif output_order == "ZYX":
        pitch_value = max(-1, min(-a2_0, 1))
        return atan2(a1_0, a0_0), asin(pitch_value), atan2(a2_1, a2_2)
    else:  # output_order == ZXY
        pitch_value = max(-1, min(a2_1, 1))
        return atan2(-a0_1, a1_1), asin(pitch_value), atan2(-a2_0, a2_2)


#----------------------------- Vector4 Functions -------------------------------
def quaternion_identity():
    """Return identity of Quaternion (a.k.a. Vector4) as Tuple."""
    return 0, 0, 0, 1


def quaternion_multiply(q1, q2):
    """Return Multiplication between 2 Quaternions (a.k.a. Vector4) as Tuple.

    Examples:

    >>> quaternion1 = (1, 0.4, 1, 0.6)
    >>> quaternion2 = [0.8, 2, 7, 1]  # work with any Sequence of Numbers
    >>> print(quaternion_multiply(quaternion1, quaternion2))
    (2.2800000000000002, -4.6, 6.88, -8.0)
    >>> print(quaternion_multiply(quaternion2, quaternion1))  # Not the Same !!!
    (0.6799999999999997, 7.8, 3.5200000000000005, -8.0)
    >>> quaternion3 = quaternion_identity()  # (x=0, y=0, z=0, w=1)
    >>> print(quaternion_multiply(quaternion1, quaternion3))
    (1.0, 0.4, 1.0, 0.6)
    >>> print(quaternion_multiply(quaternion1, quaternion3))
    (1.0, 0.4, 1.0, 0.6)
    """
    x1, y1, z1, w1 = q1
    x2, y2, z2, w2 = q2
    return ((x1 * w2) + (w1 * x2) + (y1 * z2) - (z1 * y2),
            (y1 * w2) + (w1 * y2) + (z1 * x2) - (x1 * z2),
            (z1 * w2) + (w1 * z2) + (x1 * y2) - (y1 * x2),
            (w1 * w2) - (x1 * x2) - (y1 * y2) - (z1 * z2))


def quaternion_mul_quaternions(*quaternions, start=(0, 0, 0, 1)):
    """Return Multiplication between Quaternions (a.k.a. Vector4) as Tuple.
    if ``quaternions`` is empty. Return `start`.

    Examples:

    >>> quaternion1 = (1, 0.4, 1, 0.6)
    >>> quaternion2 = [0.8, 2, 7, 1]  # work with any Sequence
    >>> quaternion3 = (0.2, -0.01, 0.5, -1)
    >>> print(quaternion_mul_quaternions(quaternion1, quaternion2, quaternion3))
    (-6.111199999999999, 4.916, -9.9828, 4.058)
    >>> print(quaternion_mul_quaternions(quaternion2, quaternion1, quaternion3))
    (1.6552, -7.356, -9.0868, 6.182)
    >>> quaternion4 = quaternion_identity()  # (x=0, y=0, z=0, w=1)
    >>> print(quaternion_mul_quaternions(quaternion1, quaternion4))
    (1.0, 0.4, 1.0, 0.6)
    >>> print(quaternion_mul_quaternions(quaternion1, quaternion4))
    (1.0, 0.4, 1.0, 0.6)
    """
    result = start
    for q in quaternions:
        result = quaternion_multiply(result, q)
    return result


def quaternion_opposite(quaternion):
    """Return opposite rotation of Quaternion (-x, -y, -z, w) as Tuple."""
    return -quaternion[0], -quaternion[1], -quaternion[2], quaternion[3]


def quaternion_from_axis_angle(axis, angle):
    """Return Quaternion (x, y, z, w) as Tuple from Axis and Angle."""
    angle = (angle % tau) / 2
    sin_angle = math.sin(angle)
    x, y, z = (v * sin_angle for v in axis)
    return x, y, z, math.cos(angle)


def quaternion_from_euler(yaw, pitch, roll, order):
    """Return Quaternion (x, y, z, w) as Tuple from Euler Angle (in radians).

    Warning: ``order`` must be string for order axis rotation for Euler angles
    (a.k.a. Tait–Bryan angles) either uppercase or lowercase or mixed
    (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
    or it will raise ValueError.
    """
    order = check_is_order_euler_supported(order.upper())
    yaw, pitch, roll = (yaw % tau) / 2, (pitch % tau) / 2, (roll % tau) / 2
    # get function from ``math``
    cos, sin = math.cos, math.sin
    func_mul_quaternion = lambda x, y, z: (
        (sin(x) * cos(y) * cos(z)) + (cos(x) * sin(y) * sin(z)),
        (cos(x) * sin(y) * cos(z)) - (sin(x) * cos(y) * sin(z)),
        (sin(x) * sin(y) * cos(z)) + (cos(x) * cos(y) * sin(z)),
        (cos(x) * cos(y) * cos(z)) - (sin(x) * sin(y) * sin(z)))
    if order == "XYZ":
        return func_mul_quaternion(yaw, pitch, roll)
    elif order == "XZY":
        return func_mul_quaternion(yaw, roll, pitch)
    elif order == "YXZ":
        return func_mul_quaternion(pitch, yaw, roll)
    elif order == "YZX":
        return func_mul_quaternion(roll, yaw, pitch)
    elif order == "ZXY":
        return func_mul_quaternion(pitch, roll, yaw)
    else:  # ZYX
        return func_mul_quaternion(roll, pitch, yaw)


def quaternion_from_matrix_3x3(any_matrix_3x3):
    """Return Quaternion (x, y, z, w) as Tuple from Matrix 3x3."""
    a0_0, a0_1, a0_2 = any_matrix_3x3[0]
    a1_0, a1_1, a1_2 = any_matrix_3x3[1]
    a2_0, a2_1, a2_2 = any_matrix_3x3[2]
    trace = a0_0 + a1_1 + a2_2
    if trace > 0:
        s = 0.5 / (trace + 1.0) ** 0.5
        qx = (a2_1 - a1_2) * s
        qy = (a0_2 - a2_0) * s
        qz = (a1_0 - a0_1) * s
        qw = 0.25 / s
    elif (a0_0 > a1_1) and (a0_0 > a2_2):
        s = 2.0 * (1.0 + a0_0 - a1_1 - a2_2) ** 0.5
        qx = 0.25 * s
        qy = (a0_1 + a1_0) / s
        qz = (a0_2 + a2_0) / s
        qw = (a2_1 - a1_2) / s
    elif a1_1 > a2_2:
        s = 2.0 * (1.0 - a0_0 + a1_1 - a2_2) ** 0.5
        qx = (a0_1 + a1_0) / s
        qy = 0.25 * s
        qz = (a1_2 + a2_1) / s
        qw = (a0_2 - a2_0) / s
    else:
        s = 2.0 * (1.0 - a0_0 - a1_1 + a2_2) ** 0.5
        qx = (a0_2 + a2_0) / s
        qy = (a1_2 + a2_1) / s
        qz = 0.25 * s
        qw = (a1_0 - a0_1) / s
    return qx, qy, qz, qw


#------------------------------ Matrix Functions -------------------------------
def matrix_getitem(any_matrix, index):
    """Return items of Any Matrix from index (integer Or slice) Or
    Tuple of 2 index (int Or/And slice). similar to how NumPy array works.

    Examples:

    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> result1 = matrix_getitem(m1, 1)
    >>> print(list(result1))
    [5, 6, 7, 8]
    >>> result2 = matrix_getitem(m1, slice(None, 2))
    >>> print(list(result2))
    [[1, 2, 3, 4], [5, 6, 7, 8]]
    >>> result3 = matrix_getitem(m1, (2, 3))
    >>> print(result3)
    12
    >>> result4 = matrix_getitem(m1, (3, slice(2, None)))
    >>> print(list(result4))
    [15, 16]
    >>> result5 = matrix_getitem(m1, (slice(None, 3), 3))
    >>> print(list(result5))
    [4, 8, 12]
    >>> result6 = matrix_getitem(m1, (slice(None, 3), slice(1, 3)))
    >>> print(list(result6))
    [[2, 3], [6, 7], [10, 11]]
    """
    if isinstance(index, tuple):
        index1, index2 = check_is_tuple_index(index)
        if isinstance(index1, int):
            if isinstance(index2, int):
                return any_matrix[index1][index2]
            else:  # index2 are slice
                return iter(any_matrix[index1][index2])
        # index1 are slice
        return iter(v[index2] for v in any_matrix[index1])
    return iter(any_matrix[index])


def matrix_setitem(any_matrix, index, new_value):
    """Return a new Matrix after changing values from index (integer Or slice)
    tuple of 2 index (integers Or/And slices).
    similar to how NumPy array works. :]

    Warning: if ``any_matrix`` is immutable object. it will raise TypeError.

    Examples:

    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> matrix_setitem(m1, 2, 1)
    >>> m1
    [[1, 2, 3, 4], [5, 6, 7, 8], [1, 1, 1, 1], [13, 14, 15, 16]]
    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> matrix_setitem(m1, 2, [100, 10, 140, 300])
    >>> m1
    [[1, 2, 3, 4], [5, 6, 7, 8], [100, 10, 140, 300], [13, 14, 15, 16]]
    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> matrix_setitem(m1, 2, [[80, 10, 40, 30]])
    >>> m1
    [[1, 2, 3, 4], [5, 6, 7, 8], [80, 10, 40, 30], [13, 14, 15, 16]]
    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> matrix_setitem(m1, 2, [[80], [10], [40], [30]])
    >>> m1
    [[1, 2, 3, 4], [5, 6, 7, 8], [80, 10, 40, 30], [13, 14, 15, 16]]
    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> matrix_setitem(m1, slice(None, 2), 1)
    >>> m1
    [[1, 1, 1, 1], [1, 1, 1, 1], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> matrix_setitem(m1, slice(None, 2), [10, 10, 140, 300])
    >>> m1
    [[10, 10, 140, 300], [10, 10, 140, 300], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> matrix_setitem(m1, slice(None, 2), [[8, 10, 40, 30], [9.1, 10.5, 3.33, 1.9]])
    >>> m1
    [[8, 10, 40, 30], [9.1, 10.5, 3.33, 1.9], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (2, 1), 100)
    >>> m2
    [[1, 2, 3], [4, 5, 6], [7, 100, 9]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (2, slice(None, 2)), 100)
    >>> m2
    [[1, 2, 3], [4, 5, 6], [100, 100, 9]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (2, slice(None, 2)), [-1, 9.4])
    >>> m2
    [[1, 2, 3], [4, 5, 6], [-1, 9.4, 9]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (slice(None, 2), 1), -0.5)
    >>> m2
    [[1, -0.5, 3], [4, -0.5, 6], [7, 8, 9]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (slice(None, 2), 1), [90, -90])
    >>> m2
    [[1, 90, 3], [4, -90, 6], [7, 8, 9]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (slice(None, 2), 1), [[0.33], [0]])
    >>> m2
    [[1, 0.33, 3], [4, 0, 6], [7, 8, 9]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (slice(None, 2), slice(None, 3)), -1)
    >>> m2
    [[-1, -1, -1], [-1, -1, -1], [7, 8, 9]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (slice(None, 2), slice(None, 3)), [-1, -2, -3])
    >>> m2
    [[-1, -2, -3], [-1, -2, -3], [7, 8, 9]]
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> matrix_setitem(m2, (slice(None, 2), slice(None, 3)), [[100, 9.3, 53], [8, -6, -1.1]])
    >>> m2
    [[100, 9.3, 53], [8, -6, -1.1], [7, 8, 9]]
    """
    num_column = len(any_matrix[0])
    if isinstance(index, tuple):
        index1, index2 = check_is_tuple_index(index)
        if isinstance(index1, slice):
            range_row_selected = range(len(any_matrix))[index1]
            if isinstance(index2, slice):
                range_column_selected = range(num_column)[index2]
                if isinstance(new_value, Numbers_Tuple):
                    for r in range_row_selected:
                        for c in range_column_selected:
                            any_matrix[r][c] = new_value
                    return None
                elif is_vector(new_value):
                    check_is_length_obj(len(range_column_selected), new_value)
                    for r in range_row_selected:
                        for i, c in enumerate(range_column_selected):
                            any_matrix[r][c] = new_value[i]
                    return None
                elif is_matrix(new_value):
                    check_is_size_matrix((len(range_row_selected),
                                          len(range_column_selected)),
                                         new_value)
                    for i, r in enumerate(range_row_selected):
                        for j, c in enumerate(range_column_selected):
                            any_matrix[r][c] = new_value[i][j]
                    return None
                raise TypeError(
                    "Unsupported type %s while index `%s`" % (
                        type(new_value), index))
            # index2 is integer
            if isinstance(new_value, Numbers_Tuple):
                for r in range_row_selected:
                    any_matrix[r][index2] = new_value
                return None
            elif is_vector(new_value):
                check_is_length_obj(len(range_row_selected), new_value)
                for i, r in enumerate(range_row_selected):
                    any_matrix[r][index2] = new_value[i]
                return None
            elif is_matrix(new_value):
                check_is_size_matrix((len(range_row_selected), 1),
                                     new_value)
                for i, r in enumerate(range_row_selected):
                    any_matrix[r][index2] = new_value[i][0]
                return None
            raise TypeError("Unsupported type %s while index `%s`" % (
                type(new_value), index))
        # index1 is integer
        if isinstance(index2, slice):
            range_column_selected = range(num_column)[index2]
            if isinstance(new_value, Numbers_Tuple):
                for c in range_column_selected:
                    any_matrix[index1][c] = new_value
                return None
            elif is_vector(new_value):
                check_is_length_obj(len(range_column_selected), new_value)
                for i, c in enumerate(range_column_selected):
                    any_matrix[index1][c] = new_value[i]
                return None
            elif is_matrix(new_value):
                check_is_size_matrix((1, len(range_column_selected)),
                                     new_value)
                for i, c in enumerate(range_column_selected):
                    any_matrix[index1][c] = new_value[0][i]
                return None
            raise TypeError("Unsupported type %s while index `%s`" % (
                type(new_value), index))
        # index1 and index2 are integers
        if isinstance(new_value, Numbers_Tuple):
            any_matrix[index1][index2] = new_value
            return None
        elif is_vector(new_value):
            check_is_length_obj(1, new_value)
            any_matrix[index1][index2] = new_value[0]
            return None
        elif is_matrix(new_value):
            check_is_size_matrix((1, 1), new_value)
            any_matrix[index1][index2] = new_value[0][0]
            return None
        raise TypeError("Unsupported type %s while index `%s`" % (
            type(new_value), index))
    #---------------------- single index
    elif isinstance(index, slice):
        range_selected = range(len(any_matrix))[index]
        if isinstance(new_value, Numbers_Tuple):
            for r in range_selected:
                for c in range(num_column):
                    any_matrix[r][c] = new_value
            return None
        elif is_vector(new_value):
            for r in range_selected:
                for i in range(check_is_length_obj(num_column, new_value)):
                    any_matrix[r][i] = new_value[i]
            return None
        elif is_matrix(new_value):
            check_is_size_matrix((len(range_selected), num_column), new_value)
            for i, r in enumerate(range_selected):
                for j in range(num_column):  # both starts
                    any_matrix[r][j] = new_value[i][j]
            return None
        raise TypeError("Unsupported type %s while index `%s`" % (
            type(new_value), index))
    # index is integer
    if isinstance(new_value, Numbers_Tuple):
        for c in range(num_column):
            any_matrix[index][c] = new_value
        return None
    elif is_vector(new_value):
        for i in range(check_is_length_obj(num_column, new_value)):
            any_matrix[index][i] = new_value[i]
        return None
    elif is_matrix(new_value):
        if len(new_value) == 1:
            for i in range(check_is_length_obj(num_column, new_value[0])):
                any_matrix[index][i] = new_value[0][i]
            return None
        for i in range(check_is_length_obj(num_column, new_value)):
            any_matrix[index][i] = new_value[i][0]
        return None
    raise TypeError("Unsupported type %s while index `%s`" % (
        type(new_value), index))


def string_matrix(str_matrix):
    """Return string of Any Matrix with Slite changes. :]

    Examples:

    >>> matrix1 = [[1, 2, 3], [4, 5, 6]]
    >>> print(string_matrix(str(matrix1)))
    [[1, 2, 3],
     [4, 5, 6]]
    >>> matrix2 = [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    >>> print(string_matrix(str(matrix2)))
    [[1, 0, 0, 0],
     [0, 1, 0, 0],
     [0, 0, 1, 0],
     [0, 0, 0, 1]]
    """
    return str_matrix.replace("],", "],\n")


def string_format_matrix(any_matrix, format_spec):
    """Return Formated string of Any Matrix.

    Examples:

    >>> matrix1 = [[1, 2, 3], [4, 5, 6]]
    >>> print(string_format_matrix(matrix1, ".2f"))
    [[1.00, 2.00, 3.00],
     [4.00, 5.00, 6.00]]
    >>> print(string_format_matrix(matrix1, "3d"))
    [[  1,   2,   3],
     [  4,   5,   6]]
    """
    func_format_vec = lambda vector: "[%s]" % ", ".join(format(x, format_spec)
                                                    for x in vector)
    return "[%s]" % ",\n ".join(func_format_vec(row) for row in any_matrix)


def size_matrix(any_matrix):
    """Return size of any Matrix as Tuple (Rows, Columns).

    Warning: if Matrix is not valid. it will raise ValueError.
    """
    num_column = len(any_matrix[0])
    if any(num_column != len(v) for v in any_matrix):
        raise ValueError("Not Valid Matrix.")
    return len(any_matrix), num_column


#-------------- Matrix Simple Operations
def matrix_add_matrices(*any_matrices):
    """Addition between Matrices (all must have same sizes).

    Warning: if all Matrices Don't have same size. it will raise IndexError.

    Info: https://www.mathsisfun.com/algebra/matrix-introduction.html

    Examples:

    >>> m1 = [[3, 8], [4, 6]]
    >>> m2 = [[4, 0], [1, -9]]
    >>> print(list(matrix_add_matrices(m1, m2)))
    [[7, 8], [5, -3]]
    >>> m3 = [[2, -1, 4], [0, 13, -1]]
    >>> m4 = [[4, 0, 10], [12, -19, 3]]
    >>> print(list(matrix_add_matrices(m3, m4)))
    [[6, -1, 14], [12, -6, 2]]
    >>> m5 = [[1, 2], [3, 4]]
    >>> print(list(matrix_add_matrices(m1, m2, m5)))
    [[8, 10], [8, 1]]
    """
    num_rows, num_columns = len(any_matrices[0]), len(any_matrices[0][0])
    return iter([sum(matrix[r][c] for matrix in any_matrices)
                 for c in range(num_columns)]
                for r in range(num_rows))


def matrix_sub_matrices(*any_matrices):
    """Subtraction between Matrices. (all must have same sizes).

    Warning: if all Matrices Don't have same size. it will raise IndexError.

    Info: https://www.mathsisfun.com/algebra/matrix-introduction.html

    Examples:

    >>> m1 = [[3, 8], [4, 6]]
    >>> m2 = [[4, 0], [1, -9]]
    >>> print(list(matrix_sub_matrices(m1, m2)))
    [[-1, 8], [3, 15]]
    >>> m3 = [[2, -1, 4], [0, 13, -1]]
    >>> m4 = [[4, 0, 10], [12, -19, 3]]
    >>> print(list(matrix_sub_matrices(m3, m4)))
    [[-2, -1, -6], [-12, 32, -4]]
    >>> m5 = [[1, 2], [3, 4]]
    >>> print(list(matrix_sub_matrices(m1, m2, m5)))
    [[-2, 6], [0, 11]]
    """
    num_rows, num_columns = len(any_matrices[0]), len(any_matrices[0][0])
    return iter([any_matrices[0][r][c] - sum(mat[r][c] for mat in any_matrices[1:])
                 for c in range(num_columns)]
                for r in range(num_rows))


def matrix_mul_matrix(matrix1, matrix2):
    """Multiplication between 2 Matrices.

    Warning: if all Matrices Don't have same size. it will raise IndexError.

    Info: https://www.mathsisfun.com/algebra/matrix-multiplying.html

    Examples:

    >>> m1 = [[1, 2, 3], [4, 5, 6]]
    >>> m2 = [[7, 8], [9, 10], [11, 12]]
    >>> print(list(matrix_mul_matrix(m1, m2)))
    [[58, 64], [139, 154]]
    >>> print(list(matrix_mul_matrix(m2, m1)))
    [[39, 54, 69], [49, 68, 87], [59, 82, 105]]
    >>> m3 = [[4], [5], [6]]
    >>> m4 = [[1, 2, 3]]
    >>> print(list(matrix_mul_matrix(m3, m4)))
    [[4, 8, 12], [5, 10, 15], [6, 12, 18]]
    """
    range_max_len = range(max(len(matrix1), len(matrix2[0])))
    func_dot_product = lambda v1, v2: sum(map(lambda x1, x2: (x1 * x2), v1, v2))
    return iter([func_dot_product(matrix1[r], [row[c] for row in matrix2])
                 for c in range_max_len]
                for r in range_max_len)


def matrix_mul_vector(any_vector, any_matrix):
    """Multiplication between Vector and Matrix.

    Warning: if number rows of Matrix not Equal To length of vector.
    it will raise IndexError.

    Info: https://www.mathsisfun.com/algebra/matrix-multiplying.html

    Examples:

    >>> v1 = [1, 2, 3]
    >>> m1 = [[4], [5], [6]]
    >>> print(list(matrix_mul_vector(v1, m1)))
    [32]
    """
    num_columns = len(any_matrix[0])
    func_dot_product = lambda v1, v2: sum(map(lambda x1, x2: (x1 * x2), v1, v2))
    return iter(func_dot_product(any_vector, [row[c] for row in any_matrix])
                for c in range(num_columns))


def matrix_mul_value(value, any_matrix):
    """Multiplication between a Number (float or integer) and Matrix.

    Info: https://www.mathsisfun.com/algebra/matrix-multiplying.html

    Examples:

    >>> n1 = 10
    >>> m1 = [[1, 2, 3], [4, 5, 6]]
    >>> print(list(matrix_mul_value(n1, m1)))
    [[10, 20, 30], [40, 50, 60]]
    """
    return iter([column * value for column in row] for row in any_matrix)


def matrix_truediv_matrix(any_matrix1, any_matrix2):
    """True Division between 2 Matrices.

    Warning: if matrices Don't have same size. it will raise IndexError.

    Warning: ``any_matrix2`` Must NOT be singular (don't have inverse)
    that is in case its determinant Equal To 0. it will raise ValueError.

    Info: https://www.mathsisfun.com/algebra/matrix-introduction.html

    Examples:

    >>> m1 = [[7, 8], [9, 10]]
    >>> m2 = [[1, 2], [3, 4]]
    >>> result1 = matrix_truediv_matrix(m1, m2)
    >>> print(list(result1))
    [[-2.0, 3.0], [-3.0, 4.0]]
    >>> m3 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> m4 = [[-2, 2, 0], [1, 1, 0], [4, 5, -1]]
    >>> result2 = matrix_truediv_matrix(m3, m4)
    >>> print(list(result2))
    [[1.0, 15.0, -3.0], [1.75, 31.5, -6.0], [2.5, 48.0, -9.0]]
    >>> result3 = matrix_truediv_matrix(m4, m4)
    >>> print(list(result3))
    [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]
    """
    return matrix_mul_matrix(any_matrix1, list(matrix_inv(any_matrix2)))


#----------------------- Math Operations
def trace_matrix(any_matrix):
    """Return trace of any Matrix.
    The Trace in linear algebra is sum of the values diagonally on Matrix.

    Info: https://en.wikipedia.org/wiki/Trace_(linear_algebra)

    Examples:

    >>> m1 = [[1, 2, 3], [4, 5, 6]]
    >>> print(trace_matrix(m1))
    6
    >>> m2 = [[-1, 0], [0.5, 1.5]]
    >>> print(trace_matrix(m2))
    0.5
    """
    return sum(c for i, row in enumerate(any_matrix) for j, c in enumerate(row)
               if i==j)


def determinant_matrix(any_matrix):
    """Return determinant of any square Matrix NxN (Rows x Columns).

    Warning: if Matrix is NOT a Square Matrix NxN. it will raise IndexError.

    Info: Using Cofactor expansion formula (recursive).

    Info: https://en.wikipedia.org/wiki/Determinant

    Examples:

    >>> m1 = [[1, 2], [3, 4]]
    >>> print(determinant_matrix(m1))
    -2
    >>> m2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> print(determinant_matrix(m2))
    0
    >>> m3 = [[6, 1, 1], [4, -2, 5], [2, 8, 7]]
    >>> print(determinant_matrix(m3))
    -306
    >>> m4 = [[6, 1, 1, -1], [4, -2, 5, 0], [2, 8, 7, 10], [-18, 2, -9, 1]]
    >>> print(determinant_matrix(m4))
    646
    """
    # Info: https://rosettacode.org/wiki/Determinant_and_permanent#Python
    range_length = range(check_is_square_matrix(any_matrix))
    determinant = 0
    for i, sigma in enumerate(permutations(range_length)):
        s = 1
        for j in range_length:
            s *= any_matrix[j][sigma[j]]
        determinant += pow(-1, i) * s
    return determinant


def minor_matrix(any_matrix, rows=None, columns=None):
    """Return Minor of any Matrix.
    a Minor of Matrix is the determinant of smaller `Square Matrix` generated by
    removing one or more of its rows and columns (a.k.a. SubMatrix).

    Warning: if result of SubMatrix NOT Square Matrix. it will raise IndexError.

    Info: https://en.wikipedia.org/wiki/Minor_(linear_algebra)

    Examples:

    >>> mat1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> print(minor_matrix(mat1, 0, 1))
    -6
    >>> mat2 = [[1, -2, 2], [3, 7, 4]]
    >>> print(minor_matrix(mat2, columns=1))
    -2
    >>> mat3 = [[10, -2], [0.3, 0], [7, 8]]
    >>> print(minor_matrix(mat3, 2))
    0.6
    >>> mat4 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> print(minor_matrix(mat1, slice(None, 2), slice(None, 2)))  # slices too.
    9
    """
    if rows is None:
        lst_rows = any_matrix[:]
    elif isinstance(rows, slice):
        lst_rows = [r for r in any_matrix if r not in any_matrix[rows]]
    else:
        lst_rows = [r for i, r in enumerate(any_matrix) if i != rows]
    if columns is None:
        sub_matrix = [[c for c in row] for row in lst_rows]
    elif isinstance(columns, slice):
        sub_matrix = [[c for c in row if c not in row[columns]]
                      for row in lst_rows]
    else:
        sub_matrix = [[c for i, c in enumerate(row) if i != columns]
                      for row in lst_rows]
    range_length = range(check_is_square_matrix(sub_matrix))
    determinant = 0
    for i, sigma in enumerate(permutations(range_length)):
        s = 1
        for j in range_length:
            s *= sub_matrix[j][sigma[j]]
        determinant += pow(-1, i) * s
    return determinant


def cofactor_matrix(any_matrix, row, column):
    """Return Cofactor of any Matrix.
    Cofactor of any Matrix is Determinant of smaller `Square Matrix` by remove
    specified row and column (a.k.a. SubMatrix).
    then multiplied it with -1**(row+column).

    Warning: raise TypeError. if any of ``row`` or ``column`` are NOT integers.

    Warning: if result of SubMatrix NOT Square Matrix. it will raise IndexError.

    Info: https://en.wikipedia.org/wiki/Minor_(linear_algebra)

    Examples:

    >>> mat1 = [[1, 4, 6], [4, -3, 5], [-1, 9, 5]]
    >>> print(cofactor_matrix(mat1, 0, 0))  # index start with 0 as you know :>
    -60
    >>> print(cofactor_matrix(mat1, 0, 1))
    -25
    >>> print(cofactor_matrix(mat1, 0, 2))
    33
    >>> print(cofactor_matrix(mat1, 1, 0))
    34
    >>> print(cofactor_matrix(mat1, 1, 1))
    11
    >>> print(cofactor_matrix(mat1, 1, 2))
    -13
    >>> print(cofactor_matrix(mat1, 2, 0))
    38
    >>> print(cofactor_matrix(mat1, 2, 1))
    19
    >>> print(cofactor_matrix(mat1, 2, 2))
    -19
    """
    #---- check
    if any((not isinstance(x, int)) or x < 0 for x in (row, column)):
        raise ValueError("Expect Only Positive integers (>=0).")
    #---- end check
    sub_matrix = [[c for j, c in enumerate(r) if j != column]
                  for i, r in enumerate(any_matrix) if i != row]
    range_length = range(check_is_square_matrix(sub_matrix))
    determinant = 0
    for i, sigma, in enumerate(permutations(range_length)):
        s = 1
        for j in range_length:
            s *= sub_matrix[j][sigma[j]]
        determinant += pow(-1, i) * s
    return pow(-1, row + column) * determinant


def matrix_cofactor(any_matrix):
    """Return Cofactor Matrix from any Square Matrix.
    (a.k.a. Matrix of cofactors)

    Warning: if Matrix is NOT Square Matrix. it will raise IndexError.

    Info: https://en.wikipedia.org/wiki/Minor_(linear_algebra)#Inverse_of_a_matrix

    Examples:

    >>> mat1 = [[1, 4, 6], [4, -3, 5], [-1, 9, 5]]
    >>> print(list(matrix_cofactor(mat1)))
    [[-60, -25, 33], [34, 11, -13], [38, 19, -19]]
    >>> mat2 = [[1, 2], [-9, 1.9]]
    >>> print(list(matrix_cofactor(mat2)))
    [[1.9, 9], [-2, 1]]
    """
    range_len = range(check_is_square_matrix(any_matrix))
    def func_cofactor(row, column):
        sub_matrix = [[c for j, c in enumerate(r) if j != column] for i, r in
                      enumerate(any_matrix) if i != row]
        range_sub = range(len(sub_matrix))
        determinant = 0
        for i, sigma, in enumerate(permutations(range_sub)):
            s = 1
            for j in range_sub:
                s *= sub_matrix[j][sigma[j]]
            determinant += pow(-1, i) * s
        return pow(-1, row + column) * determinant
    return iter([func_cofactor(r, c) for c in range_len] for r in range_len)


def matrix_from_vector(vector, size):
    """Return Matrix from Vector with specified size.

    Warning: ``vector`` Must have same length of number of `rows * columns`.
    Or it will raise IndexError.

    Examples:

    >>> vector1 = [0, 1, 0, 0, 1, 2]
    >>> result1 = matrix_from_vector(vector1, (2, 3))
    >>> print(list(result1))
    [[0, 1, 0], [0, 1, 2]]
    >>> result2 = matrix_from_vector(vector1, (3, 2))
    >>> print(list(result2))
    [[0, 1], [0, 0], [1, 2]]
    >>> vector2 = [0, 1, 0, -4, 0, 1, 2, 3, 1, 2, 7, 10, 9, 7, -1, 0]
    >>> result3 = matrix_from_vector(vector2, (4, 4))
    >>> print(list(result3))
    [[0, 1, 0, -4], [0, 1, 2, 3], [1, 2, 7, 10], [9, 7, -1, 0]]
    >>> result4 = matrix_from_vector(vector2, (2, 8))
    >>> print(list(result4))
    [[0, 1, 0, -4, 0, 1, 2, 3], [1, 2, 7, 10, 9, 7, -1, 0]]
    """
    num_rows, num_columns = size
    check_is_length_obj(num_rows * num_columns, vector)
    return iter(vector[i:i + num_columns]
                for i in range(0, num_rows * num_columns, num_columns))


def matrix_identity(n):
    """Return identity of Matrix NxN (square of ``n``).

    Warning: ``n`` Must be an integer (>0), or it will raise ValueError.

    Examples:

    >>> martix1 = matrix_identity(1)
    >>> print(list(martix1))
    [[1]]
    >>> matrix2 = matrix_identity(2)
    >>> print(list(matrix2))
    [[1, 0], [0, 1]]
    >>> matrix3 = matrix_identity(3)
    >>> print(list(matrix3))
    [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    >>> matrix4 = matrix_identity(4)
    >>> print(list(matrix4))
    [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    """
    #---- check
    if (not isinstance(n, int)) or n <= 0:
        raise ValueError("Expect a Positive integer (>0), got: %s" % n)
    #---- end check
    range_n = range(n)
    return iter([int(i == j) for j in range_n] for i in range_n)


def matrix_adjugate(any_matrix):
    """Return adjugate of any square Matrix NxN (Rows x Columns).

    Warning: if Matrix is NOT a Square Matrix NxN. it will raise IndexError.

    Info: https://en.wikipedia.org/wiki/Adjugate_matrix

    Examples:

    >>> mat1 = [[1, 2], [3, 4]]
    >>> print(list(matrix_adjugate(mat1)))
    [[4, -2], [-3, 1]]
    >>> mat2 = [[-3, 2, -5], [-1, 0, -2], [3, -4, 1]]
    >>> print(list(matrix_adjugate(mat2)))
    [[-8, 18, -4], [-5, 12, -1], [4, -6, 2]]
    """
    range_len = range(check_is_square_matrix(any_matrix))
    def func_cofactor(row, column):
        sub_matrix = [[c for j, c in enumerate(r) if j != column] for i, r in
                      enumerate(any_matrix) if i != row]
        range_sub = range(len(sub_matrix))
        determinant = 0
        for i, sigma, in enumerate(permutations(range_sub)):
            s = 1
            for j in range_sub:
                s *= sub_matrix[j][sigma[j]]
            determinant += pow(-1, i) * s
        return pow(-1, row + column) * determinant
    return iter([func_cofactor(c, r) for c in range_len] for r in range_len)


def matrix_transpose(any_matrix):
    """Return transposed Matrix.
    The "transpose" a Matrix is swap the rows with its columns.

    Info: https://www.mathsisfun.com/algebra/matrix-introduction.html

    Examples:

    >>> m1 = [[6, 4, 24], [1, -9, 8]]
    >>> m1_t = list(matrix_transpose(m1))
    >>> print(m1_t)
    [[6, 1], [4, -9], [24, 8]]
    >>> print(list(matrix_transpose(m1_t)))
    [[6, 4, 24], [1, -9, 8]]
    """
    def func_t():
        """Return Generator of transposed Matrix."""
        i = 0
        while True:
            item = [c for r in any_matrix for j, c in enumerate(r) if i == j]
            if not item:
                break
            yield item
            i += 1
    return iter(func_t())


def matrix_inv(any_matrix):
    """Return inverse of any square Matrix NxN (Rows x Columns).

    Warning: if matrix is singular (don't have inverse) that is in case its
    determinant Equal To 0. it will raise ValueError.
    raise IndexError in case Matrix is NOT a Square Matrix NxN.
    """
    range_length = range(check_is_square_matrix(any_matrix))
    determinant = 0
    for i, sigma in enumerate(permutations(range_length)):
        s = 1
        for j in range_length:
            s *= any_matrix[j][sigma[j]]
        determinant += pow(-1, i) * s
    #---- check
    if not determinant:
        raise ValueError("Matrix is singular (determinant=0) no inverse exist.")
    #---- end check
    return iter([(column / determinant) for column in row]
                for row in matrix_adjugate(any_matrix))


def matrix_clamp_values(any_matrix, min_value, max_value):
    """Return Clamp of Matrix."""
    return iter([max(min_value, min(c, max_value)) for c in r]
                for r in any_matrix)


def matrix_clamp_vectors(any_matrix, min_vector, max_vector):
    """Return Clamp of Matrix using Vectors.

    Warning: in case length vectors is Not Equal To number column of Matrix.
    it will raise IndexError.
    """
    length = len(any_matrix[0])
    check_is_length_obj(length, min_vector, max_vector)
    func_clamp = lambda c, min_c, max_c: max(min_c, min(c, max_c))
    return iter(list(map(func_clamp, row, min_vector, max_vector))
               for row in any_matrix)


def matrix_clamp_matrices(any_matrix, min_matrix, max_matrix):
    """Return Clamp of Matrix using Matrices.

    Warning: in case Matrices don't have same size. it will raise IndexError.
    """
    size_mat = (len(any_matrix), len(any_matrix[0]))
    check_is_size_matrix(size_mat, min_matrix)
    check_is_size_matrix(size_mat, max_matrix)
    func_clamp = lambda r, min_r, max_r: list(
        map(lambda c, min_c, max_c: max(min_c, min(c, max_c)), r, min_r, max_r))
    return map(func_clamp, any_matrix, min_matrix, max_matrix)


def submatrix(any_matrix, rows=None, columns=None):
    """Return SubMatrix of any Matrix.
    A Submatrix is a matrix obtained by deleting any of rows or columns or both.

    Info: https://en.wikipedia.org/wiki/Matrix_(mathematics)#Submatrix

    Examples:

    >>> mat1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> print(list(submatrix(mat1, 1, 2)))
    [[1, 2, 4], [9, 10, 12], [13, 14, 16]]
    >>> print(list(submatrix(mat1, slice(None, 2), 0)))  # can use slices
    [[10, 11, 12], [14, 15, 16]]
    >>> print(list(submatrix(mat1, slice(None, 2))))
    [[9, 10, 11, 12], [13, 14, 15, 16]]
    >>> print(list(submatrix(mat1, columns=slice(None, 2))))
    [[3, 4], [7, 8], [11, 12], [15, 16]]
    >>> print(list(submatrix(mat1)))  # what are you doing?? it's just coping
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    """
    if rows is None:
        lst_rows = [r for r in any_matrix]
    elif isinstance(rows, slice):
        lst_rows = [r for r in any_matrix if r not in any_matrix[rows]]
    else:
        lst_rows = [r for i, r in enumerate(any_matrix) if i != rows]
    if columns is None:
        return iter([c for c in row] for row in lst_rows)
    elif isinstance(columns, slice):
        return iter([c for c in row if c not in row[columns]] for row in lst_rows)
    return iter([c for i, c in enumerate(row) if i != columns] for row in lst_rows)


def matrix_round(any_matrix, ndigits=None):
    """Return Round Matrix."""
    return iter([round(c, ndigits=ndigits) for c in row] for row in any_matrix)


def matrix_ceil(any_matrix):
    """Return Ceil of Matrix."""
    return iter([math.ceil(c) for c in row] for row in any_matrix)


def matrix_floor(any_matrix):
    """Return Floor of Matrix."""
    return iter([math.floor(c) for c in row] for row in any_matrix)


def matrix_trunc(any_matrix):
    """Return Truncates Matrix."""
    return iter([math.trunc(c) for c in row] for row in any_matrix)


def matrix_negative(any_matrix):
    """Return Negative (change sign) Matrix.

    Info: https://www.mathsisfun.com/algebra/matrix-introduction.html

    Examples:

    >>> m1 = [[3, 8], [4, 6]]
    >>> print(list(matrix_negative(m1)))
    [[-3, -8], [-4, -6]]
    >>> m2 = [[2, -1, 4], [0, 13, -1]]
    >>> print(list(matrix_negative(m2)))
    [[-2, 1, -4], [0, -13, 1]]
    """
    return iter([-column for column in row] for row in any_matrix)


def matrix_abs(any_matrix):
    """Return absolute Matrix.

    Examples:

    >>> m1 = [[3, -8.1], [4, -6]]
    >>> print(list(matrix_abs(m1)))
    [[3, 8.1], [4, 6]]
    >>> m2 = [[2, -1, 4], [0, 13, -1]]
    >>> print(list(matrix_abs(m2)))
    [[2, 1, 4], [0, 13, 1]]
    """
    return iter([abs(column) for column in row] for row in any_matrix)


def matrix_zero(size):
    """Return Matrix full of 0 of giving size (Row x Columns)."""
    def func_zero(num_times):
        while num_times <= 0:
            yield [0] * size[1]  # number column
            num_times -= 1
    return iter(func_zero(size[0]))  # number row


#--------------------------- Matrix (2x2) Functions ----------------------------
def matrix_2x2_from_scale(scale_v2):
    """Return identity Matrix (2x2) as List with scale."""
    return [[scale_v2[0], 0], [0, scale_v2[1]]]


def matrix_2x2_from_direction_scale(direction_v2, scale):
    """Return scaling Matrix (2x2) as List from direction and scale."""
    x, y = direction_v2
    scale -= 1
    scale_x_y = scale * x * y
    return [[1 + (scale * x * x), scale_x_y], [scale_x_y, 1 + (scale * y * y)]]


#--------------------------- Matrix (3x3) Functions ----------------------------
def matrix_3x3_from_x_rotation(angle, transpose=False):
    """Return Matrix (3x3) as List from Angle (in radians) rotation in X-axis.

    Note: if ``transpose`` is False (default), result will be:
     [[1,         0,          0],
      [0, cos(angle), -sin(angle)],
      [0, sin(angle),  cos(angle)]]
    if ``transpose`` is True, Return transpose of it.
    """
    c_angle, s_angle = math.cos(angle), math.sin(angle)
    if transpose:
        return [[1, 0, 0], [0, c_angle, s_angle], [0, -s_angle, c_angle]]
    return [[1, 0, 0], [0, c_angle, -s_angle], [0, s_angle, c_angle]]


def matrix_3x3_from_y_rotation(angle, transpose=False):
    """Return Matrix (3x3) as List from Angle (in radians) rotation in Y-axis.

    Note: if ``transpose`` is False (default), result will be:
     [[ cos(angle),  0,  sin(angle)],
      [         0,  1,          0],
      [-sin(angle),  0,  cos(angle)]]
    if ``transpose`` is True, Return transpose of it.
    """
    c_angle, s_angle = math.cos(angle), math.sin(angle)
    if transpose:
        return [[c_angle, 0, -s_angle], [0, 1, 0], [s_angle, 0, c_angle]]
    return [[c_angle, 0, s_angle], [0, 1, 0], [-s_angle, 0, c_angle]]


def matrix_3x3_from_z_rotation(angle, transpose=False):
    """Return Matrix (3x3) as List from Angle (in radians) rotation in Z-axis.

    Note: if ``transpose`` is False (default), result will be:
     [[cos(angle), -sin(angle),  0],
     [sin(angle),  cos(angle),  0],
     [        0,          0,  1]]
    if ``transpose`` is True, Return transpose of it.
    """
    c_angle, s_angle = math.cos(angle), math.sin(angle)
    if transpose:
        return [[c_angle, s_angle, 0], [-s_angle, c_angle, 0], [0, 0, 1]]
    return [[c_angle, -s_angle, 0], [s_angle, c_angle, 0], [0, 0, 1]]


def matrix_3x3_from_euler(yaw, pitch, roll, order):
    """Return Matrix (3x3) as List from Euler Angles (yaw, pitch, roll)
    in radians.

    Warning: Be Careful about Gimbal Lock.

    Warning: ``order`` must be string for order axis rotation for Euler angles
    (a.k.a. Tait–Bryan angles) either uppercase or lowercase or mixed
    (e.g. 'xyz', 'XYZ', 'XyZ', 'ZYX', 'zyx', 'Zyx', etc...).
    or it will raise ValueError.
    """
    # Info: https://en.wikipedia.org/wiki/Euler_angles#Rotation_matrix
    order = check_is_order_euler_supported(order.upper())
    if isclose(pitch % (pi / 2), 0, abs_tol=epsilon):  # Gimbal Lock
        pitch = math.copysign(pi / 2, pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    cp, sp = math.cos(pitch), math.sin(pitch)
    cr, sr = math.cos(roll), math.sin(roll)
    cp_cr, cp_sr = (cp * cr), (cp * sr)
    cy_sr, cy_cr, cy_cp = (cy * sr), (cy * cr), (cy * cp)
    sy_sp_cr, sy_sp_sr = (sy * sp * cr), (sy * sp * sr)
    sy_sr, sy_cp, sy_cr = (sy * sr), (sy * cp), (sy * cr)
    cy_sp_cr, cy_sp_sr = (cy * sp * cr), (cy * sp * sr)
    if order == "XYZ":
        return [[cp_cr, -cp_sr, sp],
                [cy_sr + sy_sp_cr, cy_cr - sy_sp_sr, -sy_cp],
                [sy_sr - cy_sp_cr, sy_cr + cy_sp_sr, cy_cp]]
    elif order == "XZY":
        return [[cp_cr, -sp, cp_sr],
                [cy_sp_cr + sy_sr, cy_cp, cy_sp_sr - sy_cr],
                [sy_sp_cr - cy_sr, sy_cp, sy_sp_sr + cy_cr]]
    elif order == "YXZ":
        return [[sy_sp_sr + cy_cr, sy_sp_cr - cy_sr, sy_cp],
                [cp_sr, cp_cr, -sp],
                [cy_sp_sr - sy_cr, cy_sp_cr + sy_sr, cy_cp]]
    elif order == "YZX":
        return [[cy_cp, sy_sr - cy_sp_cr, sy_cr + cy_sp_sr],
                [sp, cp_cr, -cp_sr],
                [-sy_cp, cy_sr + sy_sp_cr, cy_cr - sy_sp_sr]]
    elif order == "ZYX":
        return [[cy_cp, cy_sp_sr - sy_cr, cy_sp_cr + sy_sr],
                [cy_cp, sy_sp_sr + cy_cr, sy_sp_cr - cy_sr],
                [-sp, cp_sr, cp_cr]]
    else:  # ZXY
        return [[cy_cr - sy_sp_sr, -sy_cp, cy_sr + sy_sp_cr],
                [sy_cr + cy_sp_sr, cy_cp, (sy * sp) - cy_sp_cr],
                [-sy_cp, sp, cp_cr]]


def matrix_3x3_from_axis_angle(axis, angle, transpose=False):
    """Return Matrix (3x3) as List from Axis And Angle (in radians).

    Note: if ``transpose`` is False (default), result will be:
    x, y, z = axis; c = cos(angle); s = sin(angle); t = 1 - c
     [[(x * x * t) + c, (y * x * t) + (z * s), (z * x * t) - (y * s)],
     [(x * y * t) - (z * s), (y * y * t) + c, (z * y * t) + (x * s)],
     [(x * z * t) + (y * s), (y * z * t) - (x * s), (z * z * t) + c]]
    if ``transpose`` is True, Return transpose of it.
    """
    # Info: https://en.wikipedia.org/wiki/Rotation_matrix#Axis_and_angle
    x, y, z = axis
    c, s = math.cos(angle), math.sin(angle)
    t = 1 - c
    if transpose:
        return [[(x * x * t) + c, (y * x * t) + (z * s), (z * x * t) - (y * s)],
                [(x * y * t) - (z * s), (y * y * t) + c, (z * y * t) + (x * s)],
                [(x * z * t) + (y * s), (y * z * t) - (x * s), (z * z * t) + c]]
    return [[(x * x * t) + c, (y * x * t) - (z * s), (z * x * t) + (y * s)],
            [(x * y * t) + (z * s), (y * y * t) + c, (z * y * t) - (x * s)],
            [(x * z * t) - (y * s), (y * z * t) + (x * s), (z * z * t) + c]]


def matrix_3x3_from_quaternion(quaternion, transpose=False):
    """Return Matrix (3x3) as List from Quaternion (x, y, z, w).

    Note: if ``transpose`` is False (default), result will be:
    x, y, z, w = quaternion
     [[1 - 2 * (y**2 + z**2), 2 * (x*y - w*z), 2 * (x*z + w*y)],
     [2 * (x*y + w*z), 1 - 2 * (x**2 + z**2), 2 * (y*z - w*x)],
     [2 * (x*z - w*y), 2 * (y*z + w*x), 1 - 2 * (x**2 + y**2)]]
    if ``transpose`` is True, Return transpose of it.
    """
    # Info: https://en.wikipedia.org/wiki/Rotation_matrix#Quaternion
    x, y, z, w = quaternion
    double_xy_add_wz, double_xy_sub_wz = 2 * (x*y + w*z), 2 * (x*y - w*z)
    double_xz_add_wy, double_xz_sub_wy = 2 * (x*z + w*y), 2 * (x*z - w*y)
    double_yz_add_wx, double_yz_sub_wx = 2 * (y*z + w*x), 2 * (y*z - w*x)
    if transpose:
        return [[1 - 2 * (y*y + z*z), double_xy_add_wz, double_xz_sub_wy],
                [double_xy_sub_wz, 1 - 2 * (x*x + z*z), double_yz_add_wx],
                [double_xz_add_wy, double_yz_sub_wx, 1 - 2 * (x*x + y*y)]]
    return [[1 - 2 * (y*y + z*z), double_xy_sub_wz, double_xz_add_wy],
            [double_xy_add_wz, 1 - 2 * (x*x + z*z), double_yz_sub_wx],
            [double_xz_sub_wy, double_yz_add_wx, 1 - 2 * (x*x + y*y)]]


def matrix_3x3_from_scale(scale_v3):
    """Return identity Matrix (3x3) as List with the scale."""
    return [[scale_v3[0], 0, 0], [0, scale_v3[1], 0], [0, 0, scale_v3[2]]]


def matrix_3x3_from_direction_scale(direction_v3, scale):
    """Return scaling Matrix (3x3) as List with direction and scale."""
    x, y, z = direction_v3
    scale -= 1
    scale_x_y, scale_x_z = scale * x * y, scale * x * z
    scale_y_z = scale * y * z
    return [[1 + (scale * x * x), scale_x_y, scale_x_z],
            [scale_x_y, 1 + (scale * y * y), scale_y_z],
            [scale_x_z, scale_y_z, 1 + (scale * z * z)]]


#--------------------------- Matrix (4x4) Functions ----------------------------
def matrix_4x4_look_at(eye, target, up, transpose=False):
    """Return View Matrix (4x4) as List according to OpenGL standards.

    Note: if ``transpose`` is True, Return transpose of OpenGL standards.
    """
    func_cross_product = lambda v1, v2: [(v1[1] * v2[2]) - (v1[2] * v2[1]),
                                    (v1[2] * v2[0]) - (v1[0] * v2[2]),
                                    (v1[0] * v2[1]) - (v1[1] * v2[0])]
    def func_normalize(any_vector):
        if any(any_vector):
            magnitude = sum(x ** 2 for x in any_vector) ** 0.5
            return [x / magnitude for x in any_vector]
        return any_vector

    forward = func_normalize([eye[i] - target[i] for i in range(3)])
    side = func_normalize(func_cross_product(up, forward))
    up = func_normalize(func_cross_product(forward, side))
    # dot product with `eye`
    side_eye = sum(map(lambda x1, x2: -x1 * x2, side, eye))
    up_eye = sum(map(lambda x1, x2: -x1 * x2, up, eye))
    forward_eye = sum(map(lambda x1, x2: -x1 * x2, forward, eye))
    if transpose:
        return [[side[0], side[1], side[2], side_eye],
                [up[0], up[1], up[2], up_eye],
                [forward[0], forward[1], forward[2], forward_eye],
                [0, 0, 0, 1]]
    return [[side[0], up[0], forward[0], 0],
            [side[1], up[1], forward[1], 0],
            [side[2], up[2], forward[2], 0],
            [side_eye, up_eye, forward_eye, 1]]


def matrix_4x4_orthogonal_projection_bounds(left, right, bottom, top, near,
                                             far, transpose=False):
    """Return Orthogonal Projection Matrix (4x4) as List with specified bounds.

    Warning: ``left`` Must be Less Than ``right``,
    ``bottom`` Must be Less Than ``top``, ``near`` Must be Less Than ``far``,
    Or it will raise ValueError.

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
    #---- check
    if left >= right:
        got = "left=%s, right=%s" % (left, right)
        raise ValueError("Expect `left` be Less Than `right`, got: `%s`" % got)
    if bottom >= top:
        got = "bottom=%s, top=%s" % (bottom, top)
        raise ValueError("Expect `bottom` be Less Than `top`, got: `%s`" % got)
    if near >= far:
        got = "near=%s, far=%s" % (near, far)
        raise ValueError("Expect `near` be Less Than `far`, got: `%s`" % got)
    #---- end check
    a = 2 / (right - left)
    b = 2 / (top - bottom)
    c = -2 / (far - near)
    d = (right + left) / (right - left)
    e_ = (top + bottom) / (top - bottom)
    f = (far + near) / (far - near)
    if transpose:
        return [[a, 0, 0, d], [0, b, 0, e_], [0, 0, c, f], [0, 0, 0, 1]]
    return [[a, 0, 0, 0], [0, b, 0, 0], [0, 0, c, 0], [d, e_, f, 1]]


def matrix_4x4_perspective_projection_bounds(left, right, bottom, top, near,
                                             far, transpose=False):
    """Return Perspective Projection Matrix (4x4) as List with specified bounds.

    Warning: ``left`` Must be Less Than ``right``,
    ``bottom`` Must be Less Than ``top``,
    ``near`` Must be Less Than ``far``, Or it will raise ValueError.

    Note: if ``transpose`` is False (default), result will be:
    A = 2 * near / (right - left); B = 2 * near / (top - bottom);
    C = (right + left) / (right - left); D = (top + bottom) / (top - bottom);
    E = -(far + near) / (far - near); F = -(2 * far * near) / (far - near);
     [[A, 0, 0, 0],
     [0, B, 0, 0],
     [C, D, E, -1],
     [0, 0, F, 0]]
    if ``transpose`` is True, transpose of it.
    """
    #---- check
    if left >= right:
        got = "left=%s, right=%s" % (left, right)
        raise ValueError("Expect `left` be Less Than `right`, got: `%s`" % got)
    if bottom >= top:
        got = "bottom=%s, top=%s" % (bottom, top)
        raise ValueError("Expect `bottom` be Less Than `top`, got: `%s`" % got)
    if near >= far:
        got = "near=%s, far=%s" % (near, far)
        raise ValueError("Expect `near` be Less Than `far`, got: `%s`" % got)
    #---- end check
    a = (2 * near) / (right - left)
    b = (2 * near) / (top - bottom)
    c = (right + left) / (right - left)
    d = (top + bottom) / (top - bottom)
    e_ = -(far + near) / (far - near)
    f = -(2 * far * near) / (far - near)
    if transpose:
        return [[a, 0, c, 0], [0, b, d, 0], [0, 0, e_, f], [0, 0, -1, 0]]
    return [[a, 0, 0, 0], [0, b, 0, 0], [c, d, e_, -1], [0, 0, f, 0]]


def matrix_4x4_perspective_projection(angle, aspect, near, far,
                                      transpose=False):
    """Return Perspective Projection Matrix (4x4) as List.

    Warning: ``near`` Must be Less Than ``far``. Or it will raise ValueError.

    Note: ``angle`` in radians.

    Note: if ``transpose`` is False (default), result will be:
    A = 1 / (tan(angle/2) * aspect); B = 1 / tan(angle/2);
    C = 1/(2*near * tan(angle/2) * aspect); D = 1 / (2 * near * tan(angle / 2));
    E = -(far + near) / (far - near); F = -(2 * far * near) / (far - near);
     [[A, 0, 0, 0],
     [0, B, 0, 0],
     [C, D, E, -1],
     [0, 0, F, 0]]
    if ``transpose`` is True, transpose of it.
    """
    #---- check
    if near >= far:
        got = "near=%s, far=%s" % (near, far)
        raise ValueError("Expect `near` be Less Than `far`, got: `%s`" % got)
    #---- end check
    tan_angle = math.tan((angle % tau) / 2)
    a = 1 / (tan_angle * aspect)
    b = 1 / tan_angle
    c = 1 / (2 * near * tan_angle * aspect)
    d = 1 / (2 * near * tan_angle)
    e_ = -(far + near) / (far - near)
    f = -(2 * far * near) / (far - near)
    if transpose:
        return [[a, 0, c, 0], [0, b, d, 0], [0, 0, e_, f], [0, 0, -1, 0]]
    return [[a, 0, 0, 0], [0, b, 0, 0], [c, d, e_, -1], [0, 0, f, 0]]


def matrix_4x4_from_translation(translation_v3, transpose=False):
    """Return an identity Matrix (4x4) as List with the translation.

    Note: if ``transpose`` is False (default), result will be:
     [[1, 0, 0, 0],
     [0, 1, 0, 0],
     [0, 0, 1, 0],
     [translation[0], translation[1], translation[2], 1]]
    if ``transpose`` is True, just transpose of it :].
    """
    if transpose:
        return [[1, 0, 0, translation_v3[0]], [0, 1, 0, translation_v3[1]],
                [0, 0, 1, translation_v3[2]], [0, 0, 0, 1]]
    return [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0],
            [translation_v3[0], translation_v3[1], translation_v3[2], 1]]


#---------------------------- Collisions Functions -----------------------------
def is_collision_point_line_2d(point, start_line, end_line):
    """Return True if Point is collided with Line in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/line-point
    # Side Note: here not using another value for checking if point near line.
    func_distance_sq = lambda x1, x2: (x1 - x2) ** 2
    d1 = sum(map(func_distance_sq, point, start_line)) ** 0.5
    d2 = sum(map(func_distance_sq, point, end_line)) ** 0.5
    return d1 + d2 == sum(map(func_distance_sq, start_line, end_line)) ** 0.5


def is_collision_line_line_2d(start_line1, end_line1, start_line2, end_line2):
    """Return True if Line1 is collided with Line2 in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/line-line
    func_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
    line_v1 = [end_line1[i] - start_line1[i] for i in range(2)]
    line_v2 = [end_line2[i] - start_line2[i] for i in range(2)]
    line_v3 = [start_line2[i] - start_line1[i] for i in range(2)]
    c = func_cross_product(line_v1, line_v2)
    a = func_cross_product(line_v3, line_v2)
    b = func_cross_product(line_v3, line_v1)
    if c >= 0:  # avoid division using math :D
        return (0 <= a <= c) and (0 <= b <= c)
    return (0 >= a >= c) and (0 >= b >= c)


def is_collision_point_circle_2d(point, circle_center, radius):
    """Return True if Point is collided with Circle in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/point-circle
    func_distance_sq = lambda x1, x2: (x1 - x2) ** 2
    return sum(map(func_distance_sq, point, circle_center)) <= radius ** 2


def is_collision_line_circle_2d(start_line, end_line, circle_center, radius):
    """Return True if Line is collided with Circle in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/line-circle
    length = 2
    line_v = [end_line[i] - start_line[i] for i in range(length)]
    magnitude_sq = sum([line_v[i] ** 2 for i in range(length)])
    if magnitude_sq:
        point_v = [circle_center[i] - start_line[i] for i in range(length)]
        t = sum([line_v[i] * point_v[i] for i in range(length)]) / magnitude_sq
        t = max(0, min(t, 1))
        closest_point = [start_line[i] + (t * line_v[i]) for i in range(length)]
    else:  # it's point not line
        closest_point = start_line
    func_dist_sq = lambda x1, x2: (x1 - x2) ** 2
    return sum(map(func_dist_sq, circle_center, closest_point)) <= radius ** 2


def is_collision_circle_circle_2d(circle_center1, radius1, circle_center2,
                                  radius2):
    """Return True if Circle1 is collided with Circle2 in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/circle-circle
    func_dist_sq = lambda x1, x2: (x1 - x2) ** 2
    radius_sq = (radius1 + radius2) ** 2
    return sum(map(func_dist_sq, circle_center1, circle_center2)) <= radius_sq


def is_collision_point_rect_2d(point, rect_topleft, rect_width, rect_height):
    """Return True if Point is collided with Rectangle in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/point-rect
    left_side, right_side = rect_topleft[0], rect_topleft[0] + rect_width
    down_side, up_side = rect_topleft[1] + rect_height, rect_topleft[1]
    return (left_side <= point[0] <= right_side and up_side <= point[
        1] <= down_side)


def is_collision_line_rect_2d(start_line, end_line, rect_topleft, rect_width,
                              rect_height):
    """Return True if Line is collided with Rectangle in 2D space.
     Otherwise, Return False.
    """
    left_side, right_side = rect_topleft[0], rect_topleft[0] + rect_width
    down_side, up_side = rect_topleft[1] + rect_height, rect_topleft[1]
    # First check if any point of line in rectangle
    if (left_side <= start_line[0] <= right_side and up_side <= start_line[
        1] <= down_side):
        return True
    if (left_side <= end_line[0] <= right_side and up_side <= end_line[
        1] <= down_side):
        return True
    # Now check if any lines collide
    rect_topright, rect_bottomleft, rect_bottomright = [
        (rect_topleft[0] + rect_width, rect_topleft[1]),
        (rect_topleft[0], rect_topleft[1] + rect_height),
        (rect_topleft[0] + rect_width, rect_topleft[1] + rect_height)]
    for start_line2, end_line2 in [(rect_topleft, rect_topright),
                                   (rect_topright, rect_bottomright),
                                   (rect_bottomright, rect_bottomleft),
                                   (rect_bottomleft, rect_topleft)]:
        func_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
        line_v1 = [end_line[i] - start_line[i] for i in range(2)]
        line_v2 = [end_line2[i] - start_line2[i] for i in range(2)]
        line_v3 = [start_line2[i] - start_line[i] for i in range(2)]
        c = func_cross_product(line_v1, line_v2)
        a = func_cross_product(line_v3, line_v2)
        b = func_cross_product(line_v3, line_v1)
        if c >= 0:  # avoid division
            if (0 <= a <= c) and (0 <= b <= c):
                return True
        else:
            if (0 >= a >= c) and (0 >= b >= c):
                return True
    return False


def is_collision_circle_rect_2d(circle_center, radius, rect_topleft, rect_width,
                                rect_height):
    """Return True if Circle is collided with Rectangle in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/circle-rect
    x = max(rect_topleft[0],
            min(circle_center[0], rect_topleft[0] + rect_width))
    y = max(rect_topleft[1],
            min(circle_center[1], rect_topleft[1] + rect_height))
    distance_sq = (circle_center[0] - x) ** 2 + (circle_center[1] - y) ** 2
    return distance_sq <= radius ** 2


def is_collision_rect_rect_2d(rect_topleft1, rect_width1, rect_height1,
                              rect_topleft2, rect_width2, rect_height2):
    """Return True if Rectangle1 is collided with Rectangle2 in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/rect-rect
    left_side, right_side = (rect_topleft1[0] - rect_width2,
                             rect_topleft1[0] + rect_width1)
    down_side, up_side = (rect_topleft1[1] + rect_height1 - rect_height2,
                          rect_topleft1[1])
    return (left_side <= rect_topleft2[0] <= right_side and down_side <=
            rect_topleft2[1] <= up_side)


def is_collision_point_triangle_2d(point, p1_triangle, p2_triangle,
                                   p3_triangle):
    """Return True if Point is collided with Triangle in 2D space.
    Otherwise, Return False.
    """
    # Info: https://www.jeffreythompson.org/collision-detection/tri-point
    point_v1 = [p1_triangle[i] - point[i] for i in range(2)]
    point_v2 = [p2_triangle[i] - point[i] for i in range(2)]
    point_v3 = [p3_triangle[i] - point[i] for i in range(2)]
    func_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
    area1 = func_cross_product(point_v1, point_v2)
    area2 = func_cross_product(point_v2, point_v3)
    area3 = func_cross_product(point_v3, point_v1)
    return area1 <= 0 and area2 <= 0 and area3 <= 0


def is_collision_line_triangle_2d(start_line, end_line, p1_triangle,
                                  p2_triangle, p3_triangle):
    """Return True if Line is collided with Triangle in 2D space.
    Otherwise, Return False.
    """
    line_v = [end_line[i] - start_line[i] for i in range(2)]
    point_v1 = [p1_triangle[i] - start_line[i] for i in range(2)]
    point_v2 = [p2_triangle[i] - start_line[i] for i in range(2)]
    point_v3 = [p3_triangle[i] - start_line[i] for i in range(2)]
    # check if any point of triangle is in other side of line
    func_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
    s1 = func_cross_product(point_v1, line_v)
    s2 = func_cross_product(point_v2, line_v)
    s3 = func_cross_product(point_v3, line_v)
    # see which point of triangle is in other direction of line
    # to skip check if all point of triangle are in one side of line
    # because it's impossible triangle to collide with line in this case
    if (s1 > 0 and s2 > 0 and s3 > 0) or (s1 < 0 and s2 < 0 and s3 < 0):
        return False
    # check one point of line if it's inside of triangle
    area1 = func_cross_product(point_v1, point_v2)
    area2 = func_cross_product(point_v2, point_v3)
    area3 = func_cross_product(point_v3, point_v1)
    if ((area1 <= 0 and area2 <= 0 and area3 <= 0) or (
            area1 >= 0 and area2 >= 0 and area3 >= 0)):
        return True
    # Now check if lines collide (we only need check 2 line of triangle)
    # base on which point of triangle is in other side of line
    # because it's impossible for line collide with all 3 line of triangle
    if ((s1 <= 0 <= s2 and s3 >= 0) or (
            s1 >= 0 >= s2 and s3 <= 0)):  # p1_triangle
        t1_v = [p2_triangle[i] - p1_triangle[i] for i in range(2)]
        a1 = func_cross_product(point_v1, t1_v)
        t2_v = [p3_triangle[i] - p1_triangle[i] for i in range(2)]
        a2 = func_cross_product(point_v1, t2_v)
        b = s1
    elif ((s1 >= 0 >= s2 and s3 >= 0) or (
            s1 <= 0 <= s2 and s3 <= 0)):  # p2_triangle
        t1_v = [p1_triangle[i] - p2_triangle[i] for i in range(2)]
        a1 = func_cross_product(point_v2, t1_v)
        t2_v = [p3_triangle[i] - p2_triangle[i] for i in range(2)]
        a2 = func_cross_product(point_v2, t2_v)
        b = s2
    else:  # p3_triangle
        t1_v = [p1_triangle[i] - p3_triangle[i] for i in range(2)]
        a1 = func_cross_product(point_v3, t1_v)
        t2_v = [p2_triangle[i] - p3_triangle[i] for i in range(2)]
        a2 = func_cross_product(point_v3, t2_v)
        b = s3
    # First line of triangle
    c1 = func_cross_product(line_v, t1_v)
    if c1 >= 0:  # avoid division
        is_collide1 = (0 <= a1 <= c1) and (0 <= b <= c1)
    else:
        is_collide1 = (0 >= a1 >= c1) and (0 >= b >= c1)
    # Second line of triangle
    c2 = func_cross_product(line_v, t2_v)
    if c2 >= 0:  # avoid division
        is_collide2 = (0 <= a2 <= c2) and (0 <= b <= c2)
    else:
        is_collide2 = (0 >= a2 >= c2) and (0 >= b >= c2)
    return is_collide1 or is_collide2


def is_collision_circle_triangle_2d(circle_center, radius, p1_triangle,
                                    p2_triangle, p3_triangle):
    """Return True if Circle is collided with Triangle in 2D space.
    Otherwise, Return False.
    """
    point_v1 = [p1_triangle[i] - circle_center[i] for i in range(2)]
    point_v2 = [p2_triangle[i] - circle_center[i] for i in range(2)]
    point_v3 = [p3_triangle[i] - circle_center[i] for i in range(2)]
    func_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
    area1 = func_cross_product(point_v1, point_v2)
    area2 = func_cross_product(point_v2, point_v3)
    area3 = func_cross_product(point_v3, point_v1)
    # First check if circle inside triangle
    if area1 <= 0 and area2 <= 0 and area3 <= 0:
        return True
    # check if circle collide with any line of triangle
    lines_of_triangle = [(p1_triangle, p2_triangle), (p2_triangle, p3_triangle),
                         (p3_triangle, p1_triangle)]
    for start_line, end_line in lines_of_triangle:
        line_v = [end_line[i] - start_line[i] for i in range(2)]
        magnitude_sq = sum(x ** 2 for x in line_v)
        if magnitude_sq:
            point_v = [circle_center[i] - start_line[i] for i in range(2)]
            t = sum(map(lambda x1, x2: x1 * x2, line_v, point_v)) / magnitude_sq
            t = max(0, min(1, t))
            closest_point = [start_line[i] + (t * line_v[i]) for i in range(2)]
        else:  # it's point not line
            closest_point = start_line
        func_distance_sq = lambda x1, x2: (x1 - x2) ** 2
        distance_sq = sum(map(func_distance_sq, circle_center, closest_point))
        if distance_sq <= radius ** 2:
            return True
    return False
