class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        # cars = []
        # for i in range(len(speed)):
        #     cars.append((position[i], speed[i]))

        cars = [(p,s) for p,s in zip(position, speed)]
        
        cars.sort(reverse = True)

        stack = []
        for pos, spd in cars:
            time = (target - pos) / spd

            if not stack or stack[-1] < time:
                stack.append(time)
        
        return len(stack)