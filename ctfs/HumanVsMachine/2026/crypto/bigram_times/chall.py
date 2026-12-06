characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789{}~_"
flag = "HVM{REDACTED~}"

def bigram_multiplicative_shift(bigram):
    assert(len(bigram) == 2)
    pos1 = characters.find(bigram[0]) + 1
    pos2 = characters.find(bigram[1]) + 1
    shift = (pos1 * pos2) % 67
    return characters[((pos1 * shift) % 67) - 1] + characters[((pos2 * shift) % 67) - 1]

shifted_flag = ""
for i in range(0, len(flag), 2):
    bigram = flag[i:i+2]
    shifted_bigram = bigram_multiplicative_shift(bigram)
    shifted_flag += shifted_bigram
print(shifted_flag)
# lmmuu8e0GRtbEstbGDb{RGQ59cfE8HKO
# Get solving!
# ...it's not injective you say? Ok fine, I'll give you a hint.
not_the_flag = "VZJ0R}rD52Dc}{DcEpDg25{FPoDuFPmU"
also_not_the_flag = "HVZHM{6rcUtw0_{Lg1by_tLRw0Ur_tLRh3B9L5_b1gybr40SmslGLN_f4lSmPwl}"
