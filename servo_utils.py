def servo_percentage(pulse, llimit=1000, ulimit=2000):
    percentage=(pulse-llimit)/(ulimit-llimit)
    return percentage*100

def servo_bi_percentage(pulse, llimit=1000, ulimit=2000):
    percentage=servo_percentage(pulse=pulse,llimit=llimit,ulimit=ulimit)
    bi_percentage=(percentage-50)*2
    return bi_percentage

def servo_mix(pulse_1,pulse_2, llimit=1000, ulimit=2000):
    lr=servo_bi_percentage(pulse=pulse_1,llimit=llimit,ulimit=ulimit)
    fb=servo_bi_percentage(pulse=pulse_2,llimit=llimit,ulimit=ulimit)
    r=fb+lr
    l=fb-lr
    m=max(abs(l),abs(r))
    if m>100:
        l=(l/m)*100
        r=(r/m)*100
    l=(l+100)/2
    r=(r+100)/2
    return l,r

