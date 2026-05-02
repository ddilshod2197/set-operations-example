set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

kesishma = set1 & set2
birlashma = set1 | set2
farq = set1 - set2

print("Kesishma:", kesishma)
print("Birlashma:", birlashma)
print("Farq:", farq)
```

Kodni ishga tushirganda quyidagi natija chiqadi:
```
Kesishma: {4, 5}
Birlashma: {1, 2, 3, 4, 5, 6, 7, 8}
Farq: {1, 2, 3}
