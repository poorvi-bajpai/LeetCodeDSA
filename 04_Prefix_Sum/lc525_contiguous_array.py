def findMaxLength(nums):
        p=[0]*len(nums)
        seen={0:-1}
        maxlen=0
        for i in range (len(nums)):
            val=-1 if nums[i]==0 else 1 
            if i==0:
                p[0]=val
            else:
                p[i]=p[i-1]+val
            if p[i] in seen :
                maxlen=max(maxlen,i-seen[p[i]])
            else:
                seen[p[i]]=i
        return maxlen
print (findMaxLength([0,1])) # Output: 2
print (findMaxLength([0,1,0])) # Output: 2
print (findMaxLength([0,1,0,1,1,1,0,0])) # Output: 8
