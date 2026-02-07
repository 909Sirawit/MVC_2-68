"""
AuthView - View สำหรับการยืนยันตัวตน (Authentication)

คลาสนี้รับผิดชอบการแสดงหน้าจอ login และรับ input username/password
"""
from View.base_view import BaseView


class AuthView(BaseView):
    """
    View สำหรับระบบ Authentication
    
    สืบทอดจาก BaseView เพื่อใช้งาน methods พื้นฐาน
    
    Methods:
        login_screen(): แสดงหน้า login และรับ username/password
    """
    
    def login_screen(self):
        """
        แสดงหน้าจอเข้าสู่ระบบ
        
        Returns:
            tuple: (username, password) ที่ผู้ใช้กรอก
        """
        self.show_header("เข้าสู่ระบบ")
        print("(Hint: admin/1234, user/1234)")
        username = input("Username: ")
        password = input("Password: ")
        return username, password