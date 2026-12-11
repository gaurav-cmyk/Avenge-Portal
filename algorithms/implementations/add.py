# add algorithm


def add(a:int, b:int) -> int:
  """
  Add two values and return the result of same data type

  Arguments:
  - a: int - first argument
  - b: int - second argument

  Returns:
  - int - response of same data type
  """

  if not isinstance(a, int) or isinstance(a, bool) or not isinstance(b, int) or isinstance(b, bool):
    raise TypeError(f"Both arguments must be integers, got {type(a).__name__} and {type(b).__name__}")
  return a + b
