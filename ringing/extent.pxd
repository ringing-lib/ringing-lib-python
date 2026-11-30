# cython: language_level=3

from row cimport row


cdef extern from 'ringing/extent.h' namespace 'ringing':
    size_t position_in_extent(const row& r, unsigned nw, unsigned nh, unsigned nt) except +
    row nth_row_of_extent(size_t n, unsigned nw, unsigned nh, unsigned nt) except +
    int sign_of_nth_row_of_extent(size_t n)
