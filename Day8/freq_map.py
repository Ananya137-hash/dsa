# store frequency in dictionary

def frequency_map(nums):
        freq_map=dict() #using dictionary to store frequency
        for num in nums:
            if num in freq_map:  # Check if num is already in freq_map
                freq_map[num] += 1 # Increment the frequency count
            else:
                freq_map[num] = 1
        print("Frequency map:", freq_map)
        print('length of frequency map:', len(freq_map))
        print('Total frequency of all numbers:', sum(freq_map.values()))
        print('frequency map of 1 is:', freq_map.get(1))

        return freq_map

#nums=list(map(int,input("Enter numbers separated by space: ").split())) # Get user input
nums=[5,6,7,7,1,9,1,9,1,5,1,1]
print(frequency_map(nums)) # Call the function and print the result