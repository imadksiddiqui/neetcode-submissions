class Solution:
    def compress(self, chars: list[str]) -> int:
        l, r = 0, 0
        write = 0

        while r < len(chars):
            count = 0
            while r < len(chars) and chars[l] == chars[r]:
                count += 1
                r += 1

            chars[write] = chars[l]
            write += 1

            if count != 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1
            l = r

        return write