S='engineering'
print({ch: S.count(ch) for ch in S if ch in 'aeiouAEIOU'})