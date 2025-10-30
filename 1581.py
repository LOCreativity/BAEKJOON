ff, fs, sf, ss = list(map(int, input().split()))

if ff == 0 and fs == 0: print(ss + min(sf, 1))
elif ff != 0 and fs == 0: print(ff)
#elif fs > sf: print(ff + ss + 2 * sf + 1)
elif fs > sf: print(ff + ss + 2 * fs - 1)
elif fs <= sf: print(ff + ss + 2 * fs)


