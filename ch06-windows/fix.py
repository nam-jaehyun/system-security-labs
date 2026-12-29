"""audit.py가 찾은 다섯 가지를 용도에 맞게 고쳐 services.json에 다시 쓴다"""
import json
s = json.load(open("services.json"))
s["LabelPrinter\\"] = "O:BAG:BAD:P(A;OICI;FA;;;SY)(A;OICI;FA;;;BA)(A;OICI;0x1200a9;;;BU)"             # 폴더: 만들고 지우기도 관리자만
s["LabelPrinter\\printer.exe"] = "O:BAG:BAD:P(A;;FA;;;SY)(A;;FA;;;BA)(A;;0x1200a9;;;BU)"          # 읽고 실행만
s["backup\\keys.txt"] = "O:BAG:BAD:P(A;;FA;;;SY)(A;;FA;;;BA)"                                      # 관리자만
s["share\\public"] = "O:BAG:BAD:P(A;;FA;;;SY)(A;;FA;;;BA)(A;;0x1200a9;;;AU)"                       # 읽기만
s["service:LabelPrinter"] = "D:(A;;CCLCSWRPWPDTLOCRRC;;;SY)(A;;CCDCLCSWRPWPDTLOCRSDRCWDWO;;;BA)(A;;CCLCSWLOCRRC;;;AU)"   # 설정 변경(DC), 시작(RP), 중지(WP)를 뺐다
json.dump(s, open("services.json", "w"), indent=1); print("rewrote 5 entries")
