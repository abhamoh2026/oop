    from gym import Gym
from members import RegularMember, VipMember


def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print(" خطأ: يجب إدخال رقم صحيح. حاول مرة أخرى.")


def read_bool(prompt):
    while True:
        ans = input(prompt).strip().lower()
        if ans in ("y", "yes", "نعم", "1"):
            return True
        if ans in ("n", "no", "لا", "0"):
            return False
        print(" الرجاء إدخال (y/n).")


def add_new_member(gym):
    print("\nإضافة عضو جديد")
    print("1) عضو عادي (Regular)")
    print("2) عضو مميز (VIP)")

    choice = read_int("اختر النوع: ")

    try:
        name = input("الاسم: ")
        age = read_int("العمر: ")
        months = read_int("عدد الأشهر: ")

        if choice == 1:
            member = RegularMember(name, age, months)
        elif choice == 2:
            trainer = read_bool("هل لديه مدرب خاص؟ (y/n): ")
            member = VipMember(name, age, months, trainer)
        else:
            print(" نوع غير صالح.")
            return

        gym.add_member(member)

    except ValueError as e:
        print(f" خطأ في البيانات: {e}")
    except Exception as e:
        print(f" خطأ غير متوقع: {e}")


def show_details(gym):
    mid = read_int("\nأدخل رقم العضو: ")
    member = gym.find_member(mid)
    if member:
        print(member)
    else:
        print(f" لا يوجد عضو برقم {mid}")


def calculate_member_fees(gym):
    mid = read_int("\nأدخل رقم العضو: ")
    member = gym.find_member(mid)
    if member:
        print(f"\n رسوم العضو {member.name} ({member.member_type()}): "
              f"{member.calculate_fees():.2f}$")
    else:
        print(f" لا يوجد عضو برقم {mid}")


def delete_member_menu(gym):
    mid = read_int("\nأدخل رقم العضو للحذف: ")
    gym.delete_member(mid)


def confirm_exit(gym):
    print("\n" + "=" * 50)
    print(" هل تبغى تحفظ البيانات قبل الخروج؟")
    print("=" * 50)
    print("1) نعم — احفظ واخرج")
    print("2) لا — اخرج بدون حفظ")
    print("3) إلغاء — ارجع للقائمة")
    print("=" * 50)
    choice = read_int("اختر: ")
    if choice == 1:
        gym.save_data()
        print("\nوداعاً! تم حفظ البيانات بنجاح.")
        return True
    elif choice == 2:
        # ← تحذير ثاني
        print("\n تحذير: أي تعديلات جديدة لم تُحفظ سوف تضيع!")
        confirm = input("هل أنت متأكد؟ (y/n): ").strip().lower()
        if confirm in ("y", "yes", "1", "نعم"):
            print("\n وداعاً! (بدون حفظ)")
            return True
        else:
            print(" تم الإلغاء — رجعنا للقائمة.")
            return False
    else:
        print(" تم الإلغاء — رجعنا للقائمة.")
        return False


def main_menu():
    gym = Gym()

    while True:
        print("\n" + "=" * 50)
        print("      نظام إدارة النادي الرياضي")
        print("=" * 50)
        print("1) إضافة عضو جديد")
        print("2) عرض جميع الأعضاء")
        print("3) عرض تفاصيل عضو (بحث)")
        print("4) حساب رسوم عضو")
        print("5) تعديل بيانات عضو")
        print("6) حذف عضو")
        print("7) حفظ البيانات")
        print("8) الخروج")
        print("=" * 50)
        choice = read_int("اختر رقم العملية: ")
        try:
            if choice == 1:
                add_new_member(gym)
            elif choice == 2:
                gym.show_all_members()
            elif choice == 3:
                show_details(gym)
            elif choice == 4:
                calculate_member_fees(gym)
            elif choice == 5:
                update_member_menu(gym)
            elif choice == 6:
                delete_member_menu(gym)
            elif choice == 7:
                gym.save_data()
            elif choice == 8:

                if confirm_exit(gym):
                    break
            else:
                print(" اختيار غير صالح. اختر من 1 إلى 8.")
        except Exception as e:
            print(f" حدث خطأ: {e}")


if __name__ == "__main__":
    main_menu()
