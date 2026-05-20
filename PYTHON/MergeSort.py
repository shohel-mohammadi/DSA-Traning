class Mergesorts:

    def mergesort(self, arr):

        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2

        arr1 = arr[:mid]
        arr2 = arr[mid:]

        arr1 = self.mergesort(arr1)
        arr2 = self.mergesort(arr2)

        arr3 = []

        i = 0
        j = 0

        while i < len(arr1) and j < len(arr2):
            if arr1[i] < arr2[j]:
                arr3.append(arr1[i])
                i += 1
            else:
                arr3.append(arr2[j])
                j += 1

        # Remaining elements
        while i < len(arr1):
            arr3.append(arr1[i])
            i += 1

        while j < len(arr2):
            arr3.append(arr2[j])
            j += 1

        return arr3


if __name__ == "__main__":

    obj = Mergesorts()

    arr1 = [11, 22, 12, 24, 34, 15]

    ans = obj.mergesort(arr1)

    print("Sorted Array:", ans)