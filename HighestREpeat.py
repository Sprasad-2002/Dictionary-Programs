S='engineering'
res={}
for ch in S:
    if ch not in res:
        res[ch]=1
    else:
        res[ch]+=1
ele=max(res.values())
for key , value in res.items():
    if value==ele:
        print(f'The highest repeating character is "{key}" ')