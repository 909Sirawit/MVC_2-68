"""
ElectionController - ตัวควบคุมหลักของระบบติดตามคำสัญญา

คลาสนี้รับผิดชอบการประสานงานระหว่าง Model และ View
และจัดการ flow การทำงานทั้งหมดของโปรแกรม
"""
from Model.model import ElectionModel
from View.menu_view import MenuView
from View.promise_view import PromiseView
from View.auth_view import AuthView
from View.politician_view import PoliticianView
from View.campaign_view import CampaignView


class ElectionController:
    """
    Controller หลักสำหรับระบบติดตามคำสัญญานักการเมือง
    
    จัดการ:
    - การแสดงเมนูและนำทาง
    - การ login/logout
    - การดูและอัปเดตคำสัญญา
    - การดูข้อมูลนักการเมือง
    - การดูแคมเปญการเลือกตั้ง
    
    Attributes:
        model: ElectionModel instance
        menu_view: MenuView สำหรับแสดงเมนู
        promise_view: PromiseView สำหรับแสดงคำสัญญา
        auth_view: AuthView สำหรับ login
        politician_view: PoliticianView สำหรับแสดงนักการเมือง
        campaign_view: CampaignView สำหรับแสดงแคมเปญ
        user: dict ข้อมูลผู้ใช้ปัจจุบัน หรือ None
    """
    
    def __init__(self):
        """เริ่มต้น Controller พร้อม Model และ Views ทั้งหมด"""
        self.model = ElectionModel()
        self.menu_view = MenuView()
        self.promise_view = PromiseView()
        self.auth_view = AuthView()
        self.politician_view = PoliticianView()
        self.campaign_view = CampaignView()
        self.user = None

    def run(self):
        """
        เริ่มต้น main loop ของโปรแกรม
        
        แสดงเมนูหลักและรอรับคำสั่งจากผู้ใช้
        """
        while True:
            choice = self.menu_view.main_menu(self.user)
            
            if choice == '1':
                self.handle_all_promises()
            elif choice == '2':
                self.handle_politicians()
            elif choice == '3':
                self.handle_campaigns()
            elif choice == '4':
                self.handle_login()
            elif choice == '0':
                print("ขอบคุณที่ใช้บริการ")
                break
            else:
                self.menu_view.show_message("กรุณาเลือกเมนูที่ถูกต้อง")

    def handle_login(self):
        """
        จัดการการ login/logout
        
        ถ้า user มีอยู่แล้ว = logout
        ถ้าไม่มี = แสดงหน้า login
        """
        if self.user:
            self.user = None
            self.auth_view.show_message("ออกจากระบบแล้ว")
        else:
            u, p = self.auth_view.login_screen()
            if u == "admin" and p == "1234":
                self.user = {'role': 'admin', 'username': 'admin'}
                self.auth_view.show_message("เข้าสู่ระบบ Admin สำเร็จ")
            elif u == "user" and p == "1234":
                self.user = {'role': 'user', 'username': 'user'}
                self.auth_view.show_message("เข้าสู่ระบบ User สำเร็จ")
            else:
                self.auth_view.show_message("รหัสผ่านผิดพลาด")

    def handle_all_promises(self):
        """
        จัดการการแสดงรายการคำสัญญาทั้งหมด
        
        แสดงรายการและรอให้ผู้ใช้เลือกดูรายละเอียด
        """
        while True:
            promises = self.model.get_all_promises()
            selected_id = self.promise_view.show_promise_list(promises)
            
            if not selected_id:
                break
            
            details = self.model.get_promise_details(selected_id)
            if details:
                self.handle_promise_detail_flow(selected_id, details)
            else:
                self.promise_view.show_message("ไม่พบรหัสคำสัญญานี้")

    def handle_promise_detail_flow(self, p_id, details):
        """
        จัดการ flow หน้ารายละเอียดคำสัญญา
        
        Business Rules ที่รองรับ:
        1. คำสัญญาหนึ่งสามารถมีการอัปเดตได้หลายครั้ง (ไม่จำกัด)
        2. หลังอัปเดตแล้วจะกลับมาหน้ารายละเอียดเดิม (refresh)
        3. คำสัญญาที่มีสถานะ "เงียบหาย" ไม่สามารถอัปเดตได้
        
        Args:
            p_id: Promise ID
            details: dict ข้อมูลรายละเอียดคำสัญญา
        """
        while True:
            self.promise_view.show_promise_details(details)
            
            can_edit = False
            status = details['promise']['status']
            
            # Business Rule 3: ไม่แสดงปุ่ม [U] ถ้าสถานะเป็น "เงียบหาย"
            if self.user and self.user['role'] == 'admin':
                if status != "เงียบหาย":
                    can_edit = True
                    print("\n[U] อัปเดตความคืบหน้า (Admin Only)")
            
            print("[B] ย้อนกลับ")
            cmd = input("เลือกคำสั่ง: ").lower()

            if cmd == 'u' and can_edit:
                detail_text = self.promise_view.get_update_input()
                if detail_text and detail_text.lower() != 'cancel':
                    # Business Rule 1 & 2: อัปเดตได้หลายครั้ง และกลับมาหน้า detail เดิม
                    success, msg = self.model.add_update(p_id, detail_text)
                    self.promise_view.show_message(msg)
                    # Refresh ข้อมูลเพื่อแสดง update ใหม่ทันที
                    details = self.model.get_promise_details(p_id)
            elif cmd == 'b':
                break
            elif cmd == 'u' and not can_edit:
                self.promise_view.show_message("คุณไม่มีสิทธิ์ หรือสถานะคำสัญญาไม่อนุญาตให้อัปเดต")

    def handle_politicians(self):
        """
        จัดการการแสดงรายชื่อนักการเมือง
        
        แสดงรายชื่อและรอให้ผู้ใช้เลือกดูคำสัญญาของนักการเมืองคนนั้น
        """
        pols = self.model.get_politicians()
        p_id = self.politician_view.show_politician_list(pols)
        
        if p_id:
            pol_promises = self.model.get_promises_by_politician_id(p_id)
            if pol_promises:
                self.politician_view.show_header(f"คำสัญญาของนักการเมือง ID: {p_id}")
                for p in pol_promises:
                    print(f"- {p['detail']} ({p['status']})")
                input("\nกด Enter เพื่อย้อนกลับ")
            else:
                self.politician_view.show_message("ไม่พบข้อมูล หรือนักการเมืองคนนี้ไม่มีคำสัญญา")

    def handle_campaigns(self):
        """
        จัดการการแสดงรายการแคมเปญการเลือกตั้ง
        
        แสดงรายการและรอให้ผู้ใช้เลือกดูรายละเอียด
        """
        while True:
            campaigns = self.model.get_all_campaigns()
            selected_id = self.campaign_view.show_campaign_list(campaigns)
            
            if not selected_id:
                break
            
            campaign = self.model.get_campaign_by_id(selected_id)
            if campaign:
                self.campaign_view.show_campaign_details(campaign)
                input("\nกด Enter เพื่อย้อนกลับ")
            else:
                self.campaign_view.show_message("ไม่พบรหัสแคมเปญนี้")


if __name__ == "__main__":
    app = ElectionController()
    app.run()