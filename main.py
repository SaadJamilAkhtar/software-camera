from software_camera import hardware_cameras_suffice


def test(name, required_distance, required_light, cameras, expected):
    result = hardware_cameras_suffice(required_distance, required_light, cameras)

    status = "PASS" if result == expected else "FAIL"

    print(f"{status} | {name}")
    print(f"expected: {expected}, got: {result}")
    print()


def main():
    required_distance = (1, 10)
    required_light = (1, 10)

    test(
        "single camera covers everything",
        required_distance,
        required_light,
        [
            ((1, 10), (1, 10)),
        ],
        True,
    )

    test(
        "split by distance",
        required_distance,
        required_light,
        [
            ((1, 5), (1, 10)),
            ((5, 10), (1, 10)),
        ],
        True,
    )

    test(
        "split by light",
        required_distance,
        required_light,
        [
            ((1, 10), (1, 5)),
            ((1, 10), (5, 10)),
        ],
        True,
    )

    test(
        "gap in distance",
        required_distance,
        required_light,
        [
            ((1, 4), (1, 10)),
            ((6, 10), (1, 10)),
        ],
        False,
    )

    test(
        "gap in light",
        required_distance,
        required_light,
        [
            ((1, 10), (1, 4)),
            ((1, 10), (6, 10)),
        ],
        False,
    )

    test(
        "four cameras cover quadrants",
        required_distance,
        required_light,
        [
            ((1, 5), (1, 5)),
            ((5, 10), (1, 5)),
            ((1, 5), (5, 10)),
            ((5, 10), (5, 10)),
        ],
        True,
    )

    test(
        "missing one quadrant",
        required_distance,
        required_light,
        [
            ((1, 5), (1, 5)),
            ((5, 10), (1, 5)),
            ((1, 5), (5, 10)),
        ],
        False,
    )

    test(
        "overlapping cameras cover everything",
        required_distance,
        required_light,
        [
            ((1, 7), (1, 10)),
            ((4, 10), (1, 10)),
        ],
        True,
    )

    test(
        "camera larger than required area",
        required_distance,
        required_light,
        [
            ((0, 20), (0, 20)),
        ],
        True,
    )

    test(
        "no cameras",
        required_distance,
        required_light,
        [],
        False,
    )


if __name__ == "__main__":
    main()