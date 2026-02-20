items=['apple', 'banana', 'orange','apple','mango']
n=len(items)
unique_items=set()

for item  in items:

              if item in unique_items: # Check for duplicates
                  print(f"{item} is duplicated")
                  break # Stop checking after the first duplicate
              unique_items.add(item) # Add the item to the set