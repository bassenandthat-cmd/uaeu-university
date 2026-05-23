"""
برنامج استعادة مجموعة طلاب جامعة الإمارات
معالجة ملف VCARD وإعادة إنشاء المجموعة
"""

import re
import json
from datetime import datetime
from typing import List, Dict


class VCardParser:
    """معالج ملفات VCARD"""
    
    @staticmethod
    def parse_vcard_text(vcard_text: str) -> List[Dict]:
        """تحليل نص VCARD واستخراج البيانات"""
        
        contacts = []
        # تقسيم إلى عدة VCARDs
        vcard_blocks = vcard_text.strip().split('END:VCARD')
        
        for block in vcard_blocks:
            if not block.strip():
                continue
                
            block = block + 'END:VCARD'
            
            # استخراج الاسم
            name_match = re.search(r'FN:(.*)', block)
            name = name_match.group(1).strip() if name_match else "Unknown"
            
            # استخراج الهاتف
            phone_match = re.search(r'TEL;TYPE=CELL:(.*)', block)
            phone = phone_match.group(1).strip() if phone_match else ""
            
            if phone:
                contacts.append({
                    "name": name,
                    "phone": phone,
                    "number": len(contacts) + 1
                })
        
        return contacts


class GroupRecoveryManager:
    """مدير استعادة المجموعة"""
    
    def __init__(self):
        self.contacts: List[Dict] = []
        self.group_name = "مجموعة طلاب جامعة الإمارات 📚"
        self.group_description = "مجموعة تعاون الطلاب - جامعة الإمارات الوطنية"
        
    def load_from_vcard(self, vcard_text: str) -> int:
        """تحميل جهات الاتصال من VCARD"""
        parser = VCardParser()
        self.contacts = parser.parse_vcard_text(vcard_text)
        return len(self.contacts)
    
    def get_phone_list(self) -> List[str]:
        """الحصول على قائمة الهواتف"""
        return [contact["phone"] for contact in self.contacts]
    
    def print_recovery_guide(self) -> str:
        """طباعة دليل استعادة المجموعة"""
        
        guide = f"""
╔═══════════════════════════════════════════════════════════════════════════╗
║                     دليل استعادة مجموعة الطلاب                           ║
╠═══════════════════════════════════════════════════════════════════════════╣
║                                                                           ║
║  📊 معلومات المجموعة:                                                    ║
║  ├─ الاسم: {self.group_name:<60} ║
║  ├─ الوصف: {self.group_description:<58} ║
║  ├─ عدد الأعضاء: {len(self.contacts):<60} ║
║  └─ تاريخ الاسترجاع: {datetime.now().strftime('%Y-%m-%d %H:%M:%S'):<50} ║
║                                                                           ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ ✅ خطوات إعادة الإنشاء:                                                   ║
║                                                                           ║
║ الطريقة 1️⃣: إنشاء يدوي (للمجموعات الصغيرة)                              ║
║  1. افتح WhatsApp                                                       ║
║  2. اضغط على "+" ← "مجموعة جديدة"                                      ║
║  3. أضف الأعضاء التالين:                                                ║
║  4. ضع اسم المجموعة: {self.group_name:<44} ║
║  5. أضف الوصف: {self.group_description:<47} ║
║  6. اضغط ✓                                                              ║
║                                                                           ║
║ الطريقة 2️⃣: استيراد سريع (الأفضل لمجموعة كبيرة)                         ║
║  1. اذهب إلى الإعدادات ← الحسابات ← جهات الاتصال                        ║
║  2. استورد ملف الـ VCard المرفق                                         ║
║  3. ثم أنشئ المجموعة وأضف الجهات                                        ║
║                                                                           ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ 👥 قائمة الأعضاء ({len(self.contacts)} عضو):                              ║
║───────────────────────────────────────────────────────────────────────────║
"""
        
        # إضافة الأعضاء في أعمدة
        for i, contact in enumerate(self.contacts, 1):
            guide += f"║ {i:3d}. {contact['phone']:<20} | {contact['name']:<49} ║\n"
        
        guide += f"""║                                                                           ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ 💡 نصائح مهمة:                                                           ║
║                                                                           ║
║  • يمكنك نسخ قائمة الأرقام أدناه والصقها في واتساب مباشرة              ║
║  • استخدم خدمة البث (Broadcast) لإرسال رسالة لجميع الأعضاء            ║
║  • احفظ هذا التقرير كنسخة احتياطية                                     ║
║                                                                           ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ 📋 قائمة الأرقام (للنسخ واللصق):                                        ║
║───────────────────────────────────────────────────────────────────────────║
"""
        
        # قائمة الأرقام المفصولة بفواصل
        phone_list = ", ".join(self.get_phone_list())
        
        # تقسيم القائمة إلى أسطر
        phones_per_line = 3
        for i in range(0, len(self.contacts), phones_per_line):
            line_phones = self.contacts[i:i+phones_per_line]
            line_text = "  |  ".join([c["phone"] for c in line_phones])
            guide += f"║ {line_text:<73} ║\n"
        
        guide += f"""║                                                                           ║
╠═══════════════════════════════════════════════════════════════════════════╣
║ ✨ تم إنشاء التقرير بنجاح!                                              ║
╚═══════════════════════════════════════════════════════════════════════════╝
"""
        
        return guide
    
    def export_as_json(self) -> str:
        """تصدير البيانات كـ JSON"""
        data = {
            "group_name": self.group_name,
            "group_description": self.group_description,
            "created_at": datetime.now().isoformat(),
            "total_members": len(self.contacts),
            "members": self.contacts
        }
        return json.dumps(data, ensure_ascii=False, indent=2)
    
    def export_as_csv(self) -> str:
        """تصدير البيانات كـ CSV"""
        csv_data = "الرقم,الاسم,الهاتف\n"
        for contact in self.contacts:
            csv_data += f"{contact['number']},{contact['name']},{contact['phone']}\n"
        return csv_data
    
    def export_as_txt(self) -> str:
        """تصدير البيانات كـ نص"""
        txt_data = f"مجموعة: {self.group_name}\n"
        txt_data += f"الوصف: {self.group_description}\n"
        txt_data += f"عدد الأعضاء: {len(self.contacts)}\n"
        txt_data += f"التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        txt_data += "=" * 70 + "\n\n"
        txt_data += "قائمة الأعضاء:\n"
        txt_data += "-" * 70 + "\n"
        for contact in self.contacts:
            txt_data += f"{contact['number']:3d}. {contact['name']:<30} {contact['phone']}\n"
        return txt_data
    
    def create_whatsapp_link(self) -> str:
        """إنشاء رابط واتساب للمجموعة"""
        phones = self.get_phone_list()
        phone_string = ",".join([phone.replace("+", "") for phone in phones[:10]])
        return f"https://wa.me/?text=مرحباً بكم في مجموعة الطلاب"
    
    def save_to_file(self, filename: str, content: str) -> bool:
        """حفظ المحتوى في ملف"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except:
            return False


# ════════════════════════════════════════════════════════════════════════════
# 🚀 البرنامج الرئيسي
# ════════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    
    # النص الكامل للـ VCARD (سيتم لصقه هنا)
    vcard_data = """BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  1
TEL;TYPE=CELL:+971506031319
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  2
TEL;TYPE=CELL:+971508172080
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  3
TEL;TYPE=CELL:+971561945962
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  4
TEL;TYPE=CELL:+971545044639
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  5
TEL;TYPE=CELL:+971544691389
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  6
TEL;TYPE=CELL:+971558553867
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  7
TEL;TYPE=CELL:+971582684433
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  8
TEL;TYPE=CELL:+971563014136
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  9
TEL;TYPE=CELL:+971562330666
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  10
TEL;TYPE=CELL:+971563331598
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  11
TEL;TYPE=CELL:+971565545443
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  12
TEL;TYPE=CELL:+971559285830
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  13
TEL;TYPE=CELL:+971562693731
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  14
TEL;TYPE=CELL:+971507511571
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  15
TEL;TYPE=CELL:+971542134877
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  16
TEL;TYPE=CELL:+971545166571
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  17
TEL;TYPE=CELL:+971561125270
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  18
TEL;TYPE=CELL:+971588947132
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  19
TEL;TYPE=CELL:+971503117323
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  20
TEL;TYPE=CELL:+971505939373
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  21
TEL;TYPE=CELL:+971562696585
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  22
TEL;TYPE=CELL:+971567088849
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  23
TEL;TYPE=CELL:+971505964964
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  24
TEL;TYPE=CELL:+971503345267
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  25
TEL;TYPE=CELL:+971581400255
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  26
TEL;TYPE=CELL:+971502518250
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  27
TEL;TYPE=CELL:+971547477759
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  28
TEL;TYPE=CELL:+971567220706
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  29
TEL;TYPE=CELL:+971508561014
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  30
TEL;TYPE=CELL:+971562133983
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  31
TEL;TYPE=CELL:+971543353300
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  32
TEL;TYPE=CELL:+971507958239
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  33
TEL;TYPE=CELL:+971503177577
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  34
TEL;TYPE=CELL:+971507809267
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  35
TEL;TYPE=CELL:+971505254268
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  36
TEL;TYPE=CELL:+971544505097
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  37
TEL;TYPE=CELL:+971544792818
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  38
TEL;TYPE=CELL:+971543702513
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  39
TEL;TYPE=CELL:+971547322599
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  40
TEL;TYPE=CELL:+971564200388
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  41
TEL;TYPE=CELL:+971567971799
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  42
TEL;TYPE=CELL:+971501814918
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  43
TEL;TYPE=CELL:+971503688390
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  44
TEL;TYPE=CELL:+971553368944
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  45
TEL;TYPE=CELL:+971502551457
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  46
TEL;TYPE=CELL:+971547111031
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  47
TEL;TYPE=CELL:+971551920058
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  48
TEL;TYPE=CELL:+971544179960
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  49
TEL;TYPE=CELL:+971507271731
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  50
TEL;TYPE=CELL:+971566488856
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  51
TEL;TYPE=CELL:+971522396096
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  52
TEL;TYPE=CELL:+971503394386
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  53
TEL;TYPE=CELL:+971569908787
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  54
TEL;TYPE=CELL:+971507450610
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  55
TEL;TYPE=CELL:+971502159539
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  56
TEL;TYPE=CELL:+971566095939
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  57
TEL;TYPE=CELL:+971564655671
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  58
TEL;TYPE=CELL:+971504834183
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  59
TEL;TYPE=CELL:+971502998706
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  60
TEL;TYPE=CELL:+971504163322
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  61
TEL;TYPE=CELL:+971544077800
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  62
TEL;TYPE=CELL:+971545258150
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  63
TEL;TYPE=CELL:+971501702873
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  64
TEL;TYPE=CELL:+971557830200
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  65
TEL;TYPE=CELL:+971563021237
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  66
TEL;TYPE=CELL:+971504485655
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  67
TEL;TYPE=CELL:+971564634121
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  68
TEL;TYPE=CELL:+971568000999
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  69
TEL;TYPE=CELL:+971503700456
END:VCARD
BEGIN:VCARD
VERSION:3.0
FN:طلبة جامعة الإمارات  70
TEL;TYPE=CELL:+971547830007
END:VCARD"""
    
    # إنشاء مدير الاسترجاع
    manager = GroupRecoveryManager()
    
    # تحميل البيانات من VCARD
    count = manager.load_from_vcard(vcard_data)
    
    print("=" * 80)
    print("🎉 تم تحميل البيانات بنجاح!")
    print(f"✅ عدد الأعضاء المحملين: {count}")
    print("=" * 80)
    
    # طباعة دليل الاسترجاع
    guide = manager.print_recovery_guide()
    print(guide)
    
    # حفظ التقارير
    print("\n📁 حفظ التقارير...")
    
    # حفظ كـ TXT
    txt_content = manager.export_as_txt()
    if manager.save_to_file("group_recovery_guide.txt", txt_content):
        print("✅ تم حفظ التقرير: group_recovery_guide.txt")
    
    # حفظ كـ CSV
    csv_content = manager.export_as_csv()
    if manager.save_to_file("group_members.csv", csv_content):
        print("✅ تم حفظ القائمة: group_members.csv")
    
    # حفظ كـ JSON
    json_content = manager.export_as_json()
    if manager.save_to_file("group_data.json", json_content):
        print("✅ تم حفظ البيانات: group_data.json")
    
    print("\n" + "=" * 80)
    print("✨ انتهى! الآن يمكنك إعادة إنشاء المجموعة باستخدام الأرقام أعلاه")
    print("=" * 80)
