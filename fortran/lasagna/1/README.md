# Lasagna

Welcome to Lasagna on Exercism's Fortran Track.
If you need help running the tests or submitting your code, check out `HELP.md`.
If you get stuck on the exercise, check out `HINTS.md`, but try and solve it without using those first :)

## Introduction

## Basics

Fortran was the first widely used high-level programming language.
It first appeared in 1957, and is still developed and widely used, especially for scientific computing.

This track uses a modern form of the language, the Fortran 2008 standard.
Your code is compiled and tested with the GNU Fortran compiler, GFortran.

### Modules

On this track, each solution is a *module*, a named container for constants and functions.
The tests are in a separate program, which uses your module.

```fortran
module geometry
  implicit none

  ! Constants go here

contains

  ! Functions go here

end module geometry
```

- `implicit none` tells the compiler to report an error if you forget to declare a name.
  Always include it.
- `contains` separates the declarations from the functions.
- `!` starts a comment, which runs to the end of the line.
  In this syllabus, `! =>` in a code example shows the value of an expression.

The exercise files already contain this outline for you.

### Declarations

Fortran is statically typed: each variable has a fixed type, which you *declare* before using the variable.
This concept uses only one type, `integer`, for whole numbers.

```fortran
integer :: width
```

The `parameter` attribute declares a constant.
It must be given a value, which can never change:

```fortran
integer, parameter :: sides = 4
```

### Arithmetic

`+`, `-` and `*` add, subtract and multiply, and parentheses group as you would expect.

```fortran
2 + 3 * 4    ! => 14
(2 + 3) * 4  ! => 20
```

### Functions

Here is a module with a constant and two functions.
The first finds the distance around a square, and the second finds the distance around a frame, placed outside the square with a gap on each side:

```fortran
module geometry
  implicit none

  integer, parameter :: sides = 4

contains

  integer function perimeter(length)
    integer, intent(in) :: length

    perimeter = sides * length
  end function perimeter

  integer function frame_length(length, gap)
    integer, intent(in) :: length
    integer, intent(in) :: gap
    integer :: outer_length

    outer_length = length + 2 * gap
    frame_length = perimeter(outer_length)
  end function frame_length

end module geometry
```

Calling the functions gives these results:

```fortran
perimeter(3)        ! => 12
frame_length(3, 1)  ! => 20
```

- The first line gives the type of the result, then the function's name and its arguments.
- All declarations come first, before any other statements.
- Each argument must be declared too.
  `intent(in)` says that the function only reads it.
- A function can declare variables of its own, such as `outer_length`, for values it needs along the way.
- To set the result, assign a value to the function's own name.
  You cannot write `return` with a value, as you would in Python, Java or JavaScript.
- Functions can use the module's constants, and can call each other in any order.

By convention, names are lowercase words separated by underscores, such as `frame_length`.

## Instructions

In this exercise you are going to write some code to help you cook a brilliant lasagna from your favorite cooking book.

You have four tasks, all related to the time spent cooking the lasagna.
The file `lasagna.f90` already declares everything you need, so that it compiles, but every value is `-1`.
Replace each `-1` with your own code.

## 1. Set the expected bake time

Correct the value of `expected_bake_time`, an integer constant holding the number of minutes the lasagna should bake in the oven.

According to the cooking book, lasagna needs to be in the oven for a total of 60 minutes.

```fortran
expected_bake_time
! => 60
```

## 2. Calculate the preparation time in minutes

Complete the `preparation_time` function, which takes the number of layers you added to the lasagna, as an integer.
It returns, as an integer, how many minutes you spent preparing the lasagna.
Each layer takes 2 minutes to prepare.

```fortran
preparation_time(4)
! => 8
```

## 3. Calculate the remaining oven time in minutes

Complete the `remaining_time` function, which takes the number of minutes the lasagna has already been in the oven, as an integer.
It returns, as an integer, how many more minutes the lasagna still needs.

```fortran
remaining_time(50)
! => 10
```

## 4. Calculate the total working time in minutes

Complete the `total_working_time` function, which takes two integer arguments: the number of layers you added to the lasagna, and the number of minutes the lasagna has been in the oven.
It returns, as an integer, the total number of minutes you have spent cooking: the preparation time plus the time in the oven so far.

```fortran
total_working_time(3, 20)
! => 26
```

## Source

### Created by

- @colinleach