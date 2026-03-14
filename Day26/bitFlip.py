
def bitflip(start,goal):
              ans= start^goal
              count =0
              for i in range(0,32):
                      if ans&(1<<i)!=0:
                              count+=1
              return count 









start=9
goal=8
print(bitflip(start,goal))