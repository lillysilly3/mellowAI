from functions.get_files_info import get_files_info


def run_tests():
    print("Result for current directory:")
    print("  " + get_files_info("calculator", ".").replace("\n", "\n  "))
    
    print("Result for 'pkg' directory:")
    print("  " + get_files_info("calculator", "pkg").replace("\n", "\n  "))
    
    print("Result for '/bin' directory:")
    print("  " + get_files_info("calculator", "/bin").replace("\n", "\n  "))
    
    print("Result for '../' directory:")
    print("  " + get_files_info("calculator", "../").replace("\n", "\n  "))

if __name__ == "__main__":
    run_tests()