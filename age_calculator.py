from datetime import datetime

def calculate_age(birth_date_str):
    """
    Calculate exact age in years, months, days, hours, minutes, and seconds
    Input format: YYYY-MM-DD or DD-MM-YYYY
    """
    try:
        # Try parsing with YYYY-MM-DD format first
        try:
            birth_date = datetime.strptime(birth_date_str, "%Y-%m-%d")
        except ValueError:
            # Try DD-MM-YYYY format
            birth_date = datetime.strptime(birth_date_str, "%d-%m-%Y")
        
        # Get current date and time
        now = datetime.now()
        
        # Check if birth date is in the future
        if birth_date > now:
            print("❌ ত্রুটি: জন্মের তারিখ ভবিষ্যতের হতে পারে না!")
            return
        
        # Calculate years, months, days
        years = now.year - birth_date.year
        months = now.month - birth_date.month
        days = now.day - birth_date.day
        
        # Adjust if day hasn't occurred this month
        if days < 0:
            months -= 1
            # Get days in previous month
            if now.month == 1:
                prev_month_days = 31
            else:
                prev_month_days = (datetime(now.year, now.month, 1) - 
                                  datetime(now.year, now.month - 1, 1)).days
            days += prev_month_days
        
        # Adjust if birthday hasn't occurred this year
        if months < 0:
            years -= 1
            months += 12
        
        # Calculate total hours, minutes, seconds
        time_diff = now - birth_date
        
        total_seconds = int(time_diff.total_seconds())
        total_minutes = total_seconds // 60
        total_hours = total_minutes // 60
        total_days = time_diff.days
        
        remaining_seconds = total_seconds % 60
        remaining_minutes = (total_seconds // 60) % 60
        remaining_hours = (total_seconds // 3600) % 24
        
        # Display results
        print("\n" + "="*50)
        print("🎂 বয়স ক্যালকুলেটর - জন্মের তারিখ থেকে বর্তমান সময় পর্যন্ত")
        print("="*50)
        print(f"জন্মের তারিখ: {birth_date.strftime('%d-%m-%Y, %A')}")
        print(f"বর্তমান সময়: {now.strftime('%d-%m-%Y, %A %H:%M:%S')}")
        print("="*50)
        
        print(f"\n📊 বয়স:")
        print(f"   • {years} বছর, {months} মাস, {days} দিন")
        
        print(f"\n⏱️  মোট সময়:")
        print(f"   • {total_days:,} দিন")
        print(f"   • {total_hours:,} ঘন্টা")
        print(f"   • {total_minutes:,} মিনিট")
        print(f"   • {total_seconds:,} সেকেন্ড")
        
        print(f"\n🕐 বিস্তারিত:")
        print(f"   • {years} বছর")
        print(f"   • {months} মাস")
        print(f"   • {days} দিন")
        print(f"   • {remaining_hours} ঘন্টা")
        print(f"   • {remaining_minutes} মিনিট")
        print(f"   • {remaining_seconds} সেকেন্ড")
        
        print("\n" + "="*50 + "\n")
        
    except ValueError:
        print("❌ ত্রুটি: তারিখের ফরম্যাট ভুল!")
        print("সঠিক ফরম্যাট: YYYY-MM-DD (যেমন: 1990-05-15)")
        print("বা: DD-MM-YYYY (যেমন: 15-05-1990)")

def main():
    print("\n🎂 বয়স ক্যালকুলেটরে স্বাগতম! 🎂\n")
    
    while True:
        birth_date = input("আপনার জন্মের তারিখ লিখুন (YYYY-MM-DD): ").strip()
        
        if birth_date.lower() == 'exit':
            print("\nধন্যবাদ! আবার দেখা হবে। 👋")
            break
        
        if birth_date:
            calculate_age(birth_date)
        else:
            print("❌ দয়া করে একটি বৈধ তারিখ লিখুন।\n")

if __name__ == "__main__":
    main()
