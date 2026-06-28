def hardware_cameras_suffice(required_distance, required_light, cameras):
    distance_points = {
        required_distance[0],
        required_distance[1],
    }

    light_points = {
        required_light[0],
        required_light[1],
    }

    for distance_range, light_range in cameras:
        d_min, d_max = distance_range
        l_min, l_max = light_range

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

    for i in range(len(distances) - 1):
        cell_d_min = distances[i]
        cell_d_max = distances[i + 1]

        for j in range(len(lights) - 1):
            cell_l_min = lights[j]
            cell_l_max = lights[j + 1]

            cell_is_covered = False

            for distance_range, light_range in cameras:
                d_min, d_max = distance_range
                l_min, l_max = light_range

                if (
                    d_min <= cell_d_min
                    and d_max >= cell_d_max
                    and l_min <= cell_l_min
                    and l_max >= cell_l_max
                ):
                    cell_is_covered = True
                    break

            if not cell_is_covered:
                return False

    return True