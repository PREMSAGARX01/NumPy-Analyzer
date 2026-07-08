from data_analytics import DataAnalytics


def main():
    obj = DataAnalytics()

    while True:
        print("\n========== NUMPY ANALYZER ==========")
        print("1. Project Information")
        print("2. Developer Information")
        print("3. Create 1D Array")
        print("4. Create 2D Array")
        print("5. Create 3D Array")
        print("6. Indexing")
        print("7. Slicing")
        print("8. Combine Arrays")
        print("9. Split Array")
        print("10. Addition")
        print("11. Subtraction")
        print("12. Multiplication")
        print("13. Division")
        print("14. Dot Product")
        print("15. Matrix Multiplication")
        print("16. Search")
        print("17. Sort")
        print("18. Filter")
        print("19. Statistics")
        print("20. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            DataAnalytics.project_info()

        elif choice == "2":
            DataAnalytics.developer()

        elif choice == "3":
            obj.create_1d_array()

        elif choice == "4":
            obj.create_2d_array()

        elif choice == "5":
            obj.create_3d_array()

        elif choice == "6":
            obj.indexing()

        elif choice == "7":
            obj.slicing()

        elif choice == "8":
            obj.combine_arrays()

        elif choice == "9":
            obj.split_array()

        elif choice == "10":
            obj.addition()

        elif choice == "11":
            obj.subtraction()

        elif choice == "12":
            obj.multiplication()

        elif choice == "13":
            obj.division()

        elif choice == "14":
            obj.dot_product()

        elif choice == "15":
            obj.matrix_multiplication()

        elif choice == "16":
            obj.search_array()

        elif choice == "17":
            obj.sort_array()

        elif choice == "18":
            obj.filter_array()

        elif choice == "19":
            obj.statistics()

        elif choice == "20":
            print("Thank You!")
            break

        else:
            print("Invalid Choice! Please try again.")


if __name__ == "__main__":
    main()