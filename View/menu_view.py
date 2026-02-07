"""
MenuView - View สำหรับแสดงเมนูหลักของระบบ

คลาสนี้รับผิดชอบการแสดงเมนูหลักและรับ input จากผู้ใช้
"""
import sys
import os
from View.base_view import BaseView


class MenuView(BaseView):
    """
    View สำหรับแสดงเมนูหลักของโปรแกรม
    
    สืบทอดจาก BaseView เพื่อใช้งาน methods พื้นฐาน
    
    Methods:
        main_menu(current_user): แสดงเมนูหลักและรับตัวเลือก
    """
    
    def main_menu(self, current_user):
        """
        แสดงเมนูหลักของโปรแกรม
        
        Args:
            current_user: dict ข้อมูลผู้ใช้ปัจจุบัน หรือ None ถ้ายังไม่ login
            
        Returns:
            str: ตัวเลือกที่ผู้ใช้พิมพ์
        """
        # ตั้งค่า encoding สำหรับ Windows เพื่อรองรับภาษาไทย
        if os.name == 'nt':
            try:
                sys.stdout.reconfigure(encoding='utf-8')
            except AttributeError:
                pass
        
        role = current_user['role'] if current_user else 'Guest'
        print(f"\nผู้ใช้งานปัจจุบัน: {role}")
        print("1. ดูรายการคำสัญญาทั้งหมด (All Promises)")
        print("2. ดูรายชื่อนักการเมือง (Politician Profiles)")
        print("3. ดูแคมเปญการเลือกตั้ง (Campaigns)")
        print("4. เข้าสู่ระบบ / ออกจากระบบ (Login/Logout)")
        print("0. ออกจากโปรแกรม")
        return input("เลือกเมนู: ")