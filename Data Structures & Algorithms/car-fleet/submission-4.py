class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position,speed))
        cars.sort()
        stack = []

        for car in cars:
            time = (target - car[0])/car[1]
            while stack and stack[-1] < time:
                stack.pop()
            if not stack or stack[-1] > time:
                stack.append(time)

        return len(stack)

