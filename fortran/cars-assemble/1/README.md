# Cars, Assemble!

Welcome to Cars, Assemble! on Exercism's Fortran Track.
If you need help running the tests or submitting your code, check out `HELP.md`.
If you get stuck on the exercise, check out `HINTS.md`, but try and solve it without using those first :)

## Introduction

## Conditionals

### Comparison operators

Fortran has six comparison operators, which compare two numbers and give a `logical` result, from the [Booleans concept][concept-booleans]:

```fortran
2 == 2   ! => .true., equal to
2 /= 2   ! => .false., not equal to
1 < 3    ! => .true., less than
3 <= 3   ! => .true., less than or equal to
3 > 3    ! => .false., greater than
4 >= 3   ! => .true., greater than or equal to
```

"Not equal" is `/=`, not `!=` as in many other languages: in Fortran, `!` starts a comment.

When a comparison mixes an `integer` with a `double precision`, the integer is converted first, as in arithmetic from the [Numbers concept][concept-numbers].

The results of `double precision` calculations are rarely exact, so do not compare them with `==`.
Instead, check that their difference is smaller than a small number, called a *tolerance*, such as `1.0d-9`, which is 0.000000001:

```fortran
0.1d0 + 0.2d0 == 0.3d0                ! => .false.
abs(0.1d0 + 0.2d0 - 0.3d0) < 1.0d-9   ! => .true.
```

Comparisons are applied after arithmetic, and before the logical operators, such as `.and.` and `.or.`, so these need no parentheses:

```fortran
n + 1 > 2 * n
n > 0 .and. n < 10
```

Comparisons cannot be chained: `1 <= n <= 5` is a compile error, which in an `if` is only `Syntax error in IF-expression`.
Write `1 <= n .and. n <= 5` instead.

### The `if` construct

An `if` construct runs a block of statements only when a condition is true.
The condition is always in parentheses, followed by `then`.
It must be a `logical`: `if (n)`, where `n` is an `integer`, is a compile error.

```fortran
if (temperature > 30) then
  fan_speed = 3
end if
```

`else if` blocks test further conditions, and an `else` block runs when none of them is true.
Fortran tests the conditions from top to bottom, and runs only the block of the first one that is true.

```fortran
integer function sign_of(n)
  integer, intent(in) :: n

  if (n < 0) then
    sign_of = -1
  else if (n == 0) then
    sign_of = 0
  else
    sign_of = 1
  end if
end function sign_of

! sign_of(-5)  ! => -1
! sign_of(0)   ! => 0
! sign_of(42)  ! => 1
```

In a function, make sure that every path sets the result.
Otherwise, the function may return a meaningless value.

### The `if` statement

For a single statement, there is a one-line form, without `then` or `end if`:

```fortran
if (n < 0) n = 0
```

It cannot have an `else`.

[concept-booleans]: https://exercism.org/tracks/fortran/concepts/booleans
[concept-numbers]: https://exercism.org/tracks/fortran/concepts/numbers

## Instructions

In this exercise you will write code to analyze the production of an assembly line in a car factory.
The assembly line's speed is an `integer` from `0` (off) to `10` (maximum).

At its lowest speed, `1`, the line produces `221` cars each hour.
The production increases linearly with the speed: at speed `4`, it produces `4 * 221 = 884` cars each hour.
However, higher speeds make it more likely that a car is faulty, and faulty cars have to be thrown away.

The file `cars_assemble.f90` already declares all three functions, but each one returns `-1` or `-1.0d0`.
Replace each placeholder with your own code.
Each function takes one `integer` argument, `speed`, the speed of the assembly line.

## 1. Calculate the success rate

Complete the `success_rate` function.
It returns the fraction of cars produced without faults at the given speed, as a `double precision`:

- `0`: `0.0d0`, since the line is off;
- `1` to `4`: `1.0d0`, which is 100%;
- `5` to `8`: `0.9d0`, which is 90%;
- `9`: `0.8d0`, which is 80%;
- `10`: `0.77d0`, which is 77%.

```fortran
success_rate(10)
! => 0.77d0
```

## 2. Calculate the production rate per hour

Complete the `production_rate_per_hour` function.
It returns the number of cars produced without faults each hour at the given speed, as a `double precision`.

```fortran
production_rate_per_hour(6)
! => 1193.4d0
```

## 3. Calculate the number of working cars produced per minute

Complete the `working_items_per_minute` function.
It returns the number of cars produced without faults each minute at the given speed, as an `integer`.
Count only complete cars, and leave out any part of a car.

```fortran
working_items_per_minute(6)
! => 19
```

## Source

### Created by

- @colinleach