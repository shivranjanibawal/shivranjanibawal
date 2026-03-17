def adstock(x, decay=0.5):
    result = []
    for i, val in enumerate(x):
        if i == 0:
            result.append(val)
        else:
            result.append(val + decay * result[i-1])
    return result

def saturation(x, alpha=1000):
    return x / (alpha + x)