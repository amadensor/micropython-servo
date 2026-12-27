def __init__(self, llimit=500000, ulimit=2500000, pin_num=16, freq=50, deg_limit=180):
    pass

def servo_percentage(pulse, llimit=500000, ulimit=2500000):
    percentage=(pulse-llimit)/(ulimit-llimit)
    return percentage

def servo_bi_percentage(pulse, llimit=500000, ulimit=2500000):
    percentage=servo_percentage(pulse=pulse,llimit=llimit,ulimit=ulimit)
    bi_percentage=(percentage-50)*2
    return bi_percentage

def servo_mix(pulse_1,pulse_2, llimit=500000, ulimit=2500000):
    lr=servo_bi_percentage(pulse=pulse_1)
    fb=servo_bi_percentage(pulse=pulse_2)
    r=fb+lr
    l=fb-lr
    m=max(abs(l),abs(r))
    if m>100:
        l=(l/m)*100
        r=(r/m)*100
    return l,r
