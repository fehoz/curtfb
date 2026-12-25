# curtfb

Clock page CLK2612251300A, published 2026-12-25 13:00 UTC.

curtfb is one small Python file that works out the metres of fabric for gathered curtains. It needs Python 3 and nothing else.

## Notes

A fabric width of 137 centimetres is assumed, with thirty centimetres of hem allowance per drop. Patterned fabric needs more for matching.

## Table

Every row below was printed by the script itself, with fullness fixed at 2.

| window_cm | drop_cm | result |
|---|---|---|
| 60 | 120 | 1.5 metres |
| 60 | 150 | 1.8 metres |
| 60 | 180 | 2.1 metres |
| 60 | 220 | 2.5 metres |
| 60 | 250 | 2.8 metres |
| 100 | 120 | 3.0 metres |
| 100 | 150 | 3.6 metres |
| 100 | 180 | 4.2 metres |
| 100 | 220 | 5.0 metres |
| 100 | 250 | 5.6 metres |
| 150 | 120 | 4.5 metres |
| 150 | 150 | 5.4 metres |
| 150 | 180 | 6.3 metres |
| 150 | 220 | 7.5 metres |
| 150 | 250 | 8.4 metres |
| 200 | 120 | 4.5 metres |
| 200 | 150 | 5.4 metres |
| 200 | 180 | 6.3 metres |
| 200 | 220 | 7.5 metres |
| 200 | 250 | 8.4 metres |
| 250 | 120 | 6.0 metres |
| 250 | 150 | 7.2 metres |
| 250 | 180 | 8.4 metres |
| 250 | 220 | 10.0 metres |
| 250 | 250 | 11.2 metres |
| 300 | 120 | 7.5 metres |
| 300 | 150 | 9.0 metres |
| 300 | 180 | 10.5 metres |
| 300 | 220 | 12.5 metres |
| 300 | 250 | 14.0 metres |

## The whole file

```python
#!/usr/bin/env python3
"""curtfb: metres of fabric for gathered curtains."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: window_cm, drop_cm, fullness."""
    return round(ceil(a*c/137)*(b+30)/100,2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: curtfb.py window_cm drop_cm fullness")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "metres")
```
## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## Usage

```sh
python3 curtfb.py 150 180 2
```

Output:

```
6.3 metres
```

The arguments, in order, are window_cm, drop_cm, fullness. All of them are plain numbers.

## Import it

```python
>>> from curtfb import calc
>>> calc(150, 180, 2)
'6.3'
```

## Sample calls

The same calls as typed in a terminal:

```console
$ python3 curtfb.py 60 120 2
1.5 metres
$ python3 curtfb.py 60 150 2
1.8 metres
$ python3 curtfb.py 60 180 2
2.1 metres
$ python3 curtfb.py 60 220 2
2.5 metres
$ python3 curtfb.py 60 250 2
2.8 metres
$ python3 curtfb.py 100 120 2
3.0 metres
$ python3 curtfb.py 100 150 2
3.6 metres
$ python3 curtfb.py 100 180 2
4.2 metres
$ python3 curtfb.py 100 220 2
5.0 metres
$ python3 curtfb.py 100 250 2
5.6 metres
$ python3 curtfb.py 150 120 2
4.5 metres
$ python3 curtfb.py 150 150 2
5.4 metres
$ python3 curtfb.py 150 180 2
6.3 metres
$ python3 curtfb.py 150 220 2
7.5 metres
$ python3 curtfb.py 150 250 2
8.4 metres
$ python3 curtfb.py 200 120 2
4.5 metres
$ python3 curtfb.py 200 150 2
5.4 metres
$ python3 curtfb.py 200 180 2
6.3 metres
$ python3 curtfb.py 200 220 2
7.5 metres
$ python3 curtfb.py 200 250 2
8.4 metres
$ python3 curtfb.py 250 120 2
6.0 metres
$ python3 curtfb.py 250 150 2
7.2 metres
$ python3 curtfb.py 250 180 2
8.4 metres
$ python3 curtfb.py 250 220 2
10.0 metres
$ python3 curtfb.py 250 250 2
11.2 metres
$ python3 curtfb.py 300 120 2
7.5 metres
$ python3 curtfb.py 300 150 2
9.0 metres
$ python3 curtfb.py 300 180 2
10.5 metres
$ python3 curtfb.py 300 220 2
12.5 metres
$ python3 curtfb.py 300 250 2
14.0 metres
```

