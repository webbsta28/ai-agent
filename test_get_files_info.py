from functions.get_files_info import get_files_info

print("Result for current directory:")
print(f"    {get_files_info("calculator", ".")}")
print(f"    {get_files_info("calculator", "pkg")}")
print(f"    {get_files_info("calculator", "/bin")}")
print(f"    {get_files_info("calculator", "../")}")
