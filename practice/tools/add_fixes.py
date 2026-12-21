#!/usr/bin/env python3
"""오답 카드를 잠가서(AES-256-GCM) practice/fixes.enc.json에 한 묶음으로 추가합니다.

사용: FIX_KEY='노션 지침의 열쇠' python3 practice/tools/add_fixes.py 카드.json
카드.json: [{"skill":"writing|speaking","wrong":"…","right":"…","why":"…","ko":"…","hint":"…"}]
열쇠는 저장소·커밋 메시지·채팅에 적지 않습니다. 필요하면: pip install cryptography
"""
import base64, datetime, json, os, secrets, sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = base64.b64decode(os.environ['FIX_KEY'].strip())
assert len(key) == 32, '열쇠는 32바이트(base64 44글자)여야 합니다'
cards = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
assert isinstance(cards, list) and all(c.get('wrong') and c.get('right') and c.get('skill') in ('writing', 'speaking') for c in cards), '카드 형식을 확인하세요'
out = Path(__file__).resolve().parent.parent / 'fixes.enc.json'
data = json.loads(out.read_text(encoding='utf-8')) if out.exists() else {'about': "Tide '오답 고치기' 카드 묶음. 사용자 답안 원문이 들어 있어 잠가 둠(AES-256-GCM). 형식은 practice/README.md '오답 고치기 카드'.", 'batches': []}
iv = secrets.token_bytes(12)
ct = AESGCM(key).encrypt(iv, json.dumps(cards, ensure_ascii=False).encode('utf-8'), None)
bid = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y%m%d-%H%M%S') + '-' + secrets.token_hex(2)
data['batches'].append({'id': bid, 'n': len(cards), 'iv': base64.b64encode(iv).decode(), 'ct': base64.b64encode(ct).decode()})
out.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'묶음 {bid}: 카드 {len(cards)}장 추가 → {out}')
