def get_spn(c1, c2):
    lc, uc = tuple(map(float, c1.split())), tuple(map(float, c2.split()))

    spn_lc = abs(lc[0] - uc[0])
    spn_uc = abs(lc[1] - uc[1])

    return spn_lc, spn_uc
