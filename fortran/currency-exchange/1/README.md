# Currency Exchange

Welcome to Currency Exchange on Exercism's Fortran Track.
If you need help running the tests or submitting your code, check out `HELP.md`.
If you get stuck on the exercise, check out `HINTS.md`, but try and solve it without using those first :)

## Introduction

## Numbers

### Numeric types

Fortran has three main numeric types:

- `integer`, for whole numbers such as `42` and `-7`;
- `real`, for floating-point numbers with about 7 significant digits;
- `double precision`, for floating-point numbers with about 15 significant digits.

An `integer` holds values up to 2147483647, or down to -2147483648.
A calculation that goes past these limits gives a wrong result, usually without an error.

`double precision` is the usual choice for calculations, and the one this track uses.
Its literals end in `d` and a power of ten: `1.5d0` means 1.5 × 10⁰, which is 1.5, and `2.5d3` means 2.5 × 10³, which is 2500.
In this syllabus, a result written with `d0`, such as `! => 1.5d0`, is a `double precision`.

```fortran
double precision :: rate

rate = 1.5d0
```

A literal without `d`, such as `0.1`, is a `real`.
It keeps only about 7 significant digits, even when it is assigned to a `double precision` variable:

```fortran
rate = 0.1    ! => 0.10000000149011612d0
rate = 0.1d0  ! => 0.10000000000000001d0
```

Neither is exactly 0.1, since most decimal fractions cannot be stored exactly in binary, but `0.1d0` is correct to about 15 digits.
So always write `d0` on literals in `double precision` calculations.

### Arithmetic

As well as `+`, `-` and `*`, Fortran has `/` for division and `**` for raising to a power.
`**` is applied before `*` and `/`, which are applied before `+` and `-`.
`*` and `/` have the same precedence, so they are applied from left to right, and so are `+` and `-`.

```fortran
2 ** 10        ! => 1024
1.5d0 * 2      ! => 3.0d0
2 + 3 ** 2     ! => 11
```

When an operator combines an `integer` with a `double precision`, the integer is converted first, and the result is `double precision`.

Dividing one integer by another gives an integer, dropping any fractional part:

```fortran
7 / 2       ! => 3
7 / 2.0d0   ! => 3.5d0
```

Watch out for this, as `/` is applied from left to right: `1 / 2 * 10.0d0` is `0.0d0`, since `1 / 2` is `0`.

### Conversions

Fortran has many built-in functions, which are always available, without importing anything.
Its documentation calls them *intrinsic* functions, and this syllabus uses both words.

These convert a floating-point number to an `integer`:

```fortran
int(2.7d0)      ! => 2, dropping the fractional part
nint(2.7d0)     ! => 3, the nearest integer
floor(2.7d0)    ! => 2, rounding down
ceiling(2.2d0)  ! => 3, rounding up
```

`int` and `floor` differ for negative numbers: `int(-2.7d0)` is `-2`, but `floor(-2.7d0)` is `-3`.

Assigning a floating-point number to an `integer` variable drops the fractional part too, but the compiler gives a warning, so use one of these functions to show what you mean.

In the other direction, `dble(n)` converts a number to `double precision`, and `real(n)` to `real`:

```fortran
dble(7) / 2  ! => 3.5d0
```

### Remainders

`mod(a, p)` is the remainder when `a` is divided by `p`.
It works with floating-point numbers too, but both arguments must have the same type.

```fortran
mod(17, 5)          ! => 2
mod(7.5d0, 2.0d0)   ! => 1.5d0
mod(7.5d0, dble(2)) ! => 1.5d0
```

`modulo(a, p)` gives the same result when both arguments are positive.
They differ for negative numbers: `mod(-7, 3)` is `-1`, but `modulo(-7, 3)` is `2`.

### More functions

```fortran
abs(-2.5d0)          ! => 2.5d0
min(3, 1, 2)         ! => 1
max(1.5d0, 2.0d0)    ! => 2.0d0
sqrt(16.0d0)         ! => 4.0d0
```

The arguments of `min` and `max` must all have the same type, and `sqrt` needs a floating-point argument: `sqrt(16)` is a compile error.

## Instructions

Your friend Chandler plans to visit exotic countries all around the world.
Sadly, Chandler's math skills are not good.
He is worried about being scammed by currency exchanges during his trip, and he wants you to make a currency calculator for him.

The file `currency_exchange.f90` already declares all six functions, but each one returns `-1` or `-1.0d0`.
Replace each placeholder with your own code.

## 1. Estimate the value after an exchange

Complete the `exchange_money` function, which takes two `double precision` arguments:

1. `budget`: the amount of money you are planning to exchange;
2. `exchange_rate`: the amount of your own currency that equals one unit of the foreign currency.

It returns the value of the exchanged currency, as a `double precision`.

For example, if your currency is USD, and you exchange USD for EUR with an exchange rate of `1.2d0`, then 1.20 USD buys 1 EUR.

```fortran
exchange_money(127.5d0, 1.2d0)
! => 106.25d0
```

## 2. Calculate the money left after an exchange

Complete the `get_change` function, which takes two `double precision` arguments:

1. `budget`: the amount of money before the exchange;
2. `exchanging_value`: the amount of money that is taken from the budget to be exchanged.

It returns the amount of money that is left from the budget, as a `double precision`.

```fortran
get_change(127.5d0, 120.0d0)
! => 7.5d0
```

## 3. Calculate the value of bills

The exchange booth pays out only in bills of one value, the *denomination*.

Complete the `get_value_of_bills` function, which takes two `integer` arguments:

1. `denomination`: the value of a single bill;
2. `number_of_bills`: the number of bills.

It returns the total value of the bills, as an `integer`.

```fortran
get_value_of_bills(5, 128)
! => 640
```

## 4. Calculate the number of bills

Complete the `get_number_of_bills` function, which takes two arguments:

1. `amount`: an amount of money, as a `double precision`;
2. `denomination`: the value of a single bill, as an `integer`.

It returns the number of whole bills that fit into `amount`, as an `integer`.
The booth cannot pay out part of a bill, so round down to the nearest whole bill.

```fortran
get_number_of_bills(127.5d0, 5)
! => 25
```

## 5. Calculate the leftover after exchanging into bills

Complete the `get_leftover_of_bills` function, which takes the same two arguments as `get_number_of_bills`.

It returns the amount left over after paying out `amount` in bills of the given denomination, as a `double precision`.
The booth keeps this leftover, so it is very important to know exactly how much it is.

```fortran
get_leftover_of_bills(127.5d0, 20)
! => 7.5d0
```

## 6. Calculate the value after an exchange, with the fee

Complete the `exchangeable_value` function, which takes four arguments:

1. `budget`: the amount of money you are planning to exchange, as a `double precision`;
2. `exchange_rate`: the exchange rate, as a `double precision`;
3. `spread`: the booth's fee, a whole-number percentage, as an `integer`;
4. `denomination`: the value of a single bill, as an `integer`.

The booth adds its fee to the exchange rate.
If 1.00 EUR costs 1.20 USD and the spread is `10`, the booth charges 1.32 USD for 1 EUR, since 10% of 1.20 is 0.12.

The function returns the total value of the bills you receive in the new currency, after the fee, as an `integer`.
Remember that the booth pays out only whole bills.

```fortran
exchangeable_value(127.25d0, 1.2d0, 10, 20)
! => 80

exchangeable_value(127.25d0, 1.2d0, 10, 5)
! => 95
```

## Source

### Created by

- @colinleach