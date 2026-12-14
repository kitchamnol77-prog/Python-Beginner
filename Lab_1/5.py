total_seconds = int(input("Enter video duration in second: "))
minutes = total_seconds // 60

seconds = total_seconds % 60
print(f"Duration:{minutes} mintes and {seconds} seconds")