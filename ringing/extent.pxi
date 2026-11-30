from typing import Literal

cimport extent


def position_in_extent(
    r: RowSpec,
    working_bells: unsigned | None = None,
    unsigned hunt_bells = 0,
    total_bells: unsigned | None = None,
) -> int:
    """
    Finds the position of the row with in an extent ordered lexicographically.

    >>> from ringing import position_in_extent
    >>> [position_in_extent(r) for r in ['1234', '4321', '3142']]
    [0, 23, 13]

    :param r: row *r*
    :type r: :class:`Row` or int or string
    :param int working_bells: *n*, number of bells involved in permutations
    :param int hunt_bells: number of fixed bells at the start of the change
    :param int total_bells: number of bells in each row
    :return: the position of the row
    :raises: :exc:`TypeError` if the provided row can't be parsed
    :raises: :exc:`ValueError` if the numbers of bells are inconsistent with
        the row or each other
    """
    cdef Row row_obj = Row(r)

    if working_bells is None:
        working_bells = len(row_obj)
    if total_bells and total_bells < working_bells + hunt_bells:
        raise ValueError(
            'total_bells must be greater than working_bells + hunt_bells',
        )
    if total_bells is None:
        total_bells = hunt_bells + working_bells

    return extent.position_in_extent(
        deref(row_obj.thisptr),
        working_bells,
        hunt_bells,
        total_bells,
    )


def nth_row_of_extent(
    unsigned n,
    unsigned working_bells,
    unsigned hunt_bells = 0,
    total_bells: unsigned | None = None,
) -> Row:
    """
    Finds the nth row of an extent ordered lexicographically.

    >>> from ringing import nth_row_of_extent
    >>> [str(nth_row_of_extent(n, 3)) for n in range(6)]
    ['123', '132', '213', '231', '312', '321']

    :param int n: index of row in the extent
    :param int working_bells: *n*, number of bells involved in permutations
    :param int hunt_bells: number of fixed bells at the start of the change
    :param int total_bells: number of bells in each row
    :return: the computed row
    :rtype: :class:`Row`
    """
    if total_bells and total_bells < working_bells + hunt_bells:
        raise ValueError(
            'total_bells must be greater than working_bells + hunt_bells',
        )
    if total_bells is None:
        total_bells = hunt_bells + working_bells

    cdef Row result = Row()
    result.thisptr[0] = extent.nth_row_of_extent(
        n,
        working_bells,
        hunt_bells,
        total_bells,
    )
    return result


def sign_of_nth_row_of_extent(int n) -> Literal[+1, -1]:
    """
    Determines the sign or parity of the nth row of an extent ordered
    lexicographically.

    Uses the algorithm documented at
    `<http://ex-parrot.com/~richard/r-t/2007/06/001763.html>`_.

    >>> from ringing import sign_of_nth_row_of_extent
    >>> sign_of_nth_row_of_extent(0)
    1
    >>> sign_of_nth_row_of_extent(1)
    -1

    :param int n: index of row in the extent
    :return: 1 for even, -1 for odd
    :rtype: int
    """
    return extent.sign_of_nth_row_of_extent(n)
