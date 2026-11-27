import json
import os
from members import Members, RegularMember, VipMember


class Gym:
    DATA_FILE = "data.json"  # اسم ملف التخزين

    def __init__(self):
        self.members = []  # قائمة كل الأعضاء
        self.load_data()  # نحاول نحمّل البيانات عند البداية

    def add_member(self, member):
        """إضافة عضو جديد إلى القائمة."""
        self.members.append(member)
        print(f" تم إضافة العضو {member.name} برقم {member.member_id}")

    def show_all_members(self):
        """عرض كل الأعضاء."""
        if not self.members:
            print(" لا يوجد أعضاء مسجلين حالياً.")
            return

        print(f"\n عدد الأعضاء: {len(self.members)}")
        print("=" * 40)
        for m in self.members:
            print(m)
            print("-" * 40)

    def find_member(self, member_id):

        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    def delete_member(self, member_id):

        member = self.find_member(member_id)
        if member:
            self.members.remove(member)
            print(f" تم حذف العضو {member.name}")
            return True
        print(f" لا يوجد عضو برقم {member_id}")
        return False

    def update_member(self, member_id):

        member = self.find_member(member_id)
        if not member:
            print(f" لا يوجد عضو برقم {member_id}")
            return False
        print(f"\n تعديل بيانات العضو: {member.name}")
        print("(اترك الحقل فارغاً لو ما تبغى تعدّله)")
        # --- تعديل الاسم ---
        new_name = input(f"الاسم الجديد [{member.name}]: ").strip()
        if new_name:
            try:
                member.name = new_name
                print(" تم تعديل الاسم")
            except ValueError as e:
                print(f"️ لم يتم تعديل الاسم: {e}")
        # --- تعديل العمر ---
        new_age = input(f"العمر الجديد [{member.age}]: ").strip()
        if new_age:
            try:
                member.age = int(new_age)
                print(" تم تعديل العمر")
            except ValueError:
                print(" العمر يجب أن يكون رقماً صحيحاً. لم يتم التعديل.")
        # --- تعديل عدد الأشهر ---
        new_months = input(f"عدد الأشهر الجديد [{member.months}]: ").strip()
        if new_months:
            try:
                member.months = int(new_months)
                print(" تم تعديل عدد الأشهر")
            except ValueError:
                print(" عدد الأشهر يجب أن يكون رقماً صحيحاً. لم يتم التعديل.")
        # --- تعديل المدرب الخاص (فقط لـ VIP) ---
        if isinstance(member, VipMember):
            current = "نعم" if member.has_personal_trainer else "لا"
            new_trainer = input(
                f"هل لديه مدرب خاص؟ (y/n) [{current}]: "
            ).strip().lower()
            if new_trainer in ("y", "yes", "1", "نعم"):
                member.has_personal_trainer = True
                print(" تم تفعيل المدرب الخاص")
            elif new_trainer in ("n", "no", "0", "لا"):
                member.has_personal_trainer = False
                print(" تم إلغاء المدرب الخاص")
        print(f"\n تم تحديث بيانات العضو {member.name} بنجاح")
        return True

    def save_data(self):

        try:
            data = [m.to_dict() for m in self.members]  # ← Polymorphism!
            with open(self.DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)

            if self.members:
                Members._next_id = max(m.member_id for m in self.members) + 1

            print(f" تم حفظ {len(self.members)} عضو في {self.DATA_FILE}")
        except Exception as e:
            print(f" خطأ في الحفظ: {e}")

    def load_data(self):

        if not os.path.exists(self.DATA_FILE):
            print(" لا يوجد ملف بيانات سابق، سيتم إنشاء واحد جديد.")
            return

        try:
            with open(self.DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.members = []
            for item in data:
                member = self._dict_to_member(item)
                if member:
                    self.members.append(member)

            if self.members:
                Members._next_id = max(m.member_id for m in self.members) + 1

            print(f" تم تحميل {len(self.members)} عضو من الملف.")
        except json.JSONDecodeError:
            print(" ملف البيانات تالف، سيتم البدء من جديد.")
        except Exception as e:
            print(f" خطأ في التحميل: {e}")

    def _dict_to_member(self, item):

        try:
            mtype = item.get("type")
            member_id = item.get("member_id")

            if mtype == "RegularMember":
                member = RegularMember(
                    item["name"], item["age"], item["months"]
                )
            elif mtype == "VipMember":
                member = VipMember(
                    item["name"], item["age"], item["months"],
                    item.get("has_personal_trainer", False)
                )
            else:
                print(f" نوع غير معروف: {mtype}")
                return None

            # نحافظ على رقم العضو الأصلي
            member._member_id = member_id
            return member

        except (KeyError, ValueError) as e:
            print(f" بيانات عضو غير صالحة: {e}")
            return None
