# Software Camera Coverage

This project determines whether a collection of hardware cameras can collectively satisfy the requirements of a software camera.

Each hardware camera supports:

- A range of subject distances
- A range of light levels

The software camera measures both values for each shot and selects an appropriate hardware camera. The goal is to determine whether every point within the required operating range is covered by at least one hardware camera.

---

## Input Format

The main function is:

```python
hardware_cameras_suffice(required_distance, required_light, cameras)
```

### Required Distance

A tuple representing the minimum and maximum supported subject distance.

```python
required_distance = (1, 10)
```

### Required Light

A tuple representing the minimum and maximum supported light level.

```python
required_light = (1, 10)
```

### Cameras

A list of hardware cameras.

Each camera is represented as:

```python
(
    (distance_min, distance_max),
    (light_min, light_max)
)
```

Example:

```python
cameras = [
    ((1, 5), (1, 10)),
    ((5, 10), (1, 10)),
]
```

---

## Example

```python
required_distance = (1, 10)
required_light = (1, 10)

cameras = [
    ((1, 5), (1, 10)),
    ((5, 10), (1, 10)),
]

print(hardware_cameras_suffice(required_distance, required_light, cameras))
```

Output:

```text
True
```

---

## Approach

The algorithm works by:

1. Collecting every unique camera boundary within the required distance and light ranges.
2. Using these boundaries to divide the required area into smaller rectangles.
3. Checking whether each rectangle is completely covered by at least one hardware camera.
4. Returning `False` as soon as an uncovered rectangle is found; otherwise returning `True`.

This works because coverage can only change at camera boundaries. If every resulting rectangle is covered, then the entire required area is covered.

---

## Running

Run the example scenarios:

```bash
python main.py
```

---

## Possible Improvements

For simplicity, this implementation uses tuples to represent ranges and cameras.

In a production codebase, introducing classes such as `Range`, `Camera`, and `SoftwareCameraRequirement` would improve:

- Readability
- Type safety
- Input validation
- Maintainability
- Extensibility (additional camera properties could be added easily)

The underlying algorithm would remain the same; only the data representation would become more object-oriented.