import math
import string
import textwrap
from itertools import product

# 1.Write a  Python program to calculate the length of a string.
chuoi1=input("nhập một chuỗi:")
print("độ dài chuỗi:",len(chuoi1))

# 2. Write a Python program to count the number of characters (character frequency) in a string.
# Sample String : google.com'
a="google.com"
for i in a:
   print(f"{i}: {a.count(i)}")


# 3. Write a  Python program to get a string made of the first 2 and last 2 characters of a given
# string. If the string length is less than 2, return the empty string instead.
chuoi2=input("nhập một chuỗi:")
do_dai=len(chuoi2)
if do_dai<2:
    ket_qua=" "
else:
    ket_qua= chuoi2[:2]+ chuoi2[-2:]
print("kết quả:", ket_qua)

# 4. Write a  Python program to get a string from a given string where all occurrences of its first
# char have been changed to '$', except the first char itself.
chuoi3=input("nhập một chuỗi:")
chu_dau=chuoi3[0]
ket_qua2=chu_dau + chuoi3[1:].replace(chu_dau,"$")
print("kết quả", ket_qua2)

# 5. Write a  Python program to get a single string from two given strings, separated by a space and
# swap the first two characters of each string.
nhap_chuoi1=input("nhập chuỗi 1:")
nhap_chuoi2=input("nhập chuỗi 2:")
chuoi1moi=nhap_chuoi2[:2] + nhap_chuoi1[2:]
chuoi2moi=nhap_chuoi1[:2] + nhap_chuoi2[2:]
ket_qua3=chuoi1moi+chuoi2moi
print(ket_qua3)

# 6. Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If
# the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is
# less than 3, leave it unchanged.
chuoi4=input("nhập một chuỗi:")
do_dai=len(chuoi4)
if do_dai<3:
    ket_qua4=chuoi4
if chuoi4.endswith("ing"):
    ket_qua4=chuoi4.replace("ing","ly")
ket_qua4=chuoi4+"ing"
print(ket_qua4)

# 7. Write a  Python program to find the first appearance of the substrings 'not' and 'poor' in a given
# string. If 'not' follows 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the
# resulting string.
chuoi5=input("nhập một chuỗi:")
vitri1=chuoi5.find("not")
vitri2=chuoi5.find("good")
if vitri1 != -1 and vitri2 != -1 and vitri1 < vitri2:
    ket_qua5=chuoi5[:vitri1] + "good" + chuoi5[vitri2+4:]
    print(ket_qua5)

# 8. Write a  Python function that takes a list of words and return the longest word and the length
# of the longest one.
tu=input("nhập các từ (ít nhất hai từ): ").split(" ")
print(tu)
tu_dai_nhat=""
so_tu=0
for w in tu:
    if len(w) >so_tu:
        so_tu=len(w)
        tu_dai_nhat=w
print("từ dài nhất:",tu_dai_nhat)
print("số từ:",so_tu)

# 9. Write a Python program to remove the nth index character from a nonempty string.
chuoi6=input("nhập một chuỗi:")
xoa=int(input("Nhập số muốn xóa:"))
ket_qua6=chuoi6[:xoa]+chuoi6[xoa+1:]
print(ket_qua6)

# 10. Write a Python program to change a given string to a newly string where the first and last
chuoi7=input("nhập một chuỗi:")
if len(chuoi7)>1:
   chuoi_moi=chuoi7[-1] + chuoi7[1:-2] + chuoi7[0]
else:
   chuoi_moi=chuoi7
print(chuoi_moi)

# 11. Write a Python program to remove characters that have odd index values in a given string.
chuoi7=input("nhập một chuỗi:")
chuoi_moi2=chuoi7[::2]
print(chuoi_moi2)

# 12. Write a Python program to count the occurrences of each word in a given sentence.
cau=input("nhập một câu:").split()
dem={}
for ww in cau:
    if ww in dem:
        dem[ww] +=1
    else:
        dem[ww]=1
print("kết quả:", dem)

# 13. Write a  Python  script that takes input from the user and displays that input back in upper
# and lower cases.
chuoi8=input("nhập một chuỗi:")
print("chữ hoa:", chuoi8.upper())
print("chữ thường:", chuoi8.lower())

# 14. Write a Python program that accepts a comma-separated sequence of words as input and
# prints the distinct words in sorted form (alphanumerically).
chuoi9=input("nhập một dãy từ:").split()
loai_tu =sorted(set(p.strip() for p in chuoi9))
print(", ".join(loai_tu))

# 15. Write a  Python function to create an HTML string with tags around the word(s).
chuoi10=input("nhập một chuỗi:")
tag=input("nhập tag:")
print(f"<{tag}>{chuoi10}</{tag}>")

# 16. Write a Python function to insert a string in the middle of a string.
chuoi11=input("nhập chuỗi chính:")
chuoi12=input("nhập chuỗi cần chèn:")
A=len(chuoi11)
ket_qua7=chuoi11[:A//2]+chuoi12+chuoi11[A//2:]
print(ket_qua7)

# 17. Write a Python function to get a string made of 4 copies of the last two characters of a
# specified string (length must be at least 2).
chuoi13=input("nhập một chuỗi:")
B=len(chuoi13)
if B<2:
 chuoi_moi3=chuoi13
else:
    chuoi_moi3=chuoi13[-2:]*4
print(chuoi_moi3)

# 18. Write a  Python function to get a string made of the first three characters of a specified string.
# If the length of the string is less than 3, return the original string.
chuoi14=input("nhập một chuỗi:")
C=len(chuoi14)
if C<3:
    chuoi_moi4=chuoi14
else:
    chuoi_moi4=chuoi14[:3]
print(chuoi_moi4)

# 19. Write a Python program to get the last part of a string before a specified character.
chuoi15=input("nhập một chuỗi:")
ki_tu=input("nhập kí tự đặc biệt:")
D=max(chuoi15.rfind(t) for t in ki_tu)
if D != -1:
    chuoi_moi5=chuoi15[:D]
else:
    chuoi_moi5=chuoi15
print(chuoi_moi5)

# 20. Write a  Python function to reverse a string if its length is a multiple of 4.
chuoi16=input("nhập một chuỗi:")
do_dai=len(chuoi16)
if do_dai%4==0:
    chuoi_moi6=chuoi16[::-1]
else:
    chuoi_moi6=chuoi16
print(chuoi_moi6)

# 21. Write a Python function to convert a given string to all uppercase if it contains at least 2
# uppercase characters in the first 4 characters.
chuoi17=input("nhập một chuỗi:")
count=0
for c in chuoi17[:4]:
    if c.isupper():
        count+=1
if count<2:
    chuoi_moi7=chuoi17
else:
    chuoi_moi7=chuoi17.upper()
print(chuoi_moi7)

# 22.Write a  Python program to sort a string lexicographically.
chuoi17=input("nhập một chuỗi:")
chuoi_moi8="".join(sorted(chuoi17))
print(chuoi_moi8)

# 23. Write a Python program to remove a newline in Python.
chuoi18="Hello \n World"
chuoi_moi9=chuoi18.replace("\n"," ").strip()
print(chuoi_moi9)

# 24. Write a Python program to check whether a string starts with specified characters.
chuoi18=input("nhập một chuỗi:")
ki_tu2=input("nhập kí tự chỉ định")
print(chuoi18.startswith(ki_tu2))

# 25. Write a Python program to create a Caesar encryption.
chuoi18=input("nhập một chuỗi:")
shift=int(input("nhập số muốn dịch:"))
alphabet=string.ascii_lowercase
ketqua= ""
for kitu in chuoi18:
    if kitu.lower() in alphabet:
        idx=(alphabet.index(kitu.lower()) + shift) % 26
        ketqua+=alphabet[idx].upper() if kitu.isupper() else alphabet [idx]
    else:
        ketqua+=kitu
print(ketqua)

# 26. Write a  Python program to display formatted text (width=50) as output.
chuoi19=input("nhập một chuỗi:")
chuoi_moi10=textwrap.fill(chuoi19,width=50)
print(chuoi_moi10)

# 27. Write a  Python program to remove existing indentation from all of the lines in a given text.
chuoi20="    Hello \n World"
cac_dong= chuoi19.split("\n")
for i in cac_dong:
    print(i.lstrip())

# 28. Write a Python program to add prefix text to all of the lines in a string.
chuoi21="Hello \nworld \nPython"
ki_hieu="-> "
cac_dong2= chuoi20.split("\n")
dong_moi=[ki_hieu + e for e in cac_dong2]
chuoi_moi11="\n".join(dong_moi)
print(chuoi_moi11)

# 29. Write a Python program to set the indentation of the first line.
chuoi22="""Hello
World
Python"""
khoang_trong=int(input("nhập số khoảng trống:"))
indent=" " * khoang_trong
dong=chuoi21.split("\n")
dong[0]=indent+dong[0]
dong_moi2="\n".join(dong)
print(dong_moi2)

# 30. Write a Python program to print the following numbers up to 2 decimal places.
so=int(input("nhập một số:"))
print(f"{so:.2f}")

# 31. Write a Python program to print the following numbers up to 2 decimal places with a sign.
so2=float(input("nhập một số:"))
print(f"{so2:+.2f}")

# 32. Write a Python program to print the following positive and negative numbers with no
# decimal places.
so3=float(input("nhập một số:"))
print(f"{so3:+.0f}")

# 33. Write a  Python program to print the following integers with zeros to the left of the specified
# width.
so4=int(input("nhập một số:"))
rong=int(input("nhập độ rộng:"))
print(f"{so:0{rong}d}")

# 34. Write a  Python program to print the following integers with '*' to the right of the specified
# width.
so5=int(input("nhập một số:"))
rong2=int(input("nhập độ rộng:"))
print(f"{so5:*<{rong2}d}")\

# 35. Write a Python program to display a number with a comma separator.
so6=int(input("nhập một số:"))
print(f"{so6:,}")

# 36. Write a Python program to format a number with a percentage.
so7=float(input("nhập một số:"))
print(f"{so7:.0%}")

# 37. Write a Python program to display a number in left, right, and center aligned with a width of
# 10.
so8=int(input("nhập một số:"))
rong3=10
print(f"left:{so8:>{rong3}}")
print(f"right:{so8:<{rong3}}")
print(f"center:{so8:^{rong3}}")

# 38. Write a Python program to count occurrences of a substring in a string.
chuoi23=input("nhập một chuỗi:")
chuoi24=input("nhập chuỗi con:")
dem_chuoi=chuoi23.count(chuoi24)
print("số lần trùng", chuoi24, "=", dem_chuoi)

# 39. Write a  Python program to reverse a string.
chuoi25=input("nhập một chuỗi:")
dao_nguoc=chuoi25[::-1]
print("chuỗi đảo ngược là:",dao_nguoc)

# 40. Write a Python program to reverse words in a string.
chuoi26=input("nhập một chuỗi:").split()
print(" ".join(chuoi26[::-1]))

# 41. Write a  Python program to strip a set of characters from a string.
chuoi24=input("nhập một chuỗi:")
ki_tu3=input("nhập kí tự muốn xóa:")
chuoi_moi12=chuoi24.strip(ki_tu3)
print(chuoi_moi12)

# 42. Write a Python program to count repeated characters in a string.
chuoi25=input("nhập một chuỗi:")
lap=""
for i in chuoi25:
  if i not in lap:
      dem=chuoi25.count(i)
      if dem>1:
          print(i, dem)
  lap+=i

# 43. Write a Python program to print the square and cube symbols in the area of a rectangle and
# the volume of a cylinder.
chieu_rong=float(input("nhập chiều rộng hcn:"))
chieu_dai=float(input("nhập chiều dài hcn:"))
do_cao=float(input("nhập chiều cao hình trụ:"))
ban_kinh=float(input("nhập bán kính hình trụ:"))
dien_tich=chieu_rong * chieu_dai
the_tich=math.pi * (ban_kinh**2) * do_cao
print(f"diện tích hcn= {chieu_rong} * {chieu_dai} = {dien_tich}cm\u00b2")
print(f"thể tích hình trụ= {math.pi:.2f} * {ban_kinh**2} * {do_cao} = {the_tich:.2f}cm\u00b3")

# 44. Write a  Python program to print the index of a character in a string.
chuoi26=input("nhập một chuỗi:")
for i in range(len(chuoi26)):
    print(f"chữ {chuoi26[i]} xuất hiện ở vị trí {i}")

# 45. Write a  Python program to check whether a string contains all letters of the alphabet.
chuoi27=input("nhập một chuỗi:").lower()
alphabet=string.ascii_lowercase
ket_qua8=True
for i in alphabet:
    if i not in chuoi27:
        ket_qua8=False
        break
print(ket_qua8)

# 46. Write a Python program to convert a given string into a list of words.
chuoi27=input("nhập một chuỗi:").split()
print(chuoi27)

# 47. Write a  Python program to lowercase the first n characters in a string.
chuoi28=input("nhập một chuỗi:")
ki_tu4=int(input("nhập số kí tự muốn lowercase:"))
ket_qua8=chuoi28[:ki_tu4].lower() + chuoi28[ki_tu4:]
print(ket_qua8)

# 48. Write a Python program to swap commas and dots in a string.
chuoi29=input("nhập một chuỗi:")
chuoi29=chuoi29.replace(",","#")
chuoi29=chuoi29.replace(".",",")
chuoi29=chuoi29.replace("#",".")
print(chuoi29)

# 49. Write a Python program to count and display vowels in text.
chuoi29=input("nhập một chuỗi:")
nguyen_am="aoeuiAOEUI"
dem=0
for ki_tu in chuoi29:
  if ki_tu in nguyen_am:
      dem+=1
      print(ki_tu,end=" ")
print(f"\nsố nguyên âm là: {dem}")

# 50. Write a Python program to split a string on the last occurrence of the delimiter.
chuoi29=input("nhập một chuỗi:")
ki_tu5=input("nhập kí tự muốn tách:")
E=max(chuoi29.rfind(k) for k in ki_tu5)
if E !=1:
    chuoi_moi13=chuoi29[:E]+", "+chuoi29[E+1:]
    print(chuoi_moi13)
else:
    print(chuoi29)

# 51. Write a  Python program to find the first non-repeating character in a given string.
chuoi30=input("nhập một chuỗi:")
for i in chuoi30:
    if chuoi30.count(i)==1:
        print("chữ đầu tiên:",i)
        break

# 52. Write a Python program to print all permutations with a given repetition number of characters
# of a given string.
chuoi31=input("nhập một chuỗi:")
so9=int(input("nhập số kí tự trong hoán vị:"))
hoan_vi=product(chuoi31, repeat=so9)
for i in hoan_vi:
    print("".join(i))

# 53. Write a Python program to find the first repeated character in a given string.
chuoi31=input("nhập một chuỗi:")
for i in chuoi31:
    if chuoi31.count(i)>1:
        print("chữ bị lặp đầu tiên:",i)
        break