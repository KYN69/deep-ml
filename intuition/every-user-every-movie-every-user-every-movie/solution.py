def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    overall = []
    for i in range(len(movies)):
        total = []
        for j in range(len(tastes[0])):
            sum = 0
            for z in range(len(tastes)):
                num = tastes[z][j] * movies[i][z]
                sum += num
            total.append(sum)
        overall.append(total)
    return overall
    pass
