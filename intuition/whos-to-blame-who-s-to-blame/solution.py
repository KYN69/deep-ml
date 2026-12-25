def effect(paths):
    # paths: every route from the input to the output,
    #        each a list of its stages' rates, in order
    # return how much the output moves per 1 unit of nudge at the input
    #[[3,5], [2,4]]
    total = 0
    for i in range(len(paths)):
        sum = 1
        for j in range(len(paths[i])):
            sum *= paths[i][j]
        total += sum
    return total
    pass
