def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    fail = -1
    if len(a[0]) == len(b):
        overall = []
        for i in range(len(a)):
            total = []
            for j in range(len(b[0])):
                sum = 0
                for z in range(len(b)):
                    num = a[i][z] * b[z][j]
                    sum += num
                total.append(sum)
            overall.append(total)
        return overall
    else:
        return fail
