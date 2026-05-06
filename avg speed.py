s1=int(input("enter first cyclist speed"))
s2=int(input("enter second cyclist speed"))
s3=int(input("enter third cyclist speed"))
avg=(s1+s2+s3)/3
print("average speed is",avg)
if s1<avg:
    print("first cylist speed up")
if s2<avg:
    print("second cylist speed up")
if s3<avg:
    print("third cylist speed up")    