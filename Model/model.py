import json
import os
from datetime import datetime

DB_FILE = 'election_db.json'

def initialize_database():
    """สร้างไฟล์ JSON"""
    if os.path.exists(DB_FILE):
        return

    sample_data = {
        "politicians": [ 
            {"id": "10000001", "name": "นายสมชาย ใจดี", "party": "พรรคพัฒนาไทย"},
            {"id": "20000002", "name": "นางสาววิไล รักสงบ", "party": "พรรคสันติภาพ"},
            {"id": "30000003", "name": "นายเก่ง กล้าหาญ", "party": "พรรคก้าวไกล(สมมติ)"},
            {"id": "40000004", "name": "ดร.สมศักดิ์ นักคิด", "party": "พรรควิชาการ"},
            {"id": "50000005", "name": "นางมานี มีเงิน", "party": "พรรคเศรษฐกิจดี"}
        ],
        "campaigns": [
            {"id": "C01", "year": "2566", "constituency": "กทม. เขต 1"},
            {"id": "C02", "year": "2566", "constituency": "เชียงใหม่ เขต 2"}
        ],
        "promises": [ 
            {"id": "P01", "pol_id": "10000001", "detail": "ขึ้นค่าแรงขั้นต่ำ 600 บาท", "date": "2023-05-01", "status": "กำลังดำเนินการ"},
            {"id": "P02", "pol_id": "10000001", "detail": "รถไฟฟ้า 20 บาทตลอดสาย", "date": "2023-05-02", "status": "เงียบหาย"},
            {"id": "P03", "pol_id": "20000002", "detail": "เรียนฟรีถึง ป.เอก", "date": "2023-04-20", "status": "ยังไม่เริ่ม"},
            {"id": "P04", "pol_id": "20000002", "detail": "เพิ่มเบี้ยผู้สูงอายุ", "date": "2023-04-25", "status": "กำลังดำเนินการ"},
            {"id": "P05", "pol_id": "30000003", "detail": "ยกเลิกการเกณฑ์ทหาร", "date": "2023-05-10", "status": "ยังไม่เริ่ม"},
            {"id": "P06", "pol_id": "30000003", "detail": "สมรสเท่าเทียม", "date": "2023-05-12", "status": "กำลังดำเนินการ"},
            {"id": "P07", "pol_id": "40000004", "detail": "ลดค่าไฟทันที", "date": "2023-05-15", "status": "เงียบหาย"},
            {"id": "P08", "pol_id": "40000004", "detail": "อินเทอร์เน็ตฟรีทุกหมู่บ้าน", "date": "2023-05-16", "status": "ยังไม่เริ่ม"},
            {"id": "P09", "pol_id": "50000005", "detail": "พักหนี้เกษตรกร 3 ปี", "date": "2023-04-30", "status": "กำลังดำเนินการ"},
            {"id": "P10", "pol_id": "50000005", "detail": "กองทุนหมู่บ้านละ 1 ล้าน", "date": "2023-05-05", "status": "ยังไม่เริ่ม"}
        ],
        "updates": [ 
            {"p_id": "P01", "date": "2023-09-01", "detail": "ตั้งคณะกรรมการศึกษาความเป็นไปได้"},
            {"p_id": "P06", "date": "2023-12-01", "detail": "ผ่านวาระที่ 1 สภาผู้แทนฯ"},
            {"p_id": "P09", "date": "2023-10-15", "detail": "มติ ครม. อนุมัติหลักการ"}
        ]
    }
    
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(sample_data, f, ensure_ascii=False, indent=4)
    print(f"file create {DB_FILE} scuessful")

class ElectionModel:
    def __init__(self):
        # DB check and initialize
        initialize_database()
        self.data = self._load_data()

    def _load_data(self):
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save_data(self):
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=4)

    def get_all_promises(self):
        promises = []
        for p in self.data['promises']:
            pol = next((x for x in self.data['politicians'] if x['id'] == p['pol_id']), None)
            p_data = p.copy()
            p_data['politician_name'] = pol['name'] if pol else "Unknown"
            p_data['party'] = pol['party'] if pol else "Unknown"
            promises.append(p_data)
        return sorted(promises, key=lambda x: x['date'])

    def get_promise_details(self, promise_id):
        promise = next((p for p in self.data['promises'] if p['id'] == promise_id), None)
        if not promise:
            return None
        
        pol = next((x for x in self.data['politicians'] if x['id'] == promise['pol_id']), None)
        updates = [u for u in self.data['updates'] if u['p_id'] == promise_id]
        updates.sort(key=lambda x: x['date'], reverse=True)

        return {
            "promise": promise,
            "politician": pol,
            "updates": updates
        }

    def get_politicians(self):
        return self.data['politicians']

    def get_promises_by_politician_id(self, pol_id):
        return [p for p in self.data['promises'] if p['pol_id'] == pol_id]

    def add_update(self, promise_id, detail):
        promise = next((p for p in self.data['promises'] if p['id'] == promise_id), None)
        if promise and promise['status'] == "เงียบหาย":
            return False, "ไม่สามารถอัปเดตคำสัญญาที่ 'เงียบหาย' ได้"

        new_update = {
            "p_id": promise_id,
            "date": datetime.now().strftime("%Y-%m-%d"),
            "detail": detail
        }
        self.data['updates'].append(new_update)
        
        if promise['status'] == "ยังไม่เริ่ม":
            promise['status'] = "กำลังดำเนินการ"
            
        self._save_data()
        return True, "บันทึกข้อมูลสำเร็จ"

    def get_all_campaigns(self):
        """
        ดึงข้อมูลแคมเปญการเลือกตั้งทั้งหมด
        
        Returns:
            list: รายการแคมเปญทั้งหมด
        """
        return self.data['campaigns']

    def get_campaign_by_id(self, campaign_id):
        """
        ดึงข้อมูลแคมเปญตาม ID
        
        Args:
            campaign_id: ID ของแคมเปญ
            
        Returns:
            dict: ข้อมูลแคมเปญ หรือ None ถ้าไม่พบ
        """
        return next((c for c in self.data['campaigns'] if c['id'] == campaign_id), None)