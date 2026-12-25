class Solution(object):
    def numberOfSteps( self, num ):
        i=0
        while True:
            if( num%2 == 0 and num!=0):
                num/=2
                i = i+1
            elif( num%2 == 1):
                num-=1
                i = i+1
            else:
                return i

        
