import urllib.request
import urllib.parse
import json
import time


TOKEN = "...." # BUL JERGE BOTFATHER BERGEN TOKENDI JAZÍŃ
URL = "https://api.telegram.org/bot" + TOKEN + "/"


# TELEGRAM MENEN BAYLANÍSATUǴÍN FUNKCIYA
def bot(method, params):
    """BUL FUNKCIYA TELEGRAMǴA XAT JIBEREDI HÁM JUWAP ALIP KELEDI"""
    data = urllib.parse.urlencode(params).encode()
    with urllib.request.urlopen(URL + method, data, timeout=40) as r:
        return json.loads(r.read().decode())


# ÁPIWAYÍ XABAR JIBERIW FUNKCIYASÍ
def xabar_jiberiw(kimge, tekst):
  """KIMGE - PAYDALANIWSHINIŃ ID NOMERI, TEKST - JIBERILETUǴIN SÓZ"""
  bot("sendMessage", {"chat_id": kimge, "text": tekst})


# XABARLARDÍ ALÍP KELETUǴÍN FUNKCIYA
def xabarlardi_aliw(hazirgi_offset):
  """TELEGRAMNAN JAŃA KELGEN XABARLARDÍ TEKSEREDI"""
  natiyje = bot("getUpdates", {"offset": hazirgi_offset, "timeout": 30})
  return natiyje["result"]



# ====== BOTTÍŃ TIYKARǴÍ ISKE TÚSIRIW BÓLIMI ======
offset = 0  # qaysı xabarǵa shekem oqıǵanımızdı eslep turadı
print("BOT ISKE TÚSTI! TOQTATÍW USHÍN CTRL+C BASIŃ.")


while True:
    try:
        # JAŃA XABARLARDÍ TEKSERIP TURAMÍZ
        jana_xabarlar = xabarlardi_aliw(offset)

        for xabar in jana_xabarlar:
            offset = xabar["update_id"] + 1

            # TEKSTLI XABARLARDÍ OQÍYMÍZ
            if "text" in xabar["message"]:
                user_id = xabar["message"]["from"]["id"]
                first_name = xabar["message"]["from"]["first_name"]
                tekst = xabar["message"]["text"]

                # ==========================================
                # OQÍWSHÍLAR TEK USÍ JERGE KOD JAZAMÍZ:
                # ==========================================
                        
                print(f"{first_name} jazdi: {tekst}")

                xabar_jiberiw(user_id, f"Salem, {first_name}!")


                # ==========================================

    except Exception as qate:
        print("QÁTE: ", qate)
        time.sleep(3)