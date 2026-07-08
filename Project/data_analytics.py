import numpy as np


class DataAnalytics:

    def __init__(self):
        print("\nWelcome to NumPy Data Analytics System")

    # -----------------------------
    # Private Method
    # -----------------------------
    def __display_array(self, array):
        print("\nArray:")
        print(array)

    # -----------------------------
    # Class Method
    # -----------------------------
    @classmethod
    def project_info(cls):
        print("\nPR 8 - NumPy Analyzer")
        print("Object-Oriented Programming with NumPy")

    # -----------------------------
    # Static Method
    # -----------------------------
    @staticmethod
    def developer():
        print("\nDeveloper: Premsagar Meena")

    # -----------------------------
    # 1D Array
    # -----------------------------
    def create_1d_array(self):
        arr = np.array([10, 20, 30, 40, 50])
        self.__display_array(arr)

    # -----------------------------
    # 2D Array
    # -----------------------------
    def create_2d_array(self):
        arr = np.array([[1, 2, 3],
                        [4, 5, 6]])
        self.__display_array(arr)

    # -----------------------------
    # 3D Array
    # -----------------------------
    def create_3d_array(self):
        arr = np.array([
            [[1, 2], [3, 4]],
            [[5, 6], [7, 8]]
        ])
        self.__display_array(arr)

        # -----------------------------
    # Indexing
    # -----------------------------
    def indexing(self):
        arr = np.array([10, 20, 30, 40, 50])

        print("\nArray:", arr)
        print("First Element:", arr[0])
        print("Last Element:", arr[-1])

    # -----------------------------
    # Slicing
    # -----------------------------
    def slicing(self):
        arr = np.array([10, 20, 30, 40, 50])

        print("\nArray:", arr)
        print("Slice (1:4):", arr[1:4])

    # -----------------------------
    # Combine Arrays
    # -----------------------------
    def combine_arrays(self):
        arr1 = np.array([1, 2, 3])
        arr2 = np.array([4, 5, 6])

        combined = np.concatenate((arr1, arr2))

        print("\nCombined Array:")
        print(combined)

    # -----------------------------
    # Split Array
    # -----------------------------
    def split_array(self):
        arr = np.array([10, 20, 30, 40, 50, 60])

        split = np.array_split(arr, 3)

        print("\nSplit Arrays:")
        print(split)

    # -----------------------------
    # Addition
    # -----------------------------
    def addition(self):
        arr1 = np.array([1, 2, 3])
        arr2 = np.array([4, 5, 6])

        print("\nAddition:")
        print(arr1 + arr2)

    # -----------------------------
    # Subtraction
    # -----------------------------
    def subtraction(self):
        arr1 = np.array([10, 20, 30])
        arr2 = np.array([1, 2, 3])

        print("\nSubtraction:")
        print(arr1 - arr2)

    # -----------------------------
    # Multiplication
    # -----------------------------
    def multiplication(self):
        arr1 = np.array([1, 2, 3])
        arr2 = np.array([4, 5, 6])

        print("\nMultiplication:")
        print(arr1 * arr2)

    # -----------------------------
    # Division
    # -----------------------------
    def division(self):
        arr1 = np.array([10, 20, 30])
        arr2 = np.array([2, 4, 5])

        print("\nDivision:")
        print(arr1 / arr2)

    # -----------------------------
    # Dot Product
    # -----------------------------
    def dot_product(self):
        arr1 = np.array([1, 2, 3])
        arr2 = np.array([4, 5, 6])

        print("\nDot Product:")
        print(np.dot(arr1, arr2))

    # -----------------------------
    # Matrix Multiplication
    # -----------------------------
    def matrix_multiplication(self):
        arr1 = np.array([[1, 2], [3, 4]])
        arr2 = np.array([[5, 6], [7, 8]])

        print("\nMatrix Multiplication:")
        print(np.matmul(arr1, arr2))

        # -----------------------------
    # Search
    # -----------------------------
    def search_array(self):
        arr = np.array([10, 20, 30, 40, 50])

        value = int(input("Enter value to search: "))

        result = np.where(arr == value)

        if result[0].size > 0:
            print("Value found at index:", result[0][0])
        else:
            print("Value not found.")

    # -----------------------------
    # Sort
    # -----------------------------
    def sort_array(self):
        arr = np.array([50, 10, 40, 20, 30])

        print("\nOriginal Array:", arr)
        print("Sorted Array:", np.sort(arr))

    # -----------------------------
    # Filter
    # -----------------------------
    def filter_array(self):
        arr = np.array([10, 20, 30, 40, 50])

        print("\nElements greater than 25:")
        print(arr[arr > 25])

    # -----------------------------
    # Statistics
    # -----------------------------
    def statistics(self):
        arr = np.array([10, 20, 30, 40, 50])

        print("\nSum:", np.sum(arr))
        print("Mean:", np.mean(arr))
        print("Median:", np.median(arr))
        print("Standard Deviation:", np.std(arr))
        print("Variance:", np.var(arr))
        print("Minimum:", np.min(arr))
        print("Maximum:", np.max(arr))
        print("50th Percentile:", np.percentile(arr, 50))

        arr2 = np.array([15, 25, 35, 45, 55])

        print("Correlation Coefficient:")
        print(np.corrcoef(arr, arr2))