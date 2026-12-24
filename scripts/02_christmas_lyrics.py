"""Generate fanciful, cumulative Christmas verses for any n and k >= 2.

For degree 2, give only the new gift on each day.
For degree 3, give the familiar full list on each day.
Each higher degree gives all lists of the preceding degree through today.
Gift type j has multiplicity j*C(day-j+k-3,k-3) for k >= 3.
No external packages or assets are needed.
"""
from __future__ import annotations
import argparse
from math import comb

# Traditional gift names; this generator writes new higher-degree verses.
GIFTS=(
    ("partridge in a pear tree","partridges in pear trees"),
    ("turtle dove","turtle doves"),("French hen","French hens"),
    ("calling bird","calling birds"),("gold ring","gold rings"),
    ("goose a-laying","geese a-laying"),("swan a-swimming","swans a-swimming"),
    ("maid a-milking","maids a-milking"),("lady dancing","ladies dancing"),
    ("lord a-leaping","lords a-leaping"),("piper piping","pipers piping"),
    ("drummer drumming","drummers drumming"),
)
SMALL="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS="  twenty thirty forty fifty sixty seventy eighty ninety".split(" ")
ORDINALS="zeroth first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth".split()

def number_words(n):
    if n<20:
        return SMALL[n]
    if n<100:
        tens,units=divmod(n,10)
        return TENS[tens]+("-"+SMALL[units] if units else "")
    # Numeric counts keep the intentionally enormous verses manageable.
    return f"{n:,}"

def ordinal(n):
    if n<len(ORDINALS):
        return ORDINALS[n]
    suffix="th" if 11<=n%100<=13 else {1:"st",2:"nd",3:"rd"}.get(n%10,"th")
    return f"{n}{suffix}"

def gift_count(day,degree,j):
    if not 1<=j<=day or degree<2:
        raise ValueError("require day >= j >= 1 and degree >= 2")
    return (j if j==day else 0) if degree==2 else j*comb(day-j+degree-3,degree-3)

def gift_line(j,count,digits=False):
    singular,plural=GIFTS[j-1] if j<=len(GIFTS) else (f"gift of type {j}",f"gifts of type {j}")
    amount=f"{count:,}" if digits else number_words(count)
    if j==1 and count==1 and not digits:
        amount="a"
    return f"{amount} {singular if count==1 else plural}"

def verse(day,degree,digits=False):
    items=[gift_line(j,count,digits) for j in range(day,0,-1)
           if (count:=gift_count(day,degree,j))>0]
    # 'the 3rd degree' is the original counting interpretation.
    header=f"On the {ordinal(day)} day of Christmas, my {ordinal(degree)}-degree true love gave to me:"
    if len(items)>1:
        items[-1]="and "+items[-1]
    return header+"\n"+",\n".join(items)+"."

def verify():
    # Check daily and cumulative totals and the recursive interpretation
    # independently against the closed-form formula.
    for k in range(2,10):
        cumulative=0
        for d in range(1,25):
            daily=sum(gift_count(d,k,j) for j in range(1,d+1))
            assert daily==comb(d+k-2,k-1)
            cumulative+=daily
            assert cumulative==comb(d+k-1,k)
            if k>=3:
                for j in range(1,d+1):
                    assert gift_count(d,k,j)==sum(gift_count(i,k-1,j) for i in range(j,d+1))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--days",type=int,default=12)
    p.add_argument("--degree",type=int,default=4)
    p.add_argument("--verse",type=int,help="Print just this day, rather than the whole song")
    p.add_argument("--digits",action="store_true",help="Print numerals instead of number words")
    a=p.parse_args()
    if a.days<1 or a.degree<2 or (a.verse is not None and not 1<=a.verse<=a.days):
        p.error("Use days >= 1, degree >= 2, and verse in 1..days")
    verify()
    days=[a.verse] if a.verse is not None else range(1,a.days+1)
    for d in days:
        print(verse(d,a.degree,a.digits))
        print(f"[{comb(d+a.degree-2,a.degree-1):,} gifts that day]\n")
    print(f"Total after {a.days} days: {comb(a.days+a.degree-1,a.degree):,}")
if __name__=="__main__":
    main()
