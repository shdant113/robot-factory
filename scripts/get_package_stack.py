import sys

def get_package_stack(width: int, height: int, length: int, mass: int) -> str:
  bulky = False
  heavy = False
  
  volume: int = width * height * length
  heavy: bool = mass > 20
  max_dimension: int = max(width, height, length)

  if volume > 1000000 or max_dimension > 150:
    bulky = True
  if mass > 20:
    heavy = True

  if bulky and heavy:
    return "Rejected"
  elif bulky or heavy:
    return "Special"
  else:
    return "Standard"

if __name__ == "__main__":
  if len(sys.argv) != 5:
    print("Usage: python get_package_stack.py <width> <height> <length> <mass>")
    sys.exit(1)

  width = int(sys.argv[1])
  height = int(sys.argv[2])
  length = int(sys.argv[3])
  mass = int(sys.argv[4])
  print(get_package_stack(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])))