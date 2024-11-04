// the format of .i files is not recognized by clang-format
// clang-format off

/* File : example.i */
%module example

%inline %{
int foo_int;
double foo_double;
%}
