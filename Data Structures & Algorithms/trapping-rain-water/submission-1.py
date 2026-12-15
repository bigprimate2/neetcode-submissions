class Solution:
    def trap(self, height: List[int]) -> int:
        #two pointers
        right = 1
        left = 0

        #Volume
        water = 0

        while right < len(height):
            while right < len(height) and height[right] < height[left] :
                right += 1
                if right == len(height):
                    break
            print(left, right)
            if right == len(height):
                break
            water += (abs(right - left - 1) * min(height[right], height[left])) - sum(height[left + 1:right])
            print(water)
            left = right
            right += 1

        r = len(height) - 1
        l = r - 1
        while l >= left:
            while l >= left and height[l] < height[r]:
                l -= 1

            if l < left:
                break

            water += (r - l - 1) * min(height[l], height[r]) - sum(height[l + 1:r])
            r = l
            l -= 1

        return water