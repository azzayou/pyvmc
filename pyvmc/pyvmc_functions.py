#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Function for most Operation and Comparison between Vectors.
also for most Operation for Matrices and some collision detection.
also there are other math function (including ``math`` module its self)
for Backwork Compatibility.

Note: Quaternion order is (x, y, z, w).

Note: Euler angles Support Tait–Bryan Angles Only (no repeat axis)
and it's follow this order ``yaw`` and ``pitch`` and ``roll``.

Info: Vector is Sequence of Numbers (float or integer).

Info: Matrix is Sequence of Sequences of Numbers (float or integer).
Or in other Word Sequence of Vectors.

Info: ``yaw`` and ``pitch`` and ``roll`` is equivalent
to ``Heading`` and ``Attitude`` and ``Bank`` also equivalent
to ``α`` (φ) and ``β`` (θ) and ``γ`` (ψ) . (it's just different name :D).
"""

#### Enable Feature Python
from __future__ import division

#### Import Python library
import math  # for: cos, acos, sin, asin, tan, atan2, copysign, isinf, isnan,
# ceil, floor, trunc


try:
    from collections import Sequence, Iterable
except ImportError:
    from collections.abc import Sequence, Iterable

# no class.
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


############################### Check Functions ################################
def check_is_order_euler_supported(order):
    """Check if order for Euler angles is Supported. if it is Return it.
    Otherwise, Raise ValueError.
    """
    if order not in EulerAnglesOrders:
        raise ValueError("Support Tait–Bryan Angles Only like one of %s,"
                         " But Not %s." % (str(EulerAnglesOrders), order))
    return order


def check_is_index(index):
    """Check if index is a Tuple of 2 integer Or/And slices. if it is Return it.
    Otherwise, Raise IndexError.
    """
    func_isnt_index = lambda x: not isinstance(x, AnyIndex_Tuple)
    if any(map(func_isnt_index, index)) or len(index) != 2:
        raise IndexError("Expect tuple of 2 index (integers or/and slices),"
                         " got: %s" % str(index))
    return index


def check_is_size_matrix(expected_size, any_matrix):
    """Check if Matrix has same size as expected. if it is Return the size.
    Otherwise, Raise IndexError.
    """
    if any(map(lambda row: expected_size[1] != len(row), any_matrix)) or len(any_matrix) != expected_size[0]:
        raise IndexError("Expect size of value be %s." % str(tuple(expected_size)))
    return tuple(expected_size)  # expected_length == size_matrix


def check_is_length_obj(expected_length, *sized_obj):
    """Check if all object has same length as expected. if it is Return length.
    Otherwise, Raise IndexError.

    Warning: if argument `sized_obj` is empty. raise ValueError.
    """
    if not sized_obj:
        raise ValueError("Expect at least one argument.")
    if any(map(lambda obj: len(obj) != expected_length, sized_obj)):
        raise IndexError("Expect length to be %i." % expected_length)
    return expected_length


def check_is_square_matrix(any_matrix):
    """Check if Matrix is Square Size. if it is Return number of row/column.
    Otherwise, Raise IndexError.
    """
    num_row = len(any_matrix)
    if any(map(lambda row: num_row != len(row), any_matrix)):
        raise IndexError("Expect square of matrix NxN.")
    return num_row  # num_row == num_column


## `EM` / `em` stand for ``Error Message``
EM_ZERO_DIVISION = ZeroDivisionError("Division By Zero")
EM_ZERO_MOD = ZeroDivisionError("Modulo By Zero")
# EM_ZERO_POW_ZERO = ZeroDivisionError("Undefined Zero Power of Zero")# not used


############################ Backwork Compatibility ############################
def _math_backwork(func):
    """Decorator for math functions are NOT existed in all python version.
    make function use the defined function ONLY if math function is Not exist.

    Warning: ``func`` Must be a Function. Or it will raise TypeError.
    """
    ##### check
    if not isinstance(func, type(_math_backwork)):  # FunctionType
        raise TypeError("Expect Function type/class Not %s" % type(func))
    ##### end check
    if hasattr(math, func.__name__):
        return getattr(math, func.__name__)
    return func


@_math_backwork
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

    Info: added for backwork compatibility and for PEP 485.
    """
    if math.isnan(a) or math.isnan(b):
        return False
    if math.isinf(a) and math.isinf(b):
        return a == b  # True only if both inf or -inf
    return abs(a - b) <= max(rel_tol * max(abs(a), abs(b)), abs_tol)


@_math_backwork
def cbrt(x):
    """Return the cube root of x.

    Info: added for backwork compatibility.
    """
    return pow(x, 1/3)


@_math_backwork
def exp2(x):
    """Return 2 raised to the power of x.

    Info: added for backwork compatibility.
    """
    return pow(2, x)


@_math_backwork
def isfinite(x):
    """Return True if x is neither an infinity nor a NaN, otherwise False.

    Info: added for backwork compatibility.
    """
    return not (math.isinf(x) or math.isinf(x))


@_math_backwork
def ulp(x):
    """Return the value of the least significant bit of the float x.

    info: ULP stands for “Unit in the Last Place”.

    Info: added for backwork compatibility.
    """
    x = abs(x)
    if math.isnan(x) or math.isinf(x):
        return x
    import sys  # for: float_info
    exp = 1
    if x >= 1:
        while (x >= 2) and (exp < sys.float_info.max_exp):
            x /= 2; exp += 1
    else:
        while (x < 1) and (exp > sys.float_info.min_exp):
            x *= 2; exp -= 1
    return pow(2, exp - sys.float_info.mant_dig)


@_math_backwork
def dist(p, q):
    """Return the Euclidean distance between two points p and q,
    each given as a sequence (or iterable) of coordinates.
    The two points must have the same dimension.

    Info: added for backwork compatibility.
    """
    copy_p, copy_q = list(p), list(q)
    ##### check
    if len(copy_p) != len(copy_q):
        raise ValueError("Expect both have same length, got:"
                         " len(p)=%i, len(q)=%i" % (len(copy_p), len(copy_q)))
    ##### end check
    return sum(map(lambda x1, x2: (x1 - x2) ** 2, copy_p, copy_q)) ** 0.5


@_math_backwork
def comb(n, k):
    """Return the number of ways to choose k items from n items without
    repetition and without order.

    Return n! / (k! * (n - k)!) when ``k <= n``. Return zero when ``k > n``.

    Raises TypeError if either of the arguments are not integers.
    Raises ValueError if either of the arguments are negative.

    Info: added for backwork compatibility.
    """
    ##### check
    if n < 0 or k < 0:
        raise ValueError("Expect both n and k be Positive or Zero (>=0).")
    ##### end check
    if n < k:
        return 0
    result = n
    for i in range(1, min(k, n - k)):
        result *= (n - i) // (i + 1)
    return result


@_math_backwork
def gcd(*integers):
    """Return the greatest common divisor of the specified integer arguments.
    If any of the arguments is nonzero,then the returned value is the largest
    positive integer that is a divisor of all arguments.
    If all arguments are zero, then the returned value is 0.
    gcd() without arguments returns 0.

    Info: added for backwork compatibility.
    """
    if not integers:
        return 0
    result = integers[0]
    for n in integers[1:]:
        ##### check
        if not (isinstance(n, int) and isinstance(result, int)):
            raise TypeError("Expect integers Only.")
        ##### end check
        while n:
            result, n = n, result % n
    return abs(result)


@_math_backwork
def isqrt(n):
    """Return the integer square root of the nonnegative integer n.
    This is the floor of the exact square root of n,
    or equivalently the greatest integer a such that a² ≤ n.

    For some applications,
    it may be more convenient to have the least integer a such that n ≤ a²,
    or in other words the ceiling of the exact square root of n. For positive n,
    this can be computed using a = 1 + isqrt(n - 1).

    Info: added for backwork compatibility.
    """
    ##### check
    if not isinstance(n, int):
        raise TypeError("Expect n to be integer.")
    if n < 0:
        raise ValueError("Expect n to be Positive or Zero integer (>=0).")
    ##### end check
    result = n ** 0.5
    while result.is_integer():
        n -= 1
        result = n ** 0.5
    return int(result)


@_math_backwork
def lcm(*integers):
    """Return the least common multiple of the specified integer arguments.
    If all arguments are nonzero, then the returned value is the smallest
    positive integer that is a multiple of all arguments.
    If any of the arguments is zero, then the returned value is 0.
    lcm() without arguments returns 1.

    Info: added for backwork compatibility.
    """
    if not integers:
        return 1
    result = integers[0]
    for n in integers[1:]:
        ##### check
        if not (isinstance(n, int) and isinstance(result, int)):
            raise TypeError("Expect integers Only.")
        ##### end check
        copy_n = n
        copy_result = result
        while n:
            result, n = n, result % n
        result = (copy_result * copy_n) // result
    return abs(result)


@_math_backwork
def perm(n, k=None):
    """Return the number of ways to choose k items from n items without
    repetition and with order.

    Evaluates to n! / (n - k)! when k <= n and evaluates to zero when k > n.

    If k is not specified or is None, then Returns n!.

    Raises TypeError if either of the arguments are not integers.
    Raises ValueError if either of the arguments are negative.

    Info: added for backwork compatibility.
    """
    if k is None:
        k = n
    ##### check
    if n < 0 or k < 0:
        raise ValueError("Expect both n and k be Positive or Zero (>=0).")
    ##### end check
    if n < k:
        return 0
    result = 1
    while k:
        result *= n
        n, k = n-1, k-1
    return result


@_math_backwork
def erf(x):
    """Return the error function at x.

    Info: https://en.wikipedia.org/wiki/Error_function

    Info: added for backwork compatibility.
    """
    ## Info: https://en.wikipedia.org/wiki/Error_function#Bounds_and_numerical_approximations
    ## use same method to calculate ``erfc`` then convert it to ``erf``:
    # erfc(x) = 1 - erf(x)  <=> erf(x) = 1 - erfc(x)
    is_neg = (x < 0)
    x, x_sq = abs(x), x*x
    result = 0.56418958354775629 / (x + 2.06955023132914151)
    P1 = (2.71078540045147805, 5.80755613130301624, 3.47469513777439592,
          12.0740203640631411, 4.00561509202259545, 9.30596659485887898,
          5.16722705817812584, 9.12661617673673262, 5.95908795446633271,
          9.19435612886969243)
    P2 = (3.47954057099518960, 12.06166887286239555, 3.72068443960225092,
          8.44319781003968454, 3.90225704029924078, 6.36161630953880464,
          4.03296893109262491, 5.13578530585681539, 4.11240942957450885,
          4.48640329523408675)
    for i in range(0, len(P1), 2):
        result *= (x_sq + P1[i]*x + P1[i+1]) / (x_sq + P2[i]*x + P2[i+1])
    result *= math.exp(-x_sq)
    if is_neg:
        return result - 1  # same as: 1 - (2 - result)
    return 1 - result


@_math_backwork
def erfc(x):
    """Return Complementary error function at x.

    Info: https://en.wikipedia.org/wiki/Error_function#Complementary_error_function

    Info: added for backwork compatibility.
    """
    ## Info: https://en.wikipedia.org/wiki/Error_function#Approximation_with_elementary_functions
    is_neg = (x < 0)
    x, x_sq = abs(x), x*x
    result = 0.56418958354775629 / (x + 2.06955023132914151)
    P1 = (2.71078540045147805, 5.80755613130301624, 3.47469513777439592,
          12.0740203640631411, 4.00561509202259545, 9.30596659485887898,
          5.16722705817812584, 9.12661617673673262, 5.95908795446633271,
          9.19435612886969243)
    P2 = (3.47954057099518960, 12.06166887286239555, 3.72068443960225092,
          8.44319781003968454, 3.90225704029924078, 6.36161630953880464,
          4.03296893109262491, 5.13578530585681539, 4.11240942957450885,
          4.48640329523408675)
    for i in range(0, len(P1), 2):
        result *= (x_sq + P1[i]*x + P1[i+1]) / (x_sq + P2[i]*x + P2[i+1])
    result *= math.exp(-x_sq)
    if is_neg:
        return 2 - result
    return result


@_math_backwork
def gamma(x):
    """Return Gamma function at x.

    Info: https://en.wikipedia.org/wiki/Gamma_function

    Info: added for backwork compatibility.
    """
    if float(x).is_integer():
        if x <= 0:
            raise ValueError("Expect a Noninteger or Positive integer (>0),"
                             " got: %s" % str(x))
        factorial_result = 1
        x = int(x)
        while x:
            factorial_result *= x
            x -= 1
        return factorial_result
    ## Info: https://rosettacode.org/wiki/Gamma_function#C
    A = 13  # using `13` instead because it gives more accurate result.
    k_factor = 1.0
    result = 2.5066282746310005  # (2 * pi) ** 0.5
    for k in range(1, A):
        result += math.exp(A - k) * pow(A - k, k - 0.5) / (k_factor * (x + k))
        k_factor *= -k
    result *= math.exp(-(x + A)) * pow(x + A, x + 0.5) / x
    return result


@_math_backwork
def lgamma(x):
    """Return the natural logarithm of the absolute value of
    the Gamma function at x.

    Info: https://en.wikipedia.org/wiki/Gamma_function#Log-gamma_function

    Info: added for backwork compatibility.
    """
    ##### check
    if x <= 0:
        raise ValueError("Expected a Positive integer (>0), got: %s" % x)
    ##### end check
    ## Info: https://en.wikipedia.org/wiki/Lanczos_approximation
    half_add_log2pi = 0.9189385332046727  # 0.5 + math.log(2*pi)
    G = 7
    P = (0.99999999999980993, 676.5203681218851, -1259.1392167224028,
         771.32342877765313, -176.61502916214059, 12.507343278686905,
         -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7)
    series = P[0] + sum(map(lambda i: P[i] / (x + i - 1), range(1, len(P))))
    t = x + G - 0.5
    return half_add_log2pi + ((x - 0.5) * math.log(t)) - t + math.log(series)


############################## Important Function ##############################
def supported_euler_orders():
    """Return All Supported order axis for Euler Angles."""
    return EulerAnglesOrders


def xor(a, b):
    """``a`` XOR ``b`` is equivalent to: ((not a) and not b) or (a and b)."""
    return ((not a) and not b) or (a and b)


def degrees(x):
    """Convert angle ``x`` from radians to degrees."""
    return x * 57.295779513082321  # this's accurate value of (180/pi)


def radians(x):
    """Convert angle ``x`` from degrees to radians."""
    return x * (1.745329251994329 * 0.01)  # this's accurate value of (pi/180)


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
    ##### check
    if x_min > x_max:
        raise ValueError("Invalid range `%s`" % from_range)
    if y_min > y_max:
        raise ValueError("Invalid range `%s`" % to_range)
    if not (x_min <= value <= x_max):
        raise ValueError(
            "Value `%s` is Out of Range between %s" % (value, str(from_range)))
    ##### end check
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

    >>> lexicographic_algorithm = permutations([1, 2, 3], algorithm=1)
    >>> steinhaus_algorithm = permutations([1, 2, 3])
    >>> heaps_algorithm = permutations([1, 2, 3], algorithm=3)
    >>> all_algorithms = zip(lexicographic_algorithm,
    ...     steinhaus_algorithm, heaps_algorithm)
    >>> for lex, stein, heap in all_algorithms:
    ...     print(lex, " | ", stein, " | ", heap)
    [1, 2, 3]  |  [1, 2, 3]  |  [1, 2, 3]
    [1, 3, 2]  |  [1, 3, 2]  |  [2, 1, 3]
    [2, 1, 3]  |  [3, 1, 2]  |  [3, 1, 2]
    [2, 3, 1]  |  [3, 2, 1]  |  [1, 3, 2]
    [3, 1, 2]  |  [2, 3, 1]  |  [2, 3, 1]
    [3, 2, 1]  |  [2, 1, 3]  |  [3, 2, 1]
    """
    result = []
    if algorithm == 1:
        ## Info: https://rosettacode.org/wiki/Permutations#version_1
        pool = tuple(iterable)
        length = len(pool)
        indices = list(range(length))
        k = math.factorial(length)
        while k:
            result.append([pool[i] for i in indices])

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
            k -= 1
    elif algorithm == 2:
        ## Info: https://rosettacode.org/wiki/Permutations_by_swapping#Python:_Iterative_version_of_the_recursive
        result = [[]]
        for j in iterable:
            result = [item[:k] + [j] + item[k:]
                     for i, item in enumerate(result)
                     for k in (range(len(item) + 1) if i%2 else range(len(item), -1, -1))]
    elif algorithm == 3:
        ## Info: https://rosettacode.org/wiki/Permutations#C#
        pool = tuple(iterable)
        length = len(pool)
        indices = list(range(length))
        state = [0] * length
        result.append([pool[i] for i in indices])

        i = 0
        while i < length:
            if state[i] < i:
                left = 0 if i % 2 == 0 else state[i]
                indices[left], indices[i] = indices[i], indices[left]
                result.append([pool[i] for i in indices])
                state[i] += 1
                i = 1
            else:
                state[i] = 0
                i += 1
    elif algorithm == 4: pass  # TODO add Ehrlich's star-transposition algorithm
    elif algorithm == 5: pass  # TODO add Zaks' prefix reversal algorithm
    elif algorithm == 6: pass  # TODO add Sawada-Williams' algorithm
    elif algorithm == 7: pass  # TODO add Corbett's algorithm
    elif algorithm == 8: pass  # TODO add Single-track ordering
    elif algorithm == 9: pass  # TODO add Single-track Gray code
    elif algorithm == 10: pass  # TODO add Nested swaps generating algorithm
    else:
        raise ValueError("Expect integer between [1, 10], got: %s" % algorithm)
    return iter(result)


def sub_values(iterable):
    """Subtract all numbers inside an iterable."""
    iterator = iter(iterable)
    result = next(iterator)
    return result - sum(iterator)


def mul_values(iterable):
    """Multiply all numbers inside an iterable.

    Warning: in case if ``iterable`` is empty. function will Return 1.
    """
    result = 1
    for n in iterable:
        result *= n
    return result


def int_from_str_or_bytes(str_or_bytes, base):
    """Convert string/bytes to integer.

    Warning: ``str_or_bytes`` if it's Unicode string (e.g: "\xff", "\xef").
    it will raise ValueError.

    Examples:

    >>> int_from_str_or_bytes("0xff", base=16)
    255
    >>> int_from_str_or_bytes("ff", base=16)
    255
    >>> try:
    ...     int_from_str_or_bytes("\xff", base=16)  # BAD it's Unicode
    ... except ValueError as error:
    ...     print(error)
    invalid literal for int() with base 16: 'ÿ'
    >>> int_from_str_or_bytes("0o77", base=8)
    63
    >>> int_from_str_or_bytes("77", base=8)
    63
    >>> int_from_str_or_bytes("0b01011", base=2)
    11
    >>> int_from_str_or_bytes("1011", base=2)
    11
    >>> int_from_str_or_bytes(b"0xff", base=16)
    255
    >>> int_from_str_or_bytes(b"ff", base=16)
    255
    >>> # int_from_str_or_bytes(b"\xff", base=16)  # output: 255
    >>> int_from_str_or_bytes(b"0o77", base=8)
    63
    >>> int_from_str_or_bytes(b"77", base=8)
    63
    >>> int_from_str_or_bytes(b"0b01011", base=2)
    11
    >>> int_from_str_or_bytes(b"1011", base=2)
    11
    """
    if str_or_bytes.isalnum():  # for str/bytes like: "0xff", "ff", "0o70"
        return int(str_or_bytes, base=base)
    else:  # hex code like: "\x0f" or b"\x0f"
        try:  # In Python 2 (both of `bytes` and `str` are same class/type)
            return int(str_or_bytes.encode("hex"), base=base)
        except (AttributeError, LookupError):
            if isinstance(str_or_bytes, str):  # TODO find way to get hex code
                message = ("Expect bytes of hex code Or str/bytes of number "
                           "base %i, got: `%s`")
                raise ValueError(message % (base, str_or_bytes))
            else:  # hex code bytes like: b"\x0f"
                hex_code = "%02x" % str_or_bytes[0]
                return int(hex_code, base=base)


################################ Check Functions ###############################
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
        is_all_eq = all(map(lambda x: (a == b == x), c))
        is_all_pos = all(map(lambda x: (a > 0) and (b > 0) and (x > 0), c))
        is_all_neg = all(map(lambda x: (a < 0) and (b < 0) and (x < 0), c))
    else:
        is_all_eq = (a == b) # in case of zero Or all has same value
        is_all_pos = (a > 0 and b > 0)
        is_all_neg = (a < 0 and b < 0)
    return is_all_eq or is_all_pos or is_all_neg


def is_sequence(obj):
    """Return True if object is instance of Sequence And NOT (str Or bytes Or
    bytearray). Otherwise, Return False.
    """
    not_wanted = (str, bytes, bytearray)
    return isinstance(obj, Sequence) and not isinstance(obj, not_wanted)


def is_has_only(iterable, expect_value, use_is=False):
    """Return True if Iterable has Only the expected value.
    Otherwise, Return False.

    Note: if ``use_is`` is True. function will use `is` for checking. Otherwise,
    use `==` for checking if All values are expected values.
    """
    if use_is:
        return all(map(lambda item: item is expect_value, iterable))
    return all(map(lambda item: item == expect_value, iterable))


def is_contain_only(iterable, expect_types, use_issubclass=False):
    """Return True if Iterable contain Only at least one of the expected types.
    Otherwise, Return False.

    Note: if ``use_issubclass`` is True. function will use `issubclass` for
    checking. Otherwise, use `isinstance` for checking if All values are
    expected values.
    """
    if use_issubclass:
        return all(
            map(lambda item: issubclass(type(item), expect_types), iterable))
    return all(map(lambda item: isinstance(item, expect_types), iterable))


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
    >>> is_number(NaN)
    True
    >>> is_number(-NaN)
    True
    >>> is_number(NaN, not_nan=True)
    False
    >>> is_number(-NaN, not_nan=True)
    False
    >>> is_number(NaN, not_inf=True)
    True
    >>> is_number(-NaN, not_nan=True, not_inf=True)
    False
    >>> is_number(Inf)
    True
    >>> is_number(-Inf)
    True
    >>> is_number(Inf, not_inf=True)
    False
    >>> is_number(-Inf, not_inf=True)
    False
    >>> is_number(Inf, not_nan=True)
    True
    >>> is_number(Inf, not_nan=True, not_inf=True)
    False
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
    func_is_number = lambda o: is_number(o, not_nan=not_nan, not_inf=not_inf)
    return all(map(func_is_number, iterable))


def is_all_same_length(iterable, specific_length=None):
    """Return True if all Sized object have same length Or Equal To
    ``specific_length`` if specified. Otherwise, Return False.
    """
    if specific_length is not None:
        return all(map(lambda obj: specific_length == len(obj), iterable))
    iterator = iter(iterable)
    length = len(next(iterator))
    return all(map(lambda obj: length == len(obj), iterator))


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
    >>> not_vector = map(lambda x: x**2, range(100))  # event it has only number
    >>> ## in Python 2 ``map`` is return list (Sequence).
    >>> ## But Python 3 ``map`` return instance of ``map`` (not Sequence)
    >>> is_vector(not_vector)
    False
    >>> NOT_VECTOR = "12344"  # ARE YOU KIDDING MEE !!?!
    >>> is_vector(NOT_VECTOR)
    False
    >>> is_vector(NOT_VECTOR, specific_length=1)
    False
    """
    if is_sequence(obj):
        is_same_length = (True if specific_length is None
                          else (len(obj) == specific_length))
        return is_all_numbers(obj) and is_same_length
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

    >>> not_matrix1 = [[1,2,3], [1,2], [1,2,3]]  #all rows Must have same length
    >>> is_matrix(not_matrix1)
    False
    >>> matrix1 = [[1,2,3], [1,2,3], [1,2,3]]
    >>> is_matrix(matrix1)
    True
    >>> not_matrix2 = [[1,], [1,], [1,2]]  #all rows Must have same length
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
        func_check_len_vec = lambda v: is_vector(v, specific_length=len_col)
        return all(map(func_check_len_vec, obj)) and (len(obj) == len_row)
    return False


########################## Simple Operation Functions ##########################
def vector_add_vectors(*any_vectors):
    """Addition between Vectors (Must have same length).

    Warning: if no argument is giving. it will raise ValueError.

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
    ##### check
    if not any_vectors:
        raise ValueError("Expect at least on argument. got Nothing.")
    length = check_is_length_obj(len(any_vectors[0]), *any_vectors[1:])
    ##### check
    return map(lambda i: sum(map(lambda v: v[i], any_vectors)), range(length))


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
        return map(lambda x: x + sum(values), any_vector)
    return map(lambda x: x + values, any_vector)


def vector_sub_vectors(*any_vectors):
    """Subtract between Vectors (Must have same length).

    Warning: if no argument is giving. it will raise ValueError.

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
    ##### check
    if not any_vectors:
        raise ValueError("Expect at least on argument. got Nothing.")
    length = check_is_length_obj(len(any_vectors[0]), *any_vectors[1:])
    ##### check
    func_sum = lambda index: sum(map(lambda v: v[index], any_vectors[1:]))
    return map(lambda i: any_vectors[0][i] - func_sum(i), range(length))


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
            return map(lambda x: value - x, any_vector)
        return map(lambda x: values - x, any_vector)
    if isinstance(values, Iterable):
        return map(lambda x: x - sum(values), any_vector)
    return map(lambda x: x - values, any_vector)


def vector_mul_vectors(*any_vectors):
    """Multiplication between Vectors (Must have same length).

    Warning: if no argument is giving. it will raise ValueError.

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
    >>> try:
    ...     print(vector_mul_vectors(v1_mul, (1, 2, 3)))
    ... except IndexError:
    ...     print("Those Vectors Don't Have Same Length.")
    Those Vectors Don't Have Same Length.
    """
    ##### check
    if not any_vectors:
        raise ValueError("Expect at least on argument. got Nothing.")
    length = check_is_length_obj(len(any_vectors[0]), *any_vectors[1:])
    ##### check
    def func_mul(index):
        result = 1
        for v in any_vectors:
            result *= v[index]
        return result
    return map(func_mul, range(length))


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
        return map(lambda x: x * value, any_vector)
    return map(lambda x: x * values, any_vector)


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
    ##### check
    check_is_length_obj(len(v1), v2)
    if not all(v2):
        raise EM_ZERO_DIVISION
    ##### end check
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
        ##### check
        if not all(any_vector):
            raise EM_ZERO_DIVISION
        ##### end check
        return map(lambda x: value / x, any_vector)
    ##### check
    if value == 0:
        raise EM_ZERO_DIVISION
    ##### end check
    return map(lambda x: x / value, any_vector)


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
    ##### check
    check_is_length_obj(len(v1), v2)
    if not all(v2):
        raise EM_ZERO_DIVISION
    ##### end check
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
        ##### check
        if not all(any_vector):
            raise EM_ZERO_DIVISION
        ##### end check
        return map(lambda x: value // x, any_vector)
    ##### check
    if value == 0:
        raise EM_ZERO_DIVISION
    ##### end check
    return map(lambda x: x // value, any_vector)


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
    ##### check
    check_is_length_obj(len(v1), v2)
    if not all(v2):
        raise EM_ZERO_MOD
    ##### end check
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
        ##### check
        if not all(any_vector):
            raise EM_ZERO_MOD
        ##### end check
        return map(lambda x: value % x, any_vector)
    ##### check
    if value == 0:
        raise EM_ZERO_MOD
    ##### end check
    return map(lambda x: x % value, any_vector)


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
        return map(lambda x: pow(value, x, mod=mod), any_vector)
    return map(lambda x: pow(x, value, mod=mod), any_vector)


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
    check_is_length_obj(len(v1), v2)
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
        return map(lambda x: divmod(value, x), any_vector)
    return map(lambda x: divmod(x, value), any_vector)


########################## Simple Comparison Functions #########################
def is_vector_lt_vector(v1, v2):
    """Return True if All values in First Vector are Less Than Second Vector,
    Otherwise False.

    Warning: in case vector doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(v1), v2)
    return all(map(lambda x1, x2: x1 < x2, v1, v2))


def is_vector_le_vector(v1, v2):
    """Return True if All values in First Vector are Less Than Or Equal To
    Second Vector, Otherwise False.

    Warning: in case vector doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(v1), v2)
    return all(map(lambda x1, x2: x1 <= x2, v1, v2))


def is_vector_eq_vector(v1, v2):
    """Return True if All values in First Vector are Equal To Second Vector.
    Otherwise, Return False.

    Warning: in case vectors doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(v1), v2)
    return all(map(lambda x1, x2: x1 == x2, v1, v2))


def is_vector_ne_vector(v1, v2):
    """Return True if All values in First Vector are Not Equal To Second Vector.
    Otherwise, Return False.

    Warning: in case vectors doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(v1), v2)
    return all(map(lambda x1, x2: x1 != x2, v1, v2))


def is_vector_gt_vector(v1, v2):
    """Return True if All values in First Vector are Greater Than Second Vector.
    Otherwise, Return False.

    Warning: in case vectors doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(v1), v2)
    return all(map(lambda x1, x2: x1 > x2, v1, v2))


def is_vector_ge_vector(v1, v2):
    """Return True if All values in First Vector are Greater Than Or Equal To
    Second Vector. Otherwise, Return False.

    Warning: in case vectors doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(v1), v2)
    return all(map(lambda x1, x2: x1 >= x2, v1, v2))


############# Comparison With Value
def is_vector_lt_value(any_vector, value):
    """Return True if all value of vector are Less Than specific Number.
    Otherwise, Return False.
    """
    return all(map(lambda x: x < value, any_vector))


def is_vector_le_value(any_vector, value):
    """Return True if all value of vector are Less Than Or Equal To a Number.
    Otherwise, Return False.
    """
    return all(map(lambda x: x <= value, any_vector))


def is_vector_eq_value(any_vector, value):
    """Return True if all value of vector are Equal To specific Number.
    Otherwise, Return False.
    """
    return all(map(lambda x: x == value, any_vector))


def is_vector_ne_value(any_vector, value):
    """Return True if all value of vector are Not Equal To specific Number.
    Otherwise, Return False.
    """
    return all(map(lambda x: x != value, any_vector))


def is_vector_gt_value(any_vector, value):
    """Return True if all value of vector are Greater Than specific Number.
    Otherwise, Return False.
    """
    return all(map(lambda x: x > value, any_vector))


def is_vector_ge_value(any_vector, value):
    """Return True if all value of vector are Greater Than Or Equal To a Number.
    Otherwise, Return False.
    """
    return all(map(lambda x: x >= value, any_vector))


############# Compare Vector with 0
def is_vector_negative_not_zero(any_vector):
    """Return True if all value of vector are Less Than 0.
    Otherwise, Return False.
    """
    return all(map(lambda x: x < 0, any_vector))


def is_vector_negative(any_vector):
    """Return True if all value of vector are Less Than Or Equal To 0.
    Otherwise, Return False.
    """
    return all(map(lambda x: x <= 0, any_vector))


def is_vector_eq_zero(any_vector):
    """Return True if All value of vector are Equal To 0.
    Otherwise, Return False.
    """
    return all(map(lambda x: x == 0, any_vector))


def is_vector_ne_zero(any_vector):
    """Return True if All value of vector are NOT Equal To 0.
    Otherwise, Return False.
    """
    return all(map(lambda x: x != 0, any_vector))


def is_vector_positive_not_zero(any_vector):
    """Return True if All value of vector are Greater Than 0.
    Otherwise, Return False.
    """
    return all(map(lambda x: x > 0, any_vector))


def is_vector_positive(any_vector):
    """Return True if All value of vector are Greater Than Or Equal To 0.
    Otherwise, Return False.
    """
    return all(map(lambda x: x >= 0, any_vector))


################## Vector isclose
def is_vector_close_vector(v1, v2, rel_tol=1e-09, abs_tol=0.0):
    """Return True if All value in First Vector are Close To Second Vector.
    Otherwise, Return False.

    Warning: in case vector doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(v1), v2)
    return all(
        map(lambda x1, x2: isclose(x1, x2, rel_tol=rel_tol, abs_tol=abs_tol),
            v1, v2))


def is_vector_close_value(any_vector, value, rel_tol=1e-09, abs_tol=0.0):
    """Return True if All value of vector are Close To specific Number.
    Otherwise, Return False.
    """
    return all(
        map(lambda x: isclose(x, value, rel_tol=rel_tol, abs_tol=abs_tol),
            any_vector))


def is_vector_close_zero(any_vector, abs_tol=epsilon):
    """Return True if All value of vector are Close To 0.
    Otherwise, Return False.
    """
    return all(map(lambda x: isclose(x, 0, abs_tol=abs_tol), any_vector))


################## Vector is NaN or Inf
def is_vector_nan_or_inf(any_vector, is_any=False):
    """Return True if value of Vector is ``float("nan")`` (Not a Number) or
    ``float("inf")`` (Infinite). Otherwise, Return False.

    Note: if ``is_any`` is True. Return True if Any value in Vector is
    ``float("nan")`` Or ``float("inf")``. Otherwise, Return False.
    if ``is_any`` is False. Return True if All value in Vector is
    ``float("nan")`` Or ``float("inf")``. Otherwise, Return False.
    """
    is_nan_or_inf = lambda x: math.isnan(x) or math.isinf(x)
    if is_any:
        return any(map(is_nan_or_inf, any_vector))
    return all(map(is_nan_or_inf, any_vector))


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
        return any(map(math.isnan, any_vector))
    return all(map(math.isnan, any_vector))


def is_vector_inf(any_vector, is_any=False):
    """Return True if value of Vector is ``float("inf")`` (Infinite).
     Otherwise, Return False.

    Note: if ``is_any`` is True. Return True if Any value in Vector is
    ``float("inf")``. Otherwise, Return False.
    if ``is_any`` is False. Return True if All value in Vector is
    ``float("inf")``. Otherwise, Return False.
    """
    if is_any:
        return any(map(math.isinf, any_vector))
    return all(map(math.isinf, any_vector))


######################### Specific Operation Functions #########################
def dot_product_vectors(*any_vectors):
    """Return Dot Product between Vectors (Must have same length).

    Warning: if not argument is giving. it will raise ValueError

    Warning: in case vector doesn't have same length. it will raise IndexError.

    Examples:

    >>> v1 = (7, 9)
    >>> v2 = (0.5, 2)
    >>> print(dot_product_vectors(v1, v2))
    21.5
    >>> v1 = [1, -90, 6]  # works with any Sequence
    >>> v2 = (10, 0.5, 7)
    >>> print(dot_product_vectors(v1, v2))
    7.0
    """
    ##### check
    if not any_vectors:
        raise ValueError("Expect at least one argument. got nothing.")
    length = check_is_length_obj(len(any_vectors[0]), *any_vectors)
    ##### end check
    def func_mul(index):
        result = 1
        for v in any_vectors:
            result *= v[index]
        return result
    return sum(map(func_mul, range(length)))


def distance_vectors_sq(from_v1, to_v2):
    """Give Square of distance Between 2 Vectors (Must have same length).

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
    """Give distance Between 2 Vectors (Must have same length).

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
    return sum(map(lambda x: x ** 2, any_vector))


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
    return sum(map(lambda x: x ** 2, any_vector)) ** 0.5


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
        magnitude = sum(map(lambda x: x ** 2, any_vector)) ** 0.5
        return map(lambda x: x / magnitude, any_vector)
    return any_vector


def is_vector_normalized(any_vector):
    """Return True if vector is normalized, Otherwise Return False."""
    return isclose(sum(map(lambda x: x ** 2, any_vector)), 1)


def vector_direction(from_v1, to_v2):
    """Return Normalized Vector of direction between 2 Vectors.

    Warning: in case vectors doesn't have same length. it will raise IndexError.

    Examples:

    >>> point_v1 = (10, 10)
    >>> point_v2 = (1, 1)
    >>> mid_point1 = vector_direction(point_v1, point_v2)
    >>> print(list(mid_point1))
    [0.7071067811865476, 0.7071067811865476]
    >>> point_v3 = (-1, 5, 9)
    >>> point_v4 = (18, 0, -10)
    >>> mid_point2 = vector_direction(point_v3, point_v4)
    >>> print(list(mid_point2))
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
    formula used for Reflect is ``v - 2(v·n)n``.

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
    return map(lambda x: max(min_value, min(x, max_value)), any_vector)


def vector_clamp_vectors(any_vector, min_vector, max_vector):
    """Return Clamp of Vector using vectors.

    Warning: in case vectors doesn't have same length. it will raise IndexError.
    """
    check_is_length_obj(len(any_vector), min_vector)
    check_is_length_obj(len(any_vector), max_vector)
    func_clamp = lambda n, min_n, max_n: max(min_n, min(n, max_n))
    return map(func_clamp, any_vector, min_vector, max_vector)


def vector_round(any_vector, ndigits=None):
    """Return Round Vector."""
    return map(lambda x: round(x, ndigits=ndigits), any_vector)


def vector_ceil(any_vector):
    """Return Ceiling of Vector."""
    return map(math.ceil, any_vector)


def vector_floor(any_vector):
    """Return Floor of Vector."""
    return map(math.floor, any_vector)

def vector_trunc(any_vector):
    """Return Truncates of Vector."""
    return map(math.trunc, any_vector)


def vector_negative(any_vector):
    """Return negative (changing sign) of Vector."""
    return map(lambda x: -x, any_vector)


def vector_abs(any_vector):
    """Return absolute of Vector."""
    return map(abs, any_vector)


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


#################################### Vector2 ###################################
def cross_product_v2(v1, v2):
    """Cross Product Between 2 Vector2 (x, y).
    Return a Tuple of 3 Numbers (First 2 Numbers are always zero 0).

    Warning: if any length of ``v1`` or ``v2`` or ``center`` Not Equal To 2.
    it will raise IndexError.

    Examples:

    >>> v1_cross = (1, 2)
    >>> v2_cross = (10, 7)
    >>> print(cross_product_v2(v1_cross, v2_cross))
    (0, 0, -13)
    >>> v1_cross = (3, 7)
    >>> v2_cross = (5, 12)
    >>> print(cross_product_v2(v1_cross, v2_cross))
    (0, 0, 1)
    """
    ##### check
    if not (len(v1) == len(v2) == 2):
        got = "v1=%s, v2=%s" % (str(v1), str(v2))
        raise IndexError("Expect `v1` And `v2` be Vector2, got: `%s`" % got)
    ##### end check
    return 0, 0, (v1[0] * v2[1]) - (v1[1] * v2[0])


def angle_v2(v1, v2, center=None):
    """Return Angle (in radians range in [-pi, pi]) Between 2 Vector2 (x, y)
    based on center.

    Warning: if any length of ``v1`` or ``v2`` or ``center`` Not Equal To 2.
    it will raise IndexError.

    Warning: ``center`` Must not Equal To any ``v1`` or ``v2``.
    it will Raise ValueError.

    Note: if ``center`` is None Or not specified. it will be [x=0, y=0].

    Note: output will return angle in radius between [-pi, pi].

    Examples:

    >>> vector1 = (0, 1)
    >>> vector2 = (1, 0)
    >>> print(angle_v2(vector1, vector2))
    -1.5707963267948966
    >>> print(angle_v2(vector2, vector1))
    1.5707963267948966
    >>> print(angle_v2(vector1, vector2, center=(0.5, 0.5)))
    3.141592653589793
    >>> print(angle_v2(vector2, vector1, center=(0.5, 0.5)))
    3.141592653589793
    >>> try:
    ...     print(angle_v2(vector1, vector2, center=(1, 0)))
    ... except ValueError:
    ...     print("DON'T make any point/vector same as center!!")
    DON'T make any point/vector same as center!!
    """
    if not center:
        center = [0, 0]
    ##### check
    if not (len(center) == len(v1) == len(v2) == 2):
        message = "Expect `center` And `v1` And `v2` be Vector2, got `%s`"
        got = "v1=%s, v2=%s, center=%s" % (str(v1), str(v2), str(center))
        raise IndexError(message % got)
    if (all(map(lambda c, x: c == x, center, v1))
            or all(map(lambda c, x: c == x, center, v2))):
        message = "Expect `center` Not Equal To `v1` or `v2`, got: `%s`"
        got = "v1=%s, v2=%s, center=%s" % (str(v1), str(v2), str(center))
        raise ValueError(message % got)
    ##### end check
    v1 = list(map(lambda x, c: x - c, v1, center))
    v2 = list(map(lambda x, c: x - c, v2, center))
    return math.atan2((v1[0] * v2[1]) - (v1[1] * v2[0]),  # cross product
                      sum(map(lambda x1, x2: x1 * x2, v1, v2)))  # dot product


#################################### Vector3 ###################################
def cross_product_v3(v1, v2):
    """Cross Product Between 2 Vector3 (x, y, z). Return a Tuple of 3 Numbers.

    Warning: if any length of ``v1`` or ``v2`` or ``center`` Not Equal To 3.
    it will raise IndexError.

    Examples:

    >>> v1_cross = (1, 2, 10)
    >>> v2_cross = (10, 7, 3)
    >>> print(cross_product_v3(v1_cross, v2_cross))
    (-64, 97, -13)
    >>> v3_cross = (-4, 0, 8)
    >>> v4_cross = (9, 16, 2)
    >>> print(cross_product_v3(v3_cross, v4_cross))
    (-128, 80, -64)
    """
    ##### check
    if not (len(v1) == len(v2) == 3):
        got = "v1=%s, v2=%s" % (str(v1), str(v2))
        raise IndexError("Expect `v1` And `v2` be Vector3, got: `%s`" % got)
    ##### end check
    return ((v1[1] * v2[2]) - (v1[2] * v2[1]),
            (v1[2] * v2[0]) - (v1[0] * v2[2]),
            (v1[0] * v2[1]) - (v1[1] * v2[0]))


def angle_v3(v1, v2, center=None):
    """Return Angle (in radians range in [-pi, pi]) Between 2 Vector3 (x, y, z)
     based on center.

    Warning: if any length of ``v1`` or ``v2`` or ``center`` Not Equal To 3.
    it will raise IndexError.

    Warning: ``center`` Must not Equal To any ``v1`` or ``v2``.
    it will Raise ValueError.

    Note: if ``center`` is None Or not specified. it will be [x=0, y=0, z=0].

    Examples:

    >>> vector1 = (0, 1, 0)
    >>> vector2 = (1, 0, 1)
    >>> vector3 = (10, 2, 10)
    >>> print(angle_v3(vector1, vector2))
    1.5707963267948966
    >>> print(angle_v3(vector2, vector1))
    1.5707963267948966
    >>> print(angle_v3(vector1, vector3))
    1.4303066250413763
    >>> print(angle_v3(vector3, vector1))
    ... # in 3D reverse the order not change result !
    1.4303066250413763
    >>> print(angle_v3(vector1, vector2, center=(0.5, 0.5, 0.5)))
    3.141592653589793
    >>> print(angle_v3(vector2, vector1, center=(0.5, 0.5, 0.5)))
    3.141592653589793
    >>> try:
    ...     print(angle_v3(vector1, vector2, center=(1, 0, 1)))
    ... except ValueError:
    ...     print("DON'T make any point/vector same as center!!")
    DON'T make any point/vector same as center!!
    """
    if not center:
        center = [0, 0, 0]
    ##### check
    if not (len(center) == len(v1) == len(v2) == 3):
        message = "Expect `center` And `v1` And `v2` be Vector3, got: `%s`"
        got = "v1=%s, v2=%s, center=%s" % (str(v1), str(v2), str(center))
        raise IndexError(message % got)
    if (all(map(lambda c, x: c == x, center, v1))
            or all(map(lambda c, x: c == x, center, v2))):
        message = "Expect `center` Not Equal To `v1` or `v2`, got: `%s`"
        got = "v1=%s, v2=%s, center=%s" % (str(v1), str(v2), str(center))
        raise ValueError(message % got)
    ##### end check
    v1 = list(map(lambda x, c: x - c, v1, center))
    v2 = list(map(lambda x, c: x - c, v2, center))
    cross_product = ((v1[1] * v2[2]) - (v1[2] * v2[1]),
                     (v1[2] * v2[0]) - (v1[0] * v2[2]),
                     (v1[0] * v2[1]) - (v1[1] * v2[0]))
    return math.atan2(sum(map(lambda x: x ** 2, cross_product)) ** 0.5,
                      sum(map(lambda x1, x2: x1 * x2, v1, v2)))  # dot product


def axis_angle_from_quaternion(quaternion):
    """Return Axis and Angle (in radians [0, 2*pi]) in Tuple from Quaternion."""
    axis, w = quaternion[:3], quaternion[3]
    angle = 2 * math.acos(w)
    num = (1 - w ** 2) ** 0.5
    if num:
        return tuple(map(lambda x: x / num, axis)), angle
    return axis, angle


def axis_angle_from_matrix_3x3(any_matrix_3x3):
    """Return Axis and Angle (in radians [0, 2*pi]) in Tuple from Matrix 3x3."""
    ##### Doubles conversion: Matrix 3x3 -> Quaternion -> Axis Angle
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
    num = (1 - w ** 2) ** 0.5
    if num:
        return tuple(map(lambda x: x / num, axis)), angle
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
    ## Doubles conversion: Euler Angles -> Quaternion -> Axis angle
    order = check_is_order_euler_supported(order.upper())
    yaw, pitch, roll = (yaw % tau) / 2, (pitch % tau) / 2, (roll % tau) / 2
    qx = lambda a: (math.sin(a), 0, 0, math.cos(a))
    qy = lambda b: (0, math.sin(b), 0, math.cos(b))
    qz = lambda c: (0, 0, math.sin(c), math.cos(c))
    ## TODO add lambda function for multiplication between 3 quaternion directly
    if order == "XYZ":
        x, y, z, w = quaternion_mul_quaternions(qx(yaw), qy(pitch), qz(roll))
    elif order == "XZY":
        x, y, z, w = quaternion_mul_quaternions(qx(yaw), qz(pitch), qy(roll))
    elif order == "YXZ":
        x, y, z, w = quaternion_mul_quaternions(qy(yaw), qx(pitch), qz(roll))
    elif order == "YZX":
        x, y, z, w = quaternion_mul_quaternions(qy(yaw), qz(pitch), qx(roll))
    elif order == "ZXY":
        x, y, z, w = quaternion_mul_quaternions(qz(yaw), qx(pitch), qy(roll))
    else:  # order == "ZYX"
        x, y, z, w = quaternion_mul_quaternions(qz(yaw), qy(pitch), qx(roll))
    axis, w = (x, y, z), max(-1, min(w, 1))
    angle = 2 * math.acos(w)
    num = (1 - w ** 2) ** 0.5
    if num:
        return tuple(map(lambda x1: x1 / num, axis)), angle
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
    ## get function from ``math``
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
    ## Doubles conversion: Quaternion -> Matrix 3x3 -> Euler Angles.
    x, y, z, w = quaternion
    x_2, y_2, z_2, w_2 = x ** 2, y ** 2, z ** 2, w ** 2
    x_y, x_z, x_w = x * y, x * z, x * w
    y_z, y_w = y * z, y * w
    z_w = z * w
    inv = 1 / (x_2 + y_2 + z_2 + w_2)
    ## get function from ``math``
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
    ## Doubles conversion: Axis angle -> Quaternion -> Euler Angles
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
    ## get function from ``math``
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
    ## Doubles conversion: Euler Angles -> Matrix 3x3 -> Euler Angles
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
    #####
    a0_0, a0_1, a0_2 = matrix_3x3[0]
    a1_0, a1_1, a1_2 = matrix_3x3[1]
    a2_0, a2_1, a2_2 = matrix_3x3[2]
    ## get function from ``math``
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


############################## Vector4/Quaternion ##############################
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


def quaternion_mul_quaternions(*quaternions):
    """Return Multiplication between Quaternions (a.k.a. Vector4) as Tuple.

    Note: if ``quaternions`` is empty. Return identity of Quaternion as Tuple.

    Examples:

    >>> quaternion1 = (1, 0.4, 1, 0.6)
    >>> quaternion2 = [0.8, 2, 7, 1]  # work with any Sequence of Number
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
    result = (0, 0, 0, 1)  # quaternion identity (x=0, y=0, z=0, w=1)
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
    x, y, z = [v * sin_angle for v in axis]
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
    qx = lambda angle: (math.sin(angle), 0, 0, math.cos(angle))
    qy = lambda angle: (0, math.sin(angle), 0, math.cos(angle))
    qz = lambda angle: (0, 0, math.sin(angle), math.cos(angle))
    ## TODO add lambda function for multiplication between 3 quaternion directly
    if order == "XYZ":
        return quaternion_mul_quaternions(qx(yaw), qy(pitch), qz(roll))
    elif order == "XZY":
        return quaternion_mul_quaternions(qx(yaw), qz(pitch), qy(roll))
    elif order == "YXZ":
        return quaternion_mul_quaternions(qy(yaw), qx(pitch), qz(roll))
    elif order == "YZX":
        return quaternion_mul_quaternions(qy(yaw), qz(pitch), qx(roll))
    elif order == "ZXY":
        return quaternion_mul_quaternions(qz(yaw), qx(pitch), qy(roll))
    else:  # ZYX
        return quaternion_mul_quaternions(qz(yaw), qy(pitch), qx(roll))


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


#################################### Matrix ####################################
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
        index1, index2 = check_is_index(index)
        if isinstance(index1, int):
            if isinstance(index2, int):
                return any_matrix[index1][index2]
            else:  # second index are slice
                return iter(any_matrix[index1][index2])
        ## first index are slice
        return map(lambda v: v[index2], any_matrix[index1])
    return iter(any_matrix[index])


def _matrix_setitem_from_index(any_matrix, index, new_value):
    """Return a new Matrix after changes from an index (int or slice).
    similar to how NumPy array works. :]

    Examples:

    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> result1 = _matrix_setitem_from_index(m1, 2, 1)
    >>> print(list(result1))
    [[1, 2, 3, 4], [5, 6, 7, 8], [1, 1, 1, 1], [13, 14, 15, 16]]
    >>> result2 = _matrix_setitem_from_index(m1, 2, [100, 10, 140, 300])
    >>> print(list(result2))
    [[1, 2, 3, 4], [5, 6, 7, 8], [100, 10, 140, 300], [13, 14, 15, 16]]
    >>> result3 = _matrix_setitem_from_index(m1, 2, [[80, 10, 40, 30]])
    >>> print(list(result3))
    [[1, 2, 3, 4], [5, 6, 7, 8], [80, 10, 40, 30], [13, 14, 15, 16]]
    >>> result4 = _matrix_setitem_from_index(m1, 2, [[80], [10], [40], [30]])
    >>> print(list(result4))
    [[1, 2, 3, 4], [5, 6, 7, 8], [80, 10, 40, 30], [13, 14, 15, 16]]
    >>>  ############### Slice
    >>> result5 = _matrix_setitem_from_index(m1, slice(None, 2), 1)
    >>> print(list(result5))
    [[1, 1, 1, 1], [1, 1, 1, 1], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> result6 = _matrix_setitem_from_index(m1, slice(None, 2),
    ... [10, 10, 140, 300])
    >>> print(list(result6))
    [[10, 10, 140, 300], [10, 10, 140, 300], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m2 = [[8, 10, 40, 30], [9.1, 10.5, 3.33, 1.9]]
    >>> result7 = _matrix_setitem_from_index(m1, slice(None, 2), m2)
    >>> print(list(result7))
    [[8, 10, 40, 30], [9.1, 10.5, 3.33, 1.9], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m1  # untouch :D
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m2  # untouch :D
    [[8, 10, 40, 30], [9.1, 10.5, 3.33, 1.9]]
    """
    num_rows = len(any_matrix)
    num_columns = len(any_matrix[0])
    ##
    return_matrix = lambda special_case, special_replace: map(lambda r: [
        (special_replace(r, c) if special_case(r) else any_matrix[r][c]) for c in
        range(num_columns)], range(num_rows))
    """return matrix for result.

    Note: ``special_case`` Must be lambda function accept 1 argument:
     ``row`` is from range number rows of matrix Then return bool.

    Note: ``special_result`` Must be lambda function accept 2 argument:
     `row` is from ``range_rows`` and `column` is from ``range_columns``.
     and return Number (float or integer)
    """
    ##
    if isinstance(index, int):
        is_in_case = lambda row: row == index
        if isinstance(new_value, Numbers_Tuple):
            return return_matrix(is_in_case, lambda *args: new_value)
        elif isinstance(new_value, Sequence):
            if is_contain_only(new_value, Numbers_Tuple):  # Vector
                check_is_length_obj(num_columns, new_value)
                return return_matrix(is_in_case,
                                     lambda _, column: new_value[column])
            else:  # Matrix
                length_value = len(new_value)
                columns_value = len(new_value[0])
                is_1_row = (length_value == 1 and columns_value == num_columns)
                is_1_col = (length_value == num_columns and columns_value == 1)
                ##### check
                if not (is_1_row or is_1_col):
                    valid_sizes = "(1x%i) or (%ix1)" % ((num_columns,) * 2)
                    got = "(%ix%i) `%s`" % (length_value, columns_value,
                                            str(new_value))
                    raise ValueError("Expect size of new value be either %s,"
                                     " got: %s" % (valid_sizes, got))
                ##### end check
                if is_1_row:
                    return return_matrix(is_in_case,
                                         lambda _, column: new_value[0][column])
                else:  # 1 column
                    return return_matrix(is_in_case,
                                         lambda _, column: new_value[column][0])
        raise TypeError("Unsupported type %s of `%s` while index `%s`" % (
            type(new_value), new_value, index))
    else:  # index is slice
        range_rows = range(num_rows)[index]
        is_in_case = lambda row: row in range_rows
        if isinstance(new_value, Numbers_Tuple):
            return return_matrix(is_in_case, lambda *args: new_value)
        elif isinstance(new_value, Sequence):
            if is_contain_only(new_value, Numbers_Tuple):  # Vector
                check_is_length_obj(num_columns, new_value)
                return return_matrix(is_in_case,
                                     lambda _, column: new_value[column])
            else:  # Matrix
                check_is_size_matrix((len(range_rows), num_columns), new_value)
                return return_matrix(is_in_case,
                                     lambda row, column: new_value[row][column])
        raise TypeError("Unsupported type %s of `%s` while index `%s`" % (
            type(new_value), new_value, index))


def _matrix_setitem_from_tuple(any_matrix, tuple_index, new_value):
    """Return a new Matrix after changing values from tuple of 2 index
     (int Or/And slices). similar to how NumPy array works. :]

    Examples:

    >>> m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> result1 = _matrix_setitem_from_tuple(m1, (2, 1), 100)
    >>> print(list(result1))
    [[1, 2, 3], [4, 5, 6], [7, 100, 9]]
    >>> result2 = _matrix_setitem_from_tuple(m1, (2, slice(None, 2)), 100)
    >>> print(list(result2))
    [[1, 2, 3], [4, 5, 6], [100, 100, 9]]
    >>> result3 = _matrix_setitem_from_tuple(m1, (2, slice(None, 2)), [-1, 9.4])
    >>> print(list(result3))
    [[1, 2, 3], [4, 5, 6], [-1, 9.4, 9]]
    >>> ########## First Slice
    >>> result4 = _matrix_setitem_from_tuple(m1, (slice(None, 2), 1), -0.5)
    >>> print(list(result4))
    [[1, -0.5, 3], [4, -0.5, 6], [7, 8, 9]]
    >>> result5 = _matrix_setitem_from_tuple(m1, (slice(None, 2), 1), [90, -90])
    >>> print(list(result5))
    [[1, 90, 3], [4, -90, 6], [7, 8, 9]]
    >>> result6 = _matrix_setitem_from_tuple(m1, (slice(None, 2), 1),
    ...                                      [[0.33], [0]])
    >>> print(list(result6))
    [[1, 0.33, 3], [4, 0, 6], [7, 8, 9]]
    >>> result7 = _matrix_setitem_from_tuple(m1,
    ...                                      (slice(None, 2), slice(None, 3)),
    ...                                      -1)
    >>> print(list(result7))
    [[-1, -1, -1], [-1, -1, -1], [7, 8, 9]]
    >>> result8 = _matrix_setitem_from_tuple(m1,
    ...                                      (slice(None, 2), slice(None, 3)),
    ...                                      [-1, -2, -3])
    >>> print(list(result8))
    [[-1, -2, -3], [-1, -2, -3], [7, 8, 9]]
    >>> result9 = _matrix_setitem_from_tuple(m1,
    ...                                      (slice(None, 2), slice(None, 3)),
    ...                                      [[100, 9.3, 53], [8, -6, -1.1]])
    >>> print(list(result9))
    [[100, 9.3, 53], [8, -6, -1.1], [7, 8, 9]]
    >>> m1  # untouch :D
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    """
    num_rows, num_columns = len(any_matrix), len(any_matrix[0])
    ##
    make_matrix = lambda special_case, special_replace: map(lambda r: [
        (any_matrix[r][c] if not special_case(r, c) else special_replace(r, c))
        for c in range(num_columns)], range(num_rows))
    """make matrix for result.

    Note: ``special_case`` Must be lambda function accept 2 arguments:
     ``row`` is from range number rows of matrix and
     ``column`` is from range number columns of matrix,
     Then return bool.

    Note: ``special_result`` Must be lambda function accept 2 argument:
     `row` is from ``range_rows`` and `column` is from ``range_columns``.
     and return Number (float or integer)
    """
    index1, index2 = check_is_index(tuple_index)
    if isinstance(index1, int):
        if isinstance(index2, int):
            is_in_case = lambda row, column: row == index1 and column == index2
            if isinstance(new_value, Numbers_Tuple):
                return make_matrix(is_in_case, lambda *args: new_value)
            raise TypeError("Unsupported type %s of `%s` while index `%s`" % (
                type(new_value), new_value, tuple_index))
        else:  # second index are slice
            range_columns = range(num_columns)[index2]
            is_in_case = lambda row, column: row == index1 and (
                    column in range_columns)
            if isinstance(new_value, Numbers_Tuple):
                return make_matrix(is_in_case, lambda *args: new_value)
            elif isinstance(new_value, Sequence):
                if is_contain_only(new_value, Numbers_Tuple):  # Vector
                    check_is_length_obj(len(range_columns), new_value)
                    return make_matrix(is_in_case, lambda _, column: new_value[
                        range_columns.index(column)])
                else:  # Matrix
                    check_is_size_matrix((1, len(range_columns)), new_value)
                    return make_matrix(is_in_case,
                                       lambda _, column: new_value[0][
                                           range_columns.index(column)])
            raise TypeError("Unsupported type %s of `%s` while index `%s`" % (
                type(new_value), new_value, tuple_index))
    else:  # first index are slice
        range_rows = range(num_rows)[index1]
        if isinstance(index2, int):
            is_in_case = lambda row, column: (row in range_rows) and (
                    column == index2)
            if isinstance(new_value, Numbers_Tuple):
                return make_matrix(is_in_case, lambda *args: new_value)
            elif isinstance(new_value, Sequence):
                if is_contain_only(new_value, Numbers_Tuple):  # Vector
                    check_is_length_obj(len(range_rows), new_value)
                    return make_matrix(is_in_case, lambda row, _: new_value[
                        range_rows.index(row)])
                else:  # Matrix
                    check_is_size_matrix((len(range_rows), 1), new_value)
                    return make_matrix(is_in_case,
                        lambda row, _: new_value[range_rows.index(row)][0])
            raise TypeError("Unsupported type %s of `%s` while index `%s`" % (
                type(new_value), new_value, tuple_index))
        else:  # second index are slice
            range_columns = range(num_columns)[index2]
            is_in_case = lambda row, column: (row in range_rows) and (
                    column in range_columns)
            if isinstance(new_value, Numbers_Tuple):
                return make_matrix(is_in_case, lambda *args: new_value)
            elif isinstance(new_value, Sequence):
                if is_contain_only(new_value, Numbers_Tuple):  # Vector
                    check_is_length_obj(len(range_columns), new_value)
                    return make_matrix(is_in_case, lambda _, column: new_value[
                        range_columns.index(column)])
                else:  # Matrix
                    check_is_size_matrix((len(range_rows), len(range_columns)),
                                         new_value)
                    return make_matrix(is_in_case, lambda row, column:
                    new_value[range_rows.index(row)][
                        range_columns.index(column)])
            raise TypeError("Unsupported type %s of `%s` while index `%s`" % (
                type(new_value), new_value, tuple_index))


def matrix_setitem(any_matrix, index, new_value):
    """Return a new Matrix after changing values from index (integer Or slice)
    tuple of 2 index (integers Or/And slices).
    similar to how NumPy array works. :]

    Examples:

    >>> m1 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> result1 = matrix_setitem(m1, 2, 1)
    >>> print(list(result1))
    [[1, 2, 3, 4], [5, 6, 7, 8], [1, 1, 1, 1], [13, 14, 15, 16]]
    >>> result2 = matrix_setitem(m1, 2, [100, 10, 140, 300])
    >>> print(list(result2))
    [[1, 2, 3, 4], [5, 6, 7, 8], [100, 10, 140, 300], [13, 14, 15, 16]]
    >>> result3 = matrix_setitem(m1, 2, [[80, 10, 40, 30]])
    >>> print(list(result3))
    [[1, 2, 3, 4], [5, 6, 7, 8], [80, 10, 40, 30], [13, 14, 15, 16]]
    >>> result4 = matrix_setitem(m1, 2, [[80], [10], [40], [30]])
    >>> print(list(result4))
    [[1, 2, 3, 4], [5, 6, 7, 8], [80, 10, 40, 30], [13, 14, 15, 16]]
    >>>  ############### Slice
    >>> result5 = matrix_setitem(m1, slice(None, 2), 1)
    >>> print(list(result5))
    [[1, 1, 1, 1], [1, 1, 1, 1], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> result6 = matrix_setitem(m1, slice(None, 2), [10, 10, 140, 300])
    >>> print(list(result6))
    [[10, 10, 140, 300], [10, 10, 140, 300], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m2 = [[8, 10, 40, 30], [9.1, 10.5, 3.33, 1.9]]
    >>> result7 = matrix_setitem(m1, slice(None, 2), m2)
    >>> print(list(result7))
    [[8, 10, 40, 30], [9.1, 10.5, 3.33, 1.9], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m1  # untouch :D
    [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
    >>> m2  # untouch :D
    [[8, 10, 40, 30], [9.1, 10.5, 3.33, 1.9]]
    >>> ##### Tuple Index
    >>> m1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    >>> result1 = matrix_setitem(m1, (2, 1), 100)
    >>> print(list(result1))
    [[1, 2, 3], [4, 5, 6], [7, 100, 9]]
    >>> result2 = matrix_setitem(m1, (2, slice(None, 2)), 100)
    >>> print(list(result2))
    [[1, 2, 3], [4, 5, 6], [100, 100, 9]]
    >>> result3 = matrix_setitem(m1, (2, slice(None, 2)), [-1, 9.4])
    >>> print(list(result3))
    [[1, 2, 3], [4, 5, 6], [-1, 9.4, 9]]
    >>> ########## First Slice
    >>> result4 = matrix_setitem(m1, (slice(None, 2), 1), -0.5)
    >>> print(list(result4))
    [[1, -0.5, 3], [4, -0.5, 6], [7, 8, 9]]
    >>> result5 = matrix_setitem(m1, (slice(None, 2), 1), [90, -90])
    >>> print(list(result5))
    [[1, 90, 3], [4, -90, 6], [7, 8, 9]]
    >>> result6 = matrix_setitem(m1, (slice(None, 2), 1), [[0.33], [0]])
    >>> print(list(result6))
    [[1, 0.33, 3], [4, 0, 6], [7, 8, 9]]
    >>> result7 = matrix_setitem(m1, (slice(None, 2), slice(None, 3)), -1)
    >>> print(list(result7))
    [[-1, -1, -1], [-1, -1, -1], [7, 8, 9]]
    >>> result8 = matrix_setitem(m1, (slice(None, 2), slice(None, 3)),
    ...                          [-1, -2, -3])
    >>> print(list(result8))
    [[-1, -2, -3], [-1, -2, -3], [7, 8, 9]]
    >>> result9 = matrix_setitem(m1, (slice(None, 2), slice(None, 3)),
    ...                          [[100, 9.3, 53], [8, -6, -1.1]])
    >>> print(list(result9))
    [[100, 9.3, 53], [8, -6, -1.1], [7, 8, 9]]
    >>> m1  # untouch :D
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    """
    if isinstance(index, tuple):
        return _matrix_setitem_from_tuple(any_matrix, index, new_value)
    ##
    return _matrix_setitem_from_index(any_matrix, index, new_value)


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
    func_format = lambda vector: "[%s]" % ", ".join(format(x, format_spec)
                                                    for x in vector)
    return "[%s]" % ",\n ".join(func_format(row) for row in any_matrix)


def size_matrix(any_matrix):
    """Return size of any Matrix as Tuple (Rows, Columns).

    Warning: if Matrix is not valid. it will raise ValueError.
    """
    num_column = len(any_matrix[0])
    if any(map(lambda v: num_column != len(v), any_matrix)):
        raise ValueError("Not Valid Matrix.")
    return len(any_matrix), num_column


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
    result = any_matrix[0][0]
    i = 1
    while True:
        try:
            result += any_matrix[i][i]
            i += 1
        except IndexError:
            break
    return result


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
    ## Info: https://rosettacode.org/wiki/Determinant_and_permanent#Python
    range_length = range(check_is_square_matrix(any_matrix))
    result = 0
    for i, sigma in enumerate(permutations(range_length)):
        s = 1
        for j in range_length:
            s *= any_matrix[j][sigma[j]]
        result += pow(-1, i) * s
    return result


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
    ## SubMatrix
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
    ## Determinant
    range_length = range(check_is_square_matrix(sub_matrix))
    det = 0
    for i, sigma in enumerate(permutations(range_length)):
        s = 1
        for j in range_length:
            s *= sub_matrix[j][sigma[j]]
        det += pow(-1, i) * s
    return det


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
    ##### check
    if not (isinstance(row, int) and isinstance(column, int)):
        raise TypeError("Expect Only integers.")
    elif row < 0 or column < 0:
        raise ValueError("Expect Only Positive integers (>=0).")
    ##### end check
    sub_matrix = [[c for j, c in enumerate(r) if j != column]
                  for i, r in enumerate(any_matrix) if i != row]
    range_length = range(check_is_square_matrix(sub_matrix))
    ## Determinant
    det = 0
    for i, sigma, in enumerate(permutations(range_length)):
        s = 1
        for j in range_length:
            s *= sub_matrix[j][sigma[j]]
        det += pow(-1, i) * s
    return pow(-1, row + column) * det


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
    range_length = range(check_is_square_matrix(any_matrix))
    def cofactor(row, column):
        sub_matrix = [[c for j, c in enumerate(r) if j != column] for i, r in
                      enumerate(any_matrix) if i != row]
        range_sub = range(len(sub_matrix))
        ## Determinant
        det = 0
        for i, sigma, in enumerate(permutations(range_sub)):
            s = 1
            for j in range_sub:
                s *= sub_matrix[j][sigma[j]]
            det += pow(-1, i) * s
        return pow(-1, row + column) * det
    return map(lambda r: [cofactor(r, c) for c in range_length], range_length)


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
    return map(lambda i: vector[i:i + num_columns],
               range(0, num_rows * num_columns, num_columns))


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
    ##### check
    if n <= 0 or not isinstance(n, int):
        raise ValueError("Expect a Positive integer (>0), got: %s" % n)
    ##### end check
    range_n = range(n)
    return map(lambda i: [int(i == j) for j in range_n], range_n)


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
    range_length = range(check_is_square_matrix(any_matrix))
    def cofactor(row, column):
        sub_matrix = [[c for j, c in enumerate(r) if j != column] for i, r in
                      enumerate(any_matrix) if i != row]
        range_sub = range(len(sub_matrix))
        ## Determinant
        det = 0
        for i, sigma, in enumerate(permutations(range_sub)):
            s = 1
            for j in range_sub:
                s *= sub_matrix[j][sigma[j]]
            det += pow(-1, i) * s
        return pow(-1, row + column) * det
    return map(lambda r: [cofactor(c, r) for c in range_length], range_length)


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
    num_rows, num_columns = len(any_matrix), len(any_matrix[0])
    return map(lambda c: [any_matrix[r][c] for r in range(num_rows)],
               range(num_columns))


def matrix_inv(any_matrix):
    """Return inverse of any square Matrix NxN (Rows x Columns).

    Warning: if matrix is singular (don't have inverse) that is in case its
    determinant Equal To 0. it will raise ValueError.
    raise IndexError in case Matrix is NOT a Square Matrix NxN.
    """
    range_length = range(check_is_square_matrix(any_matrix))
    ## Determinant
    det = 0
    for i, sigma in enumerate(permutations(range_length)):
        s = 1
        for j in range_length:
            s *= any_matrix[j][sigma[j]]
        det += pow(-1, i) * s
    ##### check
    if det == 0:
        raise ValueError("Matrix is singular (determinant=0) no inverse exist.")
    ##### end check
    return map(lambda row: [(column / det) for column in row],
               matrix_adjugate(any_matrix))


def matrix_clamp_values(any_matrix, min_value, max_value):
    """Return Clamp of Matrix."""
    return map(lambda row: [max(min_value, min(c, max_value)) for c in row],
               any_matrix)


def matrix_clamp_vectors(any_matrix, min_vector, max_vector):
    """Return Clamp of Matrix using Vectors.

    Warning: in case length vectors is Not Equal To number column of Matrix.
    it will raise IndexError.
    """
    length = len(any_matrix[0])
    check_is_length_obj(length, min_vector)
    check_is_length_obj(length, max_vector)
    func_clamp = lambda n, min_n, max_n: max(min_n, min(n, max_n))
    return map(lambda row: list(map(func_clamp, row, min_vector, max_vector)),
               any_matrix)


def matrix_clamp_matrices(any_matrix, min_matrix, max_matrix):
    """Return Clamp of Matrix using Matrices.

    Warning: in case Matrices don't have same size. it will raise IndexError.
    """
    size_mat = (len(any_matrix), len(any_matrix[0]))
    check_is_size_matrix(size_mat, min_matrix)
    check_is_size_matrix(size_mat, max_matrix)
    func_clamp = lambda n, min_n, max_n: max(min_n, min(n, max_n))
    return map(lambda row, min_row, max_row: list(map(func_clamp, row, min_row,
                                                      max_row)),
               any_matrix, min_matrix, max_matrix)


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
        lst_rows = any_matrix[:]
    elif isinstance(rows, slice):
        lst_rows = [r for r in any_matrix if r not in any_matrix[rows]]
    else:
        lst_rows = [r for i, r in enumerate(any_matrix) if i != rows]
    if columns is None:
        return map(lambda row: [c for c in row], lst_rows)
    elif isinstance(columns, slice):
        return map(lambda row: [c for c in row if c not in row[columns]],
                   lst_rows)
    return map(lambda row: [c for i, c in enumerate(row) if i != columns],
               lst_rows)


def matrix_round(any_matrix, ndigits=None):
    """Return Round Matrix."""
    return map(lambda row: [round(c, ndigits=ndigits) for c in row], any_matrix)


def matrix_ceil(any_matrix):
    """Return Ceil of Matrix."""
    return map(lambda row: [math.ceil(c) for c in row], any_matrix)


def matrix_floor(any_matrix):
    """Return Floor of Matrix."""
    return map(lambda row: [math.floor(c) for c in row], any_matrix)


def matrix_trunc(any_matrix):
    """Return Truncates Matrix."""
    return map(lambda row: [math.trunc(c) for c in row], any_matrix)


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
    return map(lambda row: [-column for column in row], any_matrix)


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
    return map(lambda row: [abs(column) for column in row], any_matrix)


def matrix_zero(size):
    """Return Matrix full of 0 of giving size (Row x Columns)."""
    num_row, num_column = size
    return map(lambda _: [0]*num_column, range(num_row))


############### Matrix Simple Operations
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
    func_add = lambda r, c: sum(map(lambda matrix: matrix[r][c], any_matrices))
    return map(
        lambda row: [func_add(row, column) for column in range(num_columns)],
        range(num_rows))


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
    func_add = lambda r, c: sum(map(lambda matrix: matrix[r][c], any_matrices[1:]))
    return map(
        lambda row: [any_matrices[0][row][column] - func_add(row, column)
                     for column in range(num_columns)],
        range(num_rows))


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
    max_length = max(len(matrix1), len(matrix2[0]))
    get_column = lambda index: [row[index] for row in matrix2]
    func_dot_product = lambda v1, v2: sum(map(lambda x1, x2: (x1 * x2), v1, v2))
    return map(
        lambda row: [func_dot_product(matrix1[row], get_column(column)) for
                     column in range(max_length)], range(max_length))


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
    get_column = lambda index: [row[index] for row in any_matrix]
    func_dot_product = lambda v1, v2: sum(map(lambda x1, x2: (x1 * x2), v1, v2))
    return map(lambda column: func_dot_product(any_vector, get_column(column)),
               range(num_columns))


def matrix_mul_value(value, any_matrix):
    """Multiplication between a Number (float or integer) and Matrix.

    Info: https://www.mathsisfun.com/algebra/matrix-multiplying.html

    Examples:

    >>> n1 = 10
    >>> m1 = [[1, 2, 3], [4, 5, 6]]
    >>> print(list(matrix_mul_value(n1, m1)))
    [[10, 20, 30], [40, 50, 60]]
    """
    return map(lambda row: [column * value for column in row], any_matrix)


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


############################# Matrix 2x2
def matrix_2x2_from_scale(scale_v2):
    """Return identity Matrix (2x2) as List with scale."""
    return [[scale_v2[0], 0], [0, scale_v2[1]]]


def matrix_2x2_from_direction_scale(direction_v2, scale):
    """Return scaling Matrix (2x2) as List from direction and scale."""
    x, y = direction_v2
    scale -= 1
    scale_x_y = scale * x * y
    return [[1 + (scale * x * x), scale_x_y], [scale_x_y, 1 + (scale * y * y)]]


############################# Matrix 3x3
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
    ## Info: https://en.wikipedia.org/wiki/Euler_angles#Rotation_matrix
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
    ## Info: https://en.wikipedia.org/wiki/Rotation_matrix#Axis_and_angle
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
    ## Info: https://en.wikipedia.org/wiki/Rotation_matrix#Quaternion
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


############################# Matrix 4x4
def matrix_4x4_look_at(eye, target, up, transpose=False):
    """Return View Matrix (4x4) as List according to OpenGL standards.

    Note: if ``transpose`` is True, Return transpose of OpenGL standards.
    """
    cross_product = lambda v1, v2: [(v1[1] * v2[2]) - (v1[2] * v2[1]),
                                    (v1[2] * v2[0]) - (v1[0] * v2[2]),
                                    (v1[0] * v2[1]) - (v1[1] * v2[0])]
    def normalize(any_vector):
        if any(any_vector):
            magnitude = sum(map(lambda x: x ** 2, any_vector)) ** 0.5
            return [x / magnitude for x in any_vector]
        return any_vector

    forward = normalize([eye[i] - target[i] for i in range(3)])
    side = normalize(cross_product(up, forward))
    up = normalize(cross_product(forward, side))
    ## dot product with eye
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
    ##### check
    if left >= right:
        got = "left=%s, right=%s" % (left, right)
        raise ValueError("Expect `left` be Less Than `right`, got: `%s`" % got)
    if bottom >= top:
        got = "bottom=%s, top=%s" % (bottom, top)
        raise ValueError("Expect `bottom` be Less Than `top`, got: `%s`" % got)
    if near >= far:
        got = "near=%s, far=%s" % (near, far)
        raise ValueError("Expect `near` be Less Than `far`, got: `%s`" % got)
    ##### end check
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
    ##### check
    if left >= right:
        got = "left=%s, right=%s" % (left, right)
        raise ValueError("Expect `left` be Less Than `right`, got: `%s`" % got)
    if bottom >= top:
        got = "bottom=%s, top=%s" % (bottom, top)
        raise ValueError("Expect `bottom` be Less Than `top`, got: `%s`" % got)
    if near >= far:
        got = "near=%s, far=%s" % (near, far)
        raise ValueError("Expect `near` be Less Than `far`, got: `%s`" % got)
    ##### end check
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
    ##### check
    if near >= far:
        got = "near=%s, far=%s" % (near, far)
        raise ValueError("Expect `near` be Less Than `far`, got: `%s`" % got)
    ##### end check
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


############################# Check Collisions 2D ##############################
def is_collision_point_line_2d(point, start_line, end_line):
    """Return True if Point is collided with Line in 2D space.
    Otherwise, Return False.
    """
    ## Info: https://www.jeffreythompson.org/collision-detection/line-point
    ## Side Note: here not using another value for checking if point near line.
    func_distance_sq = lambda x1, x2: (x1 - x2) ** 2
    d1 = sum(map(func_distance_sq, point, start_line)) ** 0.5
    d2 = sum(map(func_distance_sq, point, end_line)) ** 0.5
    return d1 + d2 == sum(map(func_distance_sq, start_line, end_line)) ** 0.5


def is_collision_line_line_2d(start_line1, end_line1, start_line2, end_line2):
    """Return True if Line1 is collided with Line2 in 2D space.
    Otherwise, Return False.
    """
    ## Info: https://www.jeffreythompson.org/collision-detection/line-line
    get_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
    line_v1 = [end_line1[i] - start_line1[i] for i in range(2)]
    line_v2 = [end_line2[i] - start_line2[i] for i in range(2)]
    line_v3 = [start_line2[i] - start_line1[i] for i in range(2)]
    c = get_cross_product(line_v1, line_v2)
    a = get_cross_product(line_v3, line_v2)
    b = get_cross_product(line_v3, line_v1)
    if c >= 0:  # avoid division using math :D
        return (0 <= a <= c) and (0 <= b <= c)
    return (0 >= a >= c) and (0 >= b >= c)


def is_collision_point_circle_2d(point, circle_center, radius):
    """Return True if Point is collided with Circle in 2D space.
    Otherwise, Return False.
    """
    ## Info: https://www.jeffreythompson.org/collision-detection/point-circle
    func_distance_sq = lambda x1, x2: (x1 - x2) ** 2
    return sum(map(func_distance_sq, point, circle_center)) <= radius ** 2


def is_collision_line_circle_2d(start_line, end_line, circle_center, radius):
    """Return True if Line is collided with Circle in 2D space.
    Otherwise, Return False.
    """
    ## Info: https://www.jeffreythompson.org/collision-detection/line-circle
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
    ## Info: https://www.jeffreythompson.org/collision-detection/circle-circle
    func_dist_sq = lambda x1, x2: (x1 - x2) ** 2
    radius_sq = (radius1 + radius2) ** 2
    return sum(map(func_dist_sq, circle_center1, circle_center2)) <= radius_sq


def is_collision_point_rect_2d(point, rect_topleft, rect_width, rect_height):
    """Return True if Point is collided with Rectangle in 2D space.
    Otherwise, Return False.
    """
    ## Info: https://www.jeffreythompson.org/collision-detection/point-rect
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
    ## First check if any point of line in rectangle
    if (left_side <= start_line[0] <= right_side and up_side <= start_line[
        1] <= down_side):
        return True
    if (left_side <= end_line[0] <= right_side and up_side <= end_line[
        1] <= down_side):
        return True
    ## Now check if any lines collide
    rect_topright, rect_bottomleft, rect_bottomright = [
        (rect_topleft[0] + rect_width, rect_topleft[1]),
        (rect_topleft[0], rect_topleft[1] + rect_height),
        (rect_topleft[0] + rect_width, rect_topleft[1] + rect_height)]
    for start_line2, end_line2 in [(rect_topleft, rect_topright),
                                   (rect_topright, rect_bottomright),
                                   (rect_bottomright, rect_bottomleft),
                                   (rect_bottomleft, rect_topleft)]:
        get_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
        line_v1 = [end_line[i] - start_line[i] for i in range(2)]
        line_v2 = [end_line2[i] - start_line2[i] for i in range(2)]
        line_v3 = [start_line2[i] - start_line[i] for i in range(2)]
        c = get_cross_product(line_v1, line_v2)
        a = get_cross_product(line_v3, line_v2)
        b = get_cross_product(line_v3, line_v1)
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
    ## Info: https://www.jeffreythompson.org/collision-detection/circle-rect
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
    ## Info: https://www.jeffreythompson.org/collision-detection/rect-rect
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
    ## Info: https://www.jeffreythompson.org/collision-detection/tri-point
    point_v1 = [p1_triangle[i] - point[i] for i in range(2)]
    point_v2 = [p2_triangle[i] - point[i] for i in range(2)]
    point_v3 = [p3_triangle[i] - point[i] for i in range(2)]
    get_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
    area1 = get_cross_product(point_v1, point_v2)
    area2 = get_cross_product(point_v2, point_v3)
    area3 = get_cross_product(point_v3, point_v1)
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
    ## check if any point of triangle is in other side of line
    get_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
    s1 = get_cross_product(point_v1, line_v)
    s2 = get_cross_product(point_v2, line_v)
    s3 = get_cross_product(point_v3, line_v)
    ## see which point of triangle is in other direction of line
    # to skip check if all point of triangle are in one side of line
    # because it's impossible triangle to collide with line in this case
    if (s1 > 0 and s2 > 0 and s3 > 0) or (s1 < 0 and s2 < 0 and s3 < 0):
        return False
    ## check one point of line if it's inside of triangle
    area1 = get_cross_product(point_v1, point_v2)
    area2 = get_cross_product(point_v2, point_v3)
    area3 = get_cross_product(point_v3, point_v1)
    if ((area1 <= 0 and area2 <= 0 and area3 <= 0) or (
            area1 >= 0 and area2 >= 0 and area3 >= 0)):
        return True
    ## Now check if lines collide (we only need check 2 line of triangle)
    # base on which point of triangle is in other side of line
    # because it's impossible for line collide with all 3 line of triangle
    if ((s1 <= 0 <= s2 and s3 >= 0) or (
            s1 >= 0 >= s2 and s3 <= 0)):  # p1_triangle
        t1_v = [p2_triangle[i] - p1_triangle[i] for i in range(2)]
        a1 = get_cross_product(point_v1, t1_v)
        t2_v = [p3_triangle[i] - p1_triangle[i] for i in range(2)]
        a2 = get_cross_product(point_v1, t2_v)
        b = s1
    elif ((s1 >= 0 >= s2 and s3 >= 0) or (
            s1 <= 0 <= s2 and s3 <= 0)):  # p2_triangle
        t1_v = [p1_triangle[i] - p2_triangle[i] for i in range(2)]
        a1 = get_cross_product(point_v2, t1_v)
        t2_v = [p3_triangle[i] - p2_triangle[i] for i in range(2)]
        a2 = get_cross_product(point_v2, t2_v)
        b = s2
    else:  # p3_triangle
        t1_v = [p1_triangle[i] - p3_triangle[i] for i in range(2)]
        a1 = get_cross_product(point_v3, t1_v)
        t2_v = [p2_triangle[i] - p3_triangle[i] for i in range(2)]
        a2 = get_cross_product(point_v3, t2_v)
        b = s3
    ## First line of triangle
    c1 = get_cross_product(line_v, t1_v)
    if c1 >= 0:  # avoid division
        is_collide1 = (0 <= a1 <= c1) and (0 <= b <= c1)
    else:
        is_collide1 = (0 >= a1 >= c1) and (0 >= b >= c1)
    ## Second line of triangle
    c2 = get_cross_product(line_v, t2_v)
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
    get_cross_product = lambda v1, v2: (v1[0] * v2[1]) - (v1[1] * v2[0])
    area1 = get_cross_product(point_v1, point_v2)
    area2 = get_cross_product(point_v2, point_v3)
    area3 = get_cross_product(point_v3, point_v1)
    ## First check if circle inside triangle
    if area1 <= 0 and area2 <= 0 and area3 <= 0:
        return True
    ## check if circle collide with any line of triangle
    lines_of_triangle = [(p1_triangle, p2_triangle), (p2_triangle, p3_triangle),
                         (p3_triangle, p1_triangle)]
    for start_line, end_line in lines_of_triangle:
        line_v = [end_line[i] - start_line[i] for i in range(2)]
        magnitude_sq = sum(map(lambda x: x ** 2, line_v))
        if magnitude_sq:
            point_v = [circle_center[i] - start_line[i] for i in range(2)]
            func_mul = lambda x1, x2: x1 * x2
            t = sum(map(func_mul, line_v, point_v)) / magnitude_sq
            t = max(0, min(1, t))
            closest_point = [start_line[i] + (t * line_v[i]) for i in range(2)]
        else:  # it's point not line
            closest_point = start_line
        func_distance_sq = lambda x1, x2: (x1 - x2) ** 2
        distance_sq = sum(map(func_distance_sq, circle_center, closest_point))
        if distance_sq <= radius ** 2:
            return True
    return False
