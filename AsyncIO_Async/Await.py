## AsyncIo And Async/Await in python
# Asynchronous programming -it dont need to necessarily wait for something to be compleately done before
# --run other parts of code

import asyncio
import time

async def function1():
    await asyncio.sleep(3)
    print("func1")



async def function2():
    await asyncio.sleep(3)
    print("func2")
async def function3():
    await asyncio.sleep(3)
    print("func3")

async def function4():
    await asyncio.sleep(3)
    print("func4")
async def function5():
    await asyncio.sleep(3)
    print("func5")



async def main():
    #task=asyncio.create_task(function1())
    L= await asyncio.gather(        # another way to shedule tasks concurrently
    function1(),
     function2(),
     function3(),
     function4())
    print(L)


#asyncio.run(main())