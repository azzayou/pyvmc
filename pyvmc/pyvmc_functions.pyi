#!/usr/bin/env python3


#--- Import Python Library
from collections.abc import Sequence, Iterable, Iterator, Sized, Callable
from typing import (Any, Optional, Literal, Union, Final, TypeVar, Type,
                    SupportsFloat, SupportsIndex, SupportsInt,
                    Tuple, List, Dict, Protocol, Generic, overload, final)
from types import FunctionType, ModuleType

# Info: Imported in `.py` file
Sequence = Sequence
Iterable = Iterable
collections_module: ModuleType
builtins_module: ModuleType
#----------------------------- TypeAlias
_Numbers = Union[SupportsFloat, SupportsInt, SupportsIndex]
_Int = Union[SupportsIndex, SupportsInt]
_Float = Union[SupportsIndex, SupportsFloat]
_AnyIndex = Union[slice, SupportsIndex]
_AnyOrSequence = Union[Any, Sequence[Any]]
_2Int = Union[Sequence[int], Tuple[int, int]]
_Tuple2Index = Tuple[_AnyIndex, _AnyIndex]
_EulerAnglesOrders = Literal[
    "XYZ", "XYz", "XZY", "XZy", "XyZ", "Xyz", "XzY", "Xzy",
    "YXZ", "YXz", "YZX", "YZx", "YxZ", "Yxz", "YzX", "Yzx",
    "ZXY", "ZXy", "ZYX", "ZYx", "ZxY", "Zxy", "ZyX", "Zyx",
    "xYZ", "xYz", "xZY", "xZy", "xyZ", "xyz", "xzY", "xzy",
    "yXZ", "yXz", "yZX", "yZx", "yxZ", "yxz", "yzX", "yzx",
    "zXY", "zXy", "zYX", "zYx", "zxY", "zxy", "zyX", "zyx"]
_EulerAnglesOrdersUpper = Literal["XYZ", "XZY", "YXZ", "YZX", "ZXY", "ZYX"]

_IterableNumbers = Iterable[_Numbers]
_IteratorNumbers = Iterator[_Numbers]
_Tuple2Numbers = Tuple[_Numbers, _Numbers]
_Tuple3Numbers = Tuple[_Numbers, _Numbers, _Numbers]
_Tuple4Numbers = Tuple[_Numbers, _Numbers, _Numbers, _Numbers]

_AnyVector = Sequence[_Numbers]
_AnyVector2 = Union[_Tuple2Numbers, _AnyVector]
_AnyVector3 = Union[_Tuple3Numbers, _AnyVector]
_AnyVector4 = Union[_Tuple4Numbers, _AnyVector]

_AxisAngle = Tuple[_Tuple3Numbers, _Numbers]

_IterableIterableNumbers = Iterable[Iterable[_Numbers]]
_IteratorListNumbers = Iterator[List[_Numbers]]
_ListOfListNumbers = List[List[_Numbers]]

_AnyMatrix = Sequence[Sequence[_Numbers]]
# _AnyMatrix_2x2 = Union[_AnyMatrix, Sequence[_Tuple2Numbers]]  # not used
_AnyMatrix_3x3 = Union[_AnyMatrix, Sequence[_Tuple3Numbers]]
_AnyMatrix_4x4 = Union[_AnyMatrix, Sequence[_Tuple4Numbers]]

#--------------------------------- GenericType ---------------------------------
_T = TypeVar("_T")
_T1 = TypeVar("_T1")
_T2 = TypeVar("_T2")
_T3 = TypeVar("_T3")
_S = TypeVar("_S")
_T_co = TypeVar("_T_co", covariant=True)
_T_contra = TypeVar("_T_contra", contravariant=True)

class _SupportsAdd(Protocol[_T_contra, _T_co]):
    def __add__(self, other: _T_contra, /) -> _T_co: ...


class _SupportsSub(Protocol[_T_contra, _T_co]):
    def __sub__(self, other: _T_contra, /) -> _T_co: ...


class _SupportsMul(Protocol[_T_contra, _T_co]):
    def __mul__(self, other: _T_contra, /) -> _T_co: ...


class _SupportsLT(Protocol[_T_contra]):
    def __lt__(self, other: _T_contra, /) -> bool: ...


class _SupportsLE(Protocol[_T_contra]):
    def __le__(self, other: _T_contra, /) -> bool: ...


class _SupportsGT(Protocol[_T_contra]):
    def __gt__(self, other: _T_contra, /) -> bool: ...


class _SupportsGE(Protocol[_T_contra]):
    def __ge__(self, other: _T_contra, /) -> bool: ...


class _SupportsComparison(Protocol[_T_contra]):
    # __eq__ and __ne__ defined in object class
    def __lt__(self, other: _T_contra, /) -> bool: ...
    def __le__(self, other: _T_contra, /) -> bool: ...
    def __gt__(self, other: _T_contra, /) -> bool: ...
    def __ge__(self, other: _T_contra, /) -> bool: ...


_Addable_T = TypeVar("_Addable_T", bound=_SupportsAdd)
_Subtractable_T = TypeVar("_Subtractable_T", bound=_SupportsSub)
_Multiplicable_T = TypeVar("_Multiplicable_T", bound=_SupportsMul)

_ComparableLT_T = TypeVar("_ComparableLT_T", bound=_SupportsComparison)
_ComparableLE_T = TypeVar("_ComparableLE_T", bound=_SupportsComparison)
_ComparableGT_T = TypeVar("_ComparableGT_T", bound=_SupportsComparison)
_ComparableGE_T = TypeVar("_ComparableGE_T", bound=_SupportsComparison)
_Comparable_T = TypeVar("_Comparable_T", bound=_SupportsComparison)
_SequenceComparable_T = TypeVar("_SequenceComparable_T",
                                bound=Sequence[_SupportsComparison])

#-------------------------------------------------------------------------------
Numbers_Tuple: Final[Tuple[Type[float], Type[int]]]
AnyIndex_Tuple: Final[Tuple[Type[int], Type[slice]]]
EulerAnglesOrders: Final[List[_EulerAnglesOrdersUpper]]

e: Final[float]
pi: Final[float]
tau: Final[float]
epsilon: Final[float]
inf: Final[float]
nan: Final[float]

# Info: `EM` / `em` stand for ``Error Message``
EM_UNSUPPORTED_EULER_ORDER: Final[str]
EM_NOT_TUPLE_INDEX: Final[str]
EM_WRONG_SIZE_MATRIX: Final[str]
EM_WRONG_LENGTH_OBJ: Final[str]
EM_NOT_SQUARE_MATRIX: Final[str]
EM_NOT_SAME_LENGTH: Final[str]
EM_ZERO_DIVISION: Final[str]
EM_ZERO_MOD: Final[str]
# EM_ZERO_POW_ZERO: Final[str]  # not used


#------------------------------ Check Functions --------------------------------
def check_is_order_euler_supported(order: str) -> str: ...


def check_is_tuple_index(index: Tuple) -> _Tuple2Index: ...


def check_is_size_matrix(expected_size: _2Int, any_matrix: _AnyMatrix
                         ) -> Tuple[int, int]: ...


def check_is_length_obj(expected_length: int, sized_obj: Sized,
                        *sized_objects: Sized) -> int: ...


def check_is_square_matrix(any_matrix: _AnyMatrix) -> int: ...


#--------------------------- Backwork Compatibility ----------------------------
def _builtin_backward_compatibility(type_or_class: Type) -> Type: ...


class zip(object, Generic[_T_co]):
    _NOT_BUILTIN: Final[object]

    @overload
    def __new__(cls, *, strict: bool = False) -> zip: ...
    @overload
    def __new__(cls, iterable: Iterable[_T], /, *, strict: bool = False
                ) -> zip[Tuple[_T]]: ...
    @overload
    def __new__(cls, iter1: Iterable[_T1], iter2: Iterable[_T2], /, *,
                strict: bool = False) -> zip[Tuple[_T1, _T2]]: ...
    @overload
    def __new__(cls, iter1: Iterable[_T1], iter2: Iterable[_T2],
                iter3: Iterable[_T3], /, *, strict: bool = False
                ) -> zip[Tuple[_T1, _T2, _T3]]: ...
    @overload
    def __new__(cls, *iterables: Iterable[Any], strict: bool = False
                ) -> zip[Tuple[Any, ...]]: ...

    def __iter__(self) -> Iterator[Tuple[_T_co]]: ...
    def __next__(self) -> Tuple[_T_co]: ...


class map(object, Generic[_S]):
    _NOT_BUILTIN: Final[object]

    @overload
    def __new__(cls, func: Callable[[_T], _S], iterable: Iterable[_T], /, *,
                strict: bool = False) -> map[_S]: ...
    @overload
    def __new__(cls, func: Callable[[_T1, _T2], _S], iter1: Iterable[_T1],
                iter2: Iterable[_T2], /, *, strict: bool = False
                ) -> map[_S]: ...
    @overload
    def __new__(cls, func: Callable[[_T1, _T2, _T3], _S], iter1: Iterable[_T1],
                iter2: Iterable[_T2], iter3: Iterable[_T3], /, *,
                strict: bool = False) -> map[_S]: ...
    @overload
    def __new__(cls, func: Callable[..., _S], *iterables: Iterable[Any],
                strict: bool = False) -> map[_S]: ...

    def __iter__(self) -> Iterator[_S]: ...
    def __next__(self) -> _S: ...


class enumerate(object, Generic[_T]):
    _NOT_BUILTIN: Final[object]

    def __new__(cls, iterable: Iterable[_T], start: int = 0
                ) -> enumerate[Tuple[int, _T]]: ...

    def __iter__(self) -> Iterator[Tuple[int, _T]]: ...
    def __next__(self) -> Tuple[int, _T]: ...


@final
class range(Sequence[int]):  # this subclass Only of object in `.py` file.
    _NOT_BUILTIN: Final[object]

    @overload
    def __new__(cls, stop: int) -> range: ...
    @overload
    def __new__(cls, start: int, stop: int) -> range: ...
    @overload
    def __new__(cls, start: int, stop: int, step: int = 1) -> range: ...

    @property
    def start(self) -> int: ...
    @property
    def stop(self) -> int: ...
    @property
    def step(self) -> int: ...

    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

    @overload
    def __getitem__(self, key: int) -> int: ...
    @overload
    def __getitem__(self, key: slice) -> range: ...

    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[int]: ...
    def __reversed__(self) -> Iterator[int]: ...
    def __contains__(self, value: object) -> bool: ...

    def index(self, value: object, start: int = 0, stop: Optional[int] = None
              ) -> int: ...

    def count(self, value: object) -> Literal[0, 1]: ...



@final
class sentinel(object):
    _NOT_BUILTIN: Final[object]
    __name__: str

    def __new__(cls, name: str, /, *, repr: Optional[str] = None
                ) -> sentinel: ...

    def __str__(self) -> str: ...
    def __repr__(self) -> str: ...

    def __copy__(self) -> sentinel: ...
    def __deepcopy__(self, memo: Optional[Dict[int, Any]] = None
                     ) -> sentinel: ...


def _math_backward_compatibility(func: FunctionType) -> FunctionType: ...


def isclose(a: _Numbers, b: _Numbers,
    rel_tol: _Numbers = 1e-09, abs_tol: _Numbers = 0.0) -> bool: ...


def cbrt(x: _Numbers) -> _Numbers: ...


def exp2(x: _Numbers) -> _Numbers: ...


def isfinite(x: _Numbers) -> bool: ...


def ulp(x: _Numbers) -> _Numbers: ...


def dist(p: _IterableNumbers, q: _IterableNumbers) -> _Numbers: ...


def comb(n: _Int, k: _Int) -> int: ...


def gcd(*integers: _Int) -> int: ...


def isqrt(n: _Int) -> int: ...


def lcm(*integers: _Int) -> int: ...


def perm(n: _Int, k: Optional[_Int] = None) -> int: ...


def signbit(x: _Numbers) -> bool: ...


def prod(iterable: Iterable[_Multiplicable_T], /, start: _Numbers = 1
         ) -> _Multiplicable_T: ...


def sumprod(p: _IterableNumbers, q: _IterableNumbers) -> _Numbers: ...


def erf(x: _Numbers) -> _Numbers: ...


def erfc(x: _Numbers) -> _Numbers: ...


def gamma(x: _Numbers) -> _Numbers: ...


def lgamma(x: _Numbers) -> _Numbers: ...


#----------------------------- Important Function ------------------------------
def supported_euler_orders() -> List[_EulerAnglesOrdersUpper]: ...


def xor(a: object, b: object) -> bool: ...


def degrees(x: _Multiplicable_T) -> _Multiplicable_T: ...


def radians(x: _Multiplicable_T) -> _Multiplicable_T: ...


def clamp(value: _Comparable_T, max_value: _Comparable_T,
          min_value: _Comparable_T) -> _Comparable_T: ...


def lerp(a: _Numbers, b: _Numbers, factor: _Numbers) -> _Numbers: ...


def inv_lerp(a: _Numbers, b: _Numbers, factor: _Numbers) -> _Numbers: ...


def remap(value: _Numbers, from_range: _AnyVector2, to_range: _AnyVector2
          ) -> _Numbers: ...


def permutations(iterable: Iterable[_T],
                 algorithm: Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10] = 2
                 ) -> Iterable[List[_T]]: ...


def int_from_str(str_or_bytes: Union[str, bytes], base: int,
                 default_int_max_str: int = 1000) -> int: ...


int_from_bytes = int_from_str  # :D


#------------------------------ Check Functions --------------------------------
def is_same_sign(a: _Comparable_T, b: _Comparable_T, *c: _Comparable_T
                 ) -> bool: ...


def is_sequence(obj: object) -> bool: ...


def is_has_only(iterable: Iterable[Any], expect_value: Any, use_is: bool = False
                ) -> bool: ...


def is_contain_only(iterable: Iterable[object],
                    expect_types: Union[type, Tuple],
                    use_issubclass: bool = False) -> bool: ...


def is_number(obj: object, not_nan: bool = False, not_inf: bool = False
              ) -> bool: ...


def is_all_numbers(iterable: Iterable[object],
                   not_nan: bool = False, not_inf: bool = False) -> bool: ...


def is_all_same_length(iterable: Iterable[Sized],
                       specific_length: Optional[int] = None) -> bool: ...


def is_vector(obj: Any, specific_length: Optional[int] = None) -> bool: ...


def is_matrix(obj: Any, specific_rows: Optional[int] = None,
              specific_columns: Optional[int] = None) -> bool: ...


#------------------------------ Vector Functions -------------------------------
def vector_add_vectors(any_vector: _AnyVector, *more_vectors: _AnyVector
                       ) -> _IteratorNumbers: ...


def vector_add_values(any_vector: _IterableNumbers,
                      values: Union[_Numbers, _IterableNumbers]
                      ) -> _IteratorNumbers: ...


def vector_sub_vectors(any_vector: _AnyVector, *more_vectors: _AnyVector
                       ) -> _IteratorNumbers: ...


def vector_sub_values(any_vector: _IterableNumbers,
                      values: Union[_Numbers, _IterableNumbers],
                      reverse: bool = False) -> _IteratorNumbers: ...


def vector_mul_vectors(any_vector: _AnyVector, *more_vectors: _AnyVector
                       ) -> _IteratorNumbers: ...


def vector_mul_values(any_vector: _IterableNumbers,
                      values: Union[_Numbers, _IterableNumbers]
                      ) -> _IteratorNumbers: ...


def vector_truediv_vector(v1: _AnyVector, v2: _AnyVector
                          ) -> _IteratorNumbers: ...


def vector_truediv_value(any_vector: _AnyVector, value: _Numbers,
                         reverse: bool = False) -> _IteratorNumbers: ...


def vector_floordiv_vector(v1: _AnyVector, v2: _AnyVector
                           ) -> _IteratorNumbers: ...


def vector_floordiv_value(any_vector: _AnyVector, value: _Numbers,
                          reverse: bool = False) -> _IteratorNumbers: ...


def vector_mod_vector(v1: _AnyVector, v2: _AnyVector) -> _IteratorNumbers: ...


def vector_mod_value(any_vector: _AnyVector, value: _Numbers,
                     reverse: bool = False) -> _IteratorNumbers: ...


def vector_pow_vector(v1: _AnyVector, v2: _AnyVector, mod: Optional[int] = None
                      ) -> _IteratorNumbers: ...


def vector_pow_value(any_vector: _IterableNumbers, value: _Numbers,
                     mod: Optional[int] = None, reverse: bool = False
                     ) -> _IteratorNumbers: ...


def vector_divmod_vector(v1: _AnyVector, v2: _AnyVector
                         ) -> Iterable[_Tuple2Numbers]: ...


def vector_divmod_value(any_vector: _AnyVector, value: _Numbers,
                        reverse: bool = False) -> Iterable[_Tuple2Numbers]: ...


#---------------- Compassion With Vector
def is_vector_lt_vector(a: Iterable[_ComparableLT_T],
                        b: Iterable[_ComparableLT_T]) -> bool: ...


def is_vector_le_vector(a: Iterable[_ComparableLE_T],
                        b: Iterable[_ComparableLE_T]) -> bool: ...


def is_vector_eq_vector(a: Iterable[object], b: Iterable[object]) -> bool: ...


def is_vector_ne_vector(a: Iterable[object], b: Iterable[object]) -> bool: ...


def is_vector_gt_vector(a: Iterable[_ComparableGT_T],
                        b: Iterable[_ComparableGT_T]) -> bool: ...


def is_vector_ge_vector(a: Iterable[_ComparableGE_T],
                        b: Iterable[_ComparableGE_T]) -> bool: ...


#----------------- Compassion With Value
def is_vector_lt_value(any_vector: Iterable[_ComparableLT_T],
                       value: _ComparableLT_T) -> bool: ...


def is_vector_le_value(any_vector: Iterable[_ComparableLE_T],
                       value: _ComparableLE_T) -> bool: ...


def is_vector_eq_value(any_vector: Iterable[object], value: object) -> bool: ...


def is_vector_ne_value(any_vector: Iterable[object], value: object) -> bool: ...


def is_vector_gt_value(any_vector: Iterable[_ComparableGT_T],
                       value: _ComparableGT_T) -> bool: ...


def is_vector_ge_value(any_vector: Iterable[_ComparableGE_T],
                       value: _ComparableGE_T) -> bool: ...


#------------------ Compassion With Zero
def is_vector_negative_not_zero(any_vector: Iterable[_ComparableLT_T]
                                ) -> bool: ...


def is_vector_negative(any_vector: Iterable[_ComparableLE_T]) -> bool: ...


def is_vector_eq_zero(any_vector: Iterable[object]) -> bool: ...


def is_vector_ne_zero(any_vector: Iterable[object]) -> bool: ...


def is_vector_positive_not_zero(any_vector: Iterable[_ComparableGT_T]
                                ) -> bool: ...


def is_vector_positive(any_vector: Iterable[_ComparableGE_T]) -> bool: ...


#-------------------- Compassion isclose
def is_vector_close_vector(v1: _IterableNumbers, v2: _IterableNumbers,
                           rel_tol: _Numbers = 1e-09, abs_tol: _Numbers = 0.0
                           ) -> bool: ...


def is_vector_close_value(any_vector: _IterableNumbers, value: _Numbers,
                          rel_tol: _Numbers = 1e-09, abs_tol: _Numbers = 0.0
                          ) -> bool: ...


def is_vector_close_zero(any_vector: _IterableNumbers,
                         abs_tol: _Numbers = epsilon) -> bool: ...


#---------------------------- Nan or Inf
def is_vector_nan_or_inf(any_vector: _IterableNumbers, is_any: bool = False
                         ) -> bool: ...


is_vector_inf_or_nan = is_vector_nan_or_inf  # :D


def is_vector_nan(any_vector: _IterableNumbers, is_any: bool = False
                  ) -> bool: ...


def is_vector_inf(any_vector: _IterableNumbers, is_any: bool = False
                  ) -> bool: ...


#----------------------- Math Operations
def dot_product_vectors(any_vector: _IterableNumbers,
                        *more_vectors: _IterableNumbers) -> _Numbers: ...


def distance_vectors_sq(from_v1: _AnyVector, to_v2: _AnyVector) -> _Numbers: ...


def distance_vectors(from_v1: _AnyVector, to_v2: _AnyVector) -> _Numbers: ...


def magnitude_vector_sq(any_vector: _IterableNumbers) -> _Numbers: ...


def magnitude_vector(any_vector: _IterableNumbers) -> _Numbers: ...


def angle_vectors(v: _AnyVector, u: _AnyVector) -> _Numbers: ...


def vector_normalize(any_vector: _AnyVector) -> _IteratorNumbers: ...


def is_vector_normalized(any_vector: _IterableNumbers) -> bool: ...


def vector_direction(from_v1: _AnyVector, to_v2: _AnyVector
                     ) -> _IteratorNumbers: ...


def vector_reflect_vector(any_vector: _AnyVector, normal_vector: _AnyVector
                          ) -> _IteratorNumbers: ...


def vector_midpoint(v1: _AnyVector, v2: _AnyVector) -> _IteratorNumbers: ...


def vector_clamp_values(any_vector: _IterableNumbers,
                        min_value: _Comparable_T, max_value: _Comparable_T
                        ) -> _IteratorNumbers: ...


def vector_clamp_vectors(any_vector: _AnyVector,
                         min_vector: _SequenceComparable_T,
                         max_vector: _SequenceComparable_T
                         ) -> _IteratorNumbers: ...


def vector_round(any_vector: _IterableNumbers, ndigits: Optional[int] = None
                 ) -> _IteratorNumbers: ...


def vector_ceil(any_vector: _IterableNumbers) -> _IteratorNumbers: ...


def vector_floor(any_vector: _IterableNumbers) -> _IteratorNumbers: ...


def vector_trunc(any_vector: _IterableNumbers) -> _IteratorNumbers: ...


def vector_negative(any_vector: _IterableNumbers) -> _IteratorNumbers: ...


def vector_abs(any_vector: _IterableNumbers) -> _IteratorNumbers: ...


def vector_zero(n: int) -> Iterable[Literal[0]]: ...


def vector_from_matrix(any_matrix: Iterable[Iterable[_Numbers]]
                       ) -> _IteratorNumbers: ...


def string_format_vector(any_vector: _IterableNumbers, format_spec: str
                         ) -> str: ...


#----------------------------- Vector2 Functions -------------------------------
pass  # placeholder

#----------------------------- Vector3 Functions -------------------------------
def vector3_cross_product_vector(v: _AnyVector, u: _AnyVector
                                 ) -> _Tuple3Numbers: ...


def axis_angle_from_quaternion(quaternion: _AnyVector4) -> _AxisAngle: ...


def axis_angle_from_matrix_3x3(any_matrix_3x3: _AnyMatrix_3x3) -> _AxisAngle:...


def axis_angle_from_euler(yaw: _Numbers, pitch: _Numbers, roll: _Numbers,
                          order: _EulerAnglesOrders) -> _AxisAngle: ...


def euler_from_matrix_3x3(any_matrix_3x3: _AnyMatrix_3x3,
                          order: _EulerAnglesOrders) -> _Tuple3Numbers: ...


def euler_from_quaternion(quaternion: _AnyVector4, order: _EulerAnglesOrders
                          ) -> _Tuple3Numbers: ...


def euler_from_axis_angle(axis: _AnyVector3, angle: _Numbers,
                          order: _EulerAnglesOrders) -> _Tuple3Numbers: ...


def euler_from_euler(yaw: _Numbers, pitch: _Numbers, roll: _Numbers,
                     input_order: _EulerAnglesOrders,
                     output_order: _EulerAnglesOrders) -> _Tuple3Numbers: ...


#----------------------------- Vector4 Functions -------------------------------
def quaternion_identity() -> Tuple[
    Literal[0], Literal[0], Literal[0], Literal[1]]: ...


def quaternion_multiply(q1: _AnyVector4, q2: _AnyVector4) -> _Tuple4Numbers: ...


def quaternion_mul_quaternions(*quaternions: _AnyVector4,
                               start: _AnyVector4 = (0, 0, 0, 1)
                               ) -> _Tuple4Numbers: ...


def quaternion_opposite(quaternion: _AnyVector4) -> _Tuple4Numbers: ...


def quaternion_from_axis_angle(axis: _AnyVector3,
                               angle: _Numbers) -> _Tuple4Numbers: ...


def quaternion_from_euler(yaw: _Numbers, pitch: _Numbers, roll: _Numbers,
                          order: _EulerAnglesOrders) -> _Tuple4Numbers: ...


def quaternion_from_matrix_3x3(any_matrix_3x3: _AnyMatrix_3x3
                               ) -> _Tuple4Numbers: ...


#------------------------------ Matrix Functions -------------------------------
@overload
def matrix_getitem(any_matrix: _AnyMatrix,
                   index: Union[slice, Tuple[slice, slice]]
                   ) -> _IteratorListNumbers: ...
@overload
def matrix_getitem(any_matrix: _AnyMatrix,
                   index: Union[int, Tuple[int, slice], Tuple[slice, int]]
                   ) -> _IteratorNumbers: ...
@overload
def matrix_getitem(any_matrix: _AnyMatrix, index: Tuple[int, int]
                   ) -> _Numbers: ...


def matrix_setitem(
    any_matrix: _AnyMatrix, index: Union[int, slice, _Tuple2Index],
    new_value: Union[_Numbers, _AnyVector, _AnyMatrix]) -> None: ...


def string_matrix(str_matrix: str) -> str: ...


def string_format_matrix(any_matrix: _IterableIterableNumbers, format_spec: str
                         ) -> str: ...


def size_matrix(any_matrix: Sequence[Sized]) -> Tuple[int, int]: ...


#-------------- Matrix Simple Operations
def matrix_add_matrices(*any_matrices: _AnyMatrix) -> _IteratorListNumbers: ...


def matrix_sub_matrices(*any_matrices: _AnyMatrix) -> _IteratorListNumbers: ...


def matrix_mul_matrix(matrix1: _AnyMatrix, matrix2: _AnyMatrix
                      ) -> _IteratorListNumbers: ...


def matrix_mul_vector(any_vector: _AnyVector, any_matrix: _AnyMatrix
                      ) -> _IterableNumbers: ...


def matrix_mul_value(value: _Numbers, any_matrix: _AnyMatrix
                     ) -> _IteratorListNumbers: ...


def matrix_truediv_matrix(any_matrix1: _AnyMatrix, any_matrix2: _AnyMatrix
                          ) -> _IteratorListNumbers: ...


#----------------------- Math Operations
def trace_matrix(any_matrix: _IterableIterableNumbers) -> _Numbers: ...


def determinant_matrix(any_matrix: _AnyMatrix) -> _Numbers: ...


def minor_matrix(
    any_matrix: _AnyMatrix, rows: Optional[_AnyIndex] = None,
    columns: Optional[_AnyIndex] = None) -> _IteratorListNumbers: ...


def cofactor_matrix(any_matrix: _AnyMatrix, row: int, column: int
                    ) -> _IteratorListNumbers: ...


def matrix_cofactor(any_matrix: _AnyMatrix) -> _IteratorListNumbers: ...


def matrix_from_vector(vector: _AnyVector, size: _2Int
                       ) -> _IteratorListNumbers: ...


def matrix_identity(n: int) -> _IteratorListNumbers: ...


def matrix_adjugate(any_matrix: _AnyMatrix) -> _IteratorListNumbers: ...


def matrix_transpose(any_matrix: _IterableIterableNumbers
                     ) -> _IteratorListNumbers: ...


def matrix_inv(any_matrix: _AnyMatrix) -> _IteratorListNumbers: ...


def matrix_clamp_values(any_matrix: _IterableIterableNumbers,
                        min_value: _Comparable_T, max_value: _Comparable_T
                        ) -> _IteratorListNumbers: ...


def matrix_clamp_vectors(any_matrix: _AnyMatrix,
                         min_vector: _SequenceComparable_T,
                         max_vector: _SequenceComparable_T
                         ) -> _IteratorListNumbers: ...


def matrix_clamp_matrices(any_matrix: _AnyMatrix,
                          min_matrix: Sequence[_SequenceComparable_T],
                          max_matrix: Sequence[_SequenceComparable_T]
                          ) -> _IteratorListNumbers: ...


def submatrix(any_matrix: _AnyMatrix,
              rows: Optional[_AnyIndex] = None,
              columns: Optional[_AnyIndex] = None) -> _IteratorListNumbers: ...


def matrix_round(any_matrix: _IterableIterableNumbers,
                 ndigits: Optional[int] = None) -> _IteratorListNumbers: ...


def matrix_ceil(any_matrix: _IterableIterableNumbers
                ) -> _IteratorListNumbers: ...


def matrix_floor(any_matrix: _IterableIterableNumbers
                 ) -> _IteratorListNumbers: ...


def matrix_trunc(any_matrix: _IterableIterableNumbers
                 ) -> _IteratorListNumbers: ...


def matrix_negative(any_matrix: _IterableIterableNumbers
                    ) -> _IteratorListNumbers: ...


def matrix_abs(any_matrix: _IterableIterableNumbers
               ) -> _IteratorListNumbers: ...


def matrix_zero(size: _2Int) -> Iterable[List[Literal[0]]]: ...


#--------------------------- Matrix (2x2) Functions ----------------------------
def matrix_2x2_from_scale(scale_v2: _AnyVector2) -> _ListOfListNumbers: ...


def matrix_2x2_from_direction_scale(direction_v2: _AnyVector2, scale: _Numbers
                                    ) -> _ListOfListNumbers: ...


#--------------------------- Matrix (3x3) Functions ----------------------------
def matrix_3x3_from_x_rotation(angle: _Numbers, transpose: bool = False
                               ) -> _ListOfListNumbers: ...


def matrix_3x3_from_y_rotation(angle: _Numbers, transpose: bool = False
                               ) -> _ListOfListNumbers: ...


def matrix_3x3_from_z_rotation(angle: _Numbers, transpose: bool = False
                               ) -> _ListOfListNumbers: ...


def matrix_3x3_from_euler(yaw: _Numbers, pitch: _Numbers, roll: _Numbers,
                          order: _EulerAnglesOrders) -> _ListOfListNumbers: ...


def matrix_3x3_from_axis_angle(axis: _AnyVector3, angle: _Numbers,
                               transpose: bool = False
                               ) -> _ListOfListNumbers: ...


def matrix_3x3_from_quaternion(quaternion: _AnyVector4, transpose: bool = False
                               ) -> _ListOfListNumbers: ...


def matrix_3x3_from_scale(scale_v3: _AnyVector3) -> _ListOfListNumbers: ...


def matrix_3x3_from_direction_scale(direction_v3: _AnyVector3, scale: _Numbers
                                    ) -> _ListOfListNumbers: ...


#--------------------------- Matrix (4x4) Functions ----------------------------
def matrix_4x4_look_at(eye: _AnyVector3, target: _AnyVector3, up: _AnyVector3,
                       transpose: bool = False) -> _ListOfListNumbers: ...


def matrix_4x4_orthogonal_projection_bounds(left: _Numbers, right: _Numbers,
                                             bottom: _Numbers, top: _Numbers,
                                             near: _Numbers, far: _Numbers,
                                             transpose: bool = False
                                             ) -> _ListOfListNumbers: ...


def matrix_4x4_perspective_projection_bounds(left: _Numbers, right: _Numbers,
                                             bottom: _Numbers, top: _Numbers,
                                             near: _Numbers, far: _Numbers,
                                             transpose: bool = False
                                             ) -> _ListOfListNumbers: ...


def matrix_4x4_perspective_projection(angle: _Numbers, aspect: _Numbers,
                                      near: _Numbers, far: _Numbers,
                                      transpose: bool = False
                                      ) -> _ListOfListNumbers: ...


def matrix_4x4_from_translation(translation_v3: _AnyVector3,
                                transpose: bool = False
                                ) -> _ListOfListNumbers: ...


#---------------------------- Collisions Functions -----------------------------
def is_collision_point_line_2d(point: _AnyVector2,
    start_line: _AnyVector2, end_line: _AnyVector2) -> bool: ...


def is_collision_line_line_2d(
        start_line1: _AnyVector2, end_line1: _AnyVector2,
        start_line2: _AnyVector2, end_line2: _AnyVector2) -> bool: ...


def is_collision_point_circle_2d(point: _AnyVector2,
    circle_center: _AnyVector2, radius: _Numbers) -> bool: ...


def is_collision_line_circle_2d(
        start_line: _AnyVector2, end_line: _AnyVector2,
        circle_center: _AnyVector2, radius: _Numbers) -> bool: ...


def is_collision_circle_circle_2d(
        circle_center1: _AnyVector2, radius1: _Numbers,
        circle_center2: _AnyVector2, radius2: _Numbers) -> bool: ...


def is_collision_point_rect_2d(point: _AnyVector2,
    rect_topleft: _AnyVector2, rect_width: _Numbers, rect_height: _Numbers
                               ) -> bool: ...


def is_collision_line_rect_2d(start_line: _AnyVector2, end_line: _AnyVector2,
    rect_topleft: _AnyVector2, rect_width: _Numbers, rect_height: _Numbers
) -> bool: ...


def is_collision_circle_rect_2d(circle_center: _AnyVector2, radius: _Numbers,
    rect_topleft: _AnyVector2, rect_width: _Numbers, rect_height: _Numbers
) -> bool: ...


def is_collision_rect_rect_2d(
    rect_topleft1: _AnyVector2, rect_width1: _Numbers, rect_height1: _Numbers,
    rect_topleft2: _AnyVector2, rect_width2: _Numbers, rect_height2: _Numbers
) -> bool: ...


def is_collision_point_triangle_2d(point: _AnyVector2,
    p1_triangle: _AnyVector2, p2_triangle: _AnyVector2, p3_triangle: _AnyVector2
) -> bool: ...


def is_collision_line_triangle_2d(
    start_line: _AnyVector2, end_line: _AnyVector2,
    p1_triangle: _AnyVector2, p2_triangle: _AnyVector2, p3_triangle: _AnyVector2
) -> bool: ...


def is_collision_circle_triangle_2d(
    circle_center: _AnyVector2, radius: _Numbers,
    p1_triangle: _AnyVector2, p2_triangle: _AnyVector2, p3_triangle: _AnyVector2
) -> bool: ...


