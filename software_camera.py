def hardware_cameras_suffice(required_distance, required_light, cameras):
    # normalize so reversed tuples like (8, 3) don't corrupt comparisons
    required_distance = tuple(sorted(required_distance))
    required_light = tuple(sorted(required_light))

    normalized_cameras = [
        (tuple(sorted(distance_range)), tuple(sorted(light_range)))
        for distance_range, light_range in cameras
    ]

    # breakpoints = required edges + interior camera edges
    distance_points = {required_distance[0], required_distance[1]}
    light_points = {required_light[0], required_light[1]}
    for (d_min, d_max), (l_min, l_max) in normalized_cameras:
        if required_distance[0] < d_min < required_distance[1]:
            distance_points.add(d_min)
        if required_distance[0] < d_max < required_distance[1]:
            distance_points.add(d_max)
        if required_light[0] < l_min < required_light[1]:
            light_points.add(l_min)
        if required_light[0] < l_max < required_light[1]:
            light_points.add(l_max)

    distances = sorted(distance_points)
    lights = sorted(light_points)

    # create cells, so point/line cases can be covered
    distance_cells = (
        [(distances[0], distances[0])]
        if len(distances) == 1
        else list(zip(distances, distances[1:]))
    )

    light_cells = (
        [(lights[0], lights[0])]
        if len(lights) == 1
        else list(zip(lights, lights[1:]))
    )

    for cell_d_min, cell_d_max in distance_cells:
        relevant_cameras = [
            ((d_min, d_max), (l_min, l_max))
            for (d_min, d_max), (l_min, l_max) in normalized_cameras
            if d_min <= cell_d_min and d_max >= cell_d_max
        ]

        for cell_l_min, cell_l_max in light_cells:
            if not any(
                l_min <= cell_l_min
                and l_max >= cell_l_max
                for _, (l_min, l_max) in relevant_cameras
            ):
                return False

    return True