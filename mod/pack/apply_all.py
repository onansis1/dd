"""Into the Dead: Our Darkest Days - 모든 수정을 한 번에 적용한다 (게임 업데이트 후에도 같은 명령으로 다시 적용 가능).
사용: python apply_all.py <AssetBundles 폴더 경로> [옵션]
  --seed N        지도 섞기 시드 (생략하면 무작위)
  --leads 1       탈출 퀘스트를 열기 위해 조사해야 하는 단서(장소) 수 (기본 3 = 원래대로)
  --unarmed-crit  맨손 무기 2종(무술가/레슬링)의 크리티컬(치명 처형) 확률 2% -> 10%
  --trader-sure   상인 이벤트의 확률 판정(사이클마다 약 10%만 통과하는 것으로 보임)을 없애 쿨다운(자주 3사이클, 기본 6, 드물게 10)마다 확정으로 오게 함
  --trader-start N  상인(마와 파/베일/리키)이 처음 나올 수 있는 시점 (0=게임 시작부터, 1~9, 10=원래)
  --posts         모든 거점의 탐색 반경 안에 교역소가 최소 2곳 들어가게 한다 (모자란 거점만 반경을 늘림. --posts-min N 으로 최소 곳수 변경)
  --zombie        탐험 중 죽은 생존자가 좀비가 될 확률 50% -> 100% + 예외(첫 이탈자/좀비 아닌 것에게 죽음) 전부 해제 + 강제 좀비화 (깊은 상처 감염 좀비화는 별개라 그대로)
  --upgrade-occ   작업대에서 만드는 스테이션 업그레이드 레시피 52개의 필요 작업량을 3 -> 2 로 낮춘다 (data_balancing, 일반판만)
  --quiet-steps   생존자가 걷거나 달려도 발소리(소음)가 나지 않게 한다 (웅크릴 때와 같게). 문/루팅/전투 소음은 그대로
  --date-notice   게임 속 8월 30일 낮에 날짜 안내 화면에 '발걸음 소리를 켜세요' 문구를 띄운다 (ui_screens/data_config 번들 수정, 일반판만, 게임에서 동작 미확인)
  --date-notice-test static|day|always|e|e_day  시험 모드: static=조건 없이 문구만 항상 표시(그려지는지 확인), day=낮마다 표시, always=조건 컴포넌트를 쓰되 조건 없이 항상 표시, e=조건 컴포넌트 + 미리읽기(PreloadData) 수정(항상 표시), e_day=e + 낮마다 표시, prod23=실제 모드와 같은 구성에서 날짜만 8월 21일 낮(사이클 2~3의 낮)으로 바꿔 날짜 조건을 시험
  --quiet-toggle  게임 옵션(접근성) 맨 끝에 '발걸음 소리 무음' 켜기/끄기 줄을 추가한다 (기본 끔. data_user_settings/loc.* 번들 + GameAssembly.dll 코드 수정, 일반판만)
  --spillzone-start 유출구역(스필존) 단서 3개를 게임 시작부터 얻은 상태로 (--hod-start 와 같은 방식)
  --hod-start     어둠의 심연 단서 3개를 게임 시작부터 얻은 상태로 
  --repair-any-level 정비 작업대 레벨(2/3) 때문에 수리하지 못하던 무기를 레벨 제한 없이 수리 (수리공/건스미스 특성·재료 조건은 그대로)
  --wheel-gold    스테이션 휠(F 길게)에서 지금 조작 중인 생존자의 특기와 맞는 작업 칸을 금색으로 강조 (게임 실행 파일 GameAssembly.dll 에 새 실행 구역을 추가하고 직접 수정. 이 게임 빌드 전용, 일반판만)
  --shelter-move  한 번이라도 살았거나(떠난 날 기록) 방문한(방문 표시) 거점은 '수색해서 소탕' 없이 바로 은신처 이동이 가능 (GameAssembly.dll 직접 수정. 이 게임 빌드 전용, 일반판만. 게임에서 동작 미확인)
  --random-start  사용자 지정 시나리오 화면에서 생존자를 아무도 안 고르고 시작을 누르면 후보 18명(Survivor Draw 후보에서 Bowman 제외) 중 랜덤 3명 + 랜덤 거점으로 시작 (GameAssembly.dll 직접 수정. 이 게임 빌드 전용, 일반판만)
  --panel        지도 화면에 '탐색 생존자 패널'(UI) 추가: 지금 내 은신처 생존자 중 탐색/근접/사격/정신 특성이 유리한 사람의 사진과 특성을 탭으로 보여 준다 (ui_screens 번들 + GameAssembly.dll 직접 수정. 이 게임 빌드 전용, 일반판만)
  --peek-standing 서 있는 상태에서도 문 엿보기 (게임 실행 파일 GameAssembly.dll 을 직접 수정. 이 게임 빌드 전용, 일반판만)
  --lock-notes    맵 정보의 장소 설명 끝에 '락픽/볼트 절단기 필요 개수'를 덧붙인다 (loc.korean/loc.english 번들 수정, 일반판만. 방문 전 장소도 표시)
  --ammo-all-levels 무기 작업대에서 모든 총알 종류(권총/리볼버/샷건/소총/돌격소총)를 1레벨부터 만들 수 있게 (레벨별 레시피 목록에 빠진 총알 레시피를 추가)
  --unarmed-sound 맨손 처형(스텔스/크리티컬 킥/무릎/다운) 효과음이 허드슨/하오/이사야만이 아니라 모든 생존자에게 나게 한다 (data_visual 번들 수정, 일반판만. 목소리는 처형하는 생존자 자신의 것)
  --keep-cleared  (제거된 기능: 더 이상 적용하지 않음. 이전에 적용돼 있으면 다음 적용/되돌리기 때 원래대로 되돌린다)
  --random-traits 모든 생존자의 시작 특성(양성 1 + 음성 1)을 섞어서 다시 나눔 (스토리와 얽힌 특성 12칸은 고정, 새 게임/새 영입에 적용. --seed 가 있으면 그 시드로)
  --random-skills 모든 생존자의 스킬 트리를 티어(레벨)별로 섞어서 다시 나눔 (스토리와 얽힌 티어는 고정, 새 게임/새 영입에 적용. --seed 가 있으면 그 시드로)
  --martial-h2h   무술가(Trait+MartialArtist)/프로레슬러(Trait+ProfessionalWrestler) 특성을 가진 생존자는 스킬 트리 4티어에 맨손격투 전문가(스텔스 처형 허용)가 오게 보정 (--random-skills 와 같이 쓰면 섞은 뒤에, 아니면 이것만 적용)
  --dismantle-any-level 정비 작업대 레벨(2/3) 때문에 분해하지 못하던 무기를 레벨 제한 없이 분해
  --otto-lockpick 스필존 관제실의 오토 영입 때 건네는 방호복을 락픽 1개로 (대사 문구는 그대로일 수 있음)
  --june-lockpick 스필존 스킵의 스쿱 준에게 방호복 받는 조건을 칠리 콘 카르네 4개에서 락픽 1개로 (대사 문구는 그대로일 수 있음)
  --move-spillzone 유출구역(치프웨이즈 계열 장소 + 치프웨이즈 운영 센터)을 상대 배치 그대로 통째로 지도의 다른 곳으로 옮긴다 (지도 섞기를 켠 경우에만)
  --romance       공용구역에 3명 이상 있어도 로맨스 아이템을 쓸 수 있게 한다 (주의: 연애 시도는 게임 코드가 2명만 처리해, 아이템만 소모될 수 있음)
  --romance-all   연애의 모든 제한을 푼다 (정확히 2명일 때. --romance 와 같이 쓰면 2명 이상) (가족/나이대/연애 중/호환성 6종/관계 단계 + 성공 확률 구성 값 최대)
  --move-posts    교역소 5곳을 지도 중앙부로 옮겨 모든 거점의 원 안에 교역소가 1곳 이상 들어가게 한다 (지도 섞기를 켠 경우에만, 반경은 모두 동일)
  --shuffle-shelters  메사냉방/치프웨이즈를 뺀 나머지 거점끼리 위치를 서로 바꾼다 (실험적, 지도 섞기를 켠 경우에만)
  --only-map      지도 섞기 + 탐색 반경만 적용 (총알/가방/슬롯/시체/미스터 베일은 건드리지 않음)
  --no-shuffle    지도 위치는 섞지 않고 탐색 반경만 넓힌다
  --restore       모든 수정을 되돌린다 (백업으로 복원)
  --vale-start 0  미스터 베일의 첫 신규 품목(석궁/샷건)이 열리는 시점 (0=게임 시작부터, 10, 20=원래)
  --vale random   미스터 베일 신규 판매 품목 순서 (random=첫 품목 석궁/샷건 50:50 후 번갈아, crossbow / s12riot=첫 품목 지정, s12only=샷건 S12 만 계속 판매(석궁/볼트 없음), none=건드리지 않음). R77 권총은 안 나옴
  --ammo 5 --inv 24 --corpse 24 --radius 1.5 --slots 2   수치 바꾸기
적용 내용: 총알 산출량 x배수, 생존자 가방 칸 수, 지도 스테이션 시작 슬롯, 시체 회수 칸 수, 탐색 반경, 미스터 베일 신규 판매 품목 순서(석궁/샷건 번갈아), (선택) 지도 위치 섞기.
백업은 <AssetBundles>/_mods_backup 에 한 번만 만들고, 항상 거기서 다시 계산하므로 여러 번 실행해도 배수가 쌓이지 않는다.
파일이 백업/이전 결과와 다르면(= 게임 업데이트) 현재 파일을 새 원본으로 인식하고 백업을 갱신한다. 게임을 끈 상태에서 실행할 것.
"""
import time, argparse, hashlib, json, os, shutil, subprocess, sys, tempfile

FROZEN = getattr(sys, "frozen", False)   # PyInstaller exe
HERE = getattr(sys, "_MEIPASS", None) or os.path.dirname(os.path.abspath(__file__))   # 스크립트/데이터가 있는 곳
OUTDIR = os.path.dirname(sys.executable) if FROZEN else HERE                          # 로그를 남길 곳
FILES = ["data_balancing", "data_config", "data_levels"]

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

LOG = os.path.join(OUTDIR, "apply_all.log")
KEEP_STAGE = []

def log(text):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass

STEP_TIMES = []

def run(script, *args, soft=None):
    """하위 단계를 실행한다. 출력은 버퍼 없이(UTF-8) 받고, 실패하면 종료 코드와 모든 출력을 보여주고 로그에 남긴다."""
    if FROZEN:
        cmd = [sys.executable, "--run-script", os.path.join(HERE, script)] + [str(a) for a in args]
    else:
        cmd = [sys.executable, "-X", "utf8", "-X", "faulthandler", "-u", os.path.join(HERE, "itd_fastload.py"), os.path.join(HERE, script)] + [str(a) for a in args]
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1")
    t0 = time.perf_counter()
    r = subprocess.run(cmd, capture_output=True, env=env, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    STEP_TIMES.append((script, time.perf_counter() - t0))
    out = (r.stdout or b"").decode("utf-8", errors="replace")
    err = (r.stderr or b"").decode("utf-8", errors="replace")
    log("$ " + " ".join(cmd) + "\n[returncode %s]\n%s\n%s" % (r.returncode, out, err))
    if r.returncode != 0 and soft:
        print(soft)                      # 이 단계는 실패해도 나머지 적용을 막지 않는다 (게임 업데이트로 위치가 바뀐 선택 기능)
        return None
    if r.returncode != 0:
        print("\n===== 단계 실패: %s (종료 코드 %s) =====" % (script, r.returncode))
        print(out.strip() or "(표준 출력 없음)")
        print(err.strip() or "(오류 출력 없음 - 프로그램이 오류 문구 없이 갑자기 종료된 것입니다)")
        print("=====")
        print("전체 기록: " + LOG)
        if KEEP_STAGE:
            print("작업 폴더(지우지 않음): " + KEEP_STAGE[0])
            print("이 단계만 직접 실행해 보려면 명령 프롬프트에서:  " + " ".join('"%s"' % c if " " in c else c for c in [sys.executable, os.path.join(HERE, script)] + [str(a) for a in args]))
        sys.exit("단계 실패: %s (설치된 게임 파일은 바뀌지 않았습니다)" % script)
    return out

def _dll_supported(dll):
    """GameAssembly.dll 의 PE 헤더가 코드 패치가 만들어진 빌드와 같은 모양인지 (읽기만 함). 파일이 없거나 다르면 False."""
    import struct
    try:
        with open(dll, "rb") as f:
            hdr = f.read(0x1000)
        pe = struct.unpack_from("<I", hdr, 0x3C)[0]
        if hdr[pe:pe + 4] != b"PE\0\0":
            return False
        fh = pe + 4
        optsz = struct.unpack_from("<H", hdr, fh + 16)[0]
        opt = fh + 20
        return (fh + 2, opt + 56, opt + optsz + 40 * 7) == (294, 368, 832)
    except (OSError, struct.error):
        return False


def main():
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("folder", nargs="?")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--no-shuffle", action="store_true")
    ap.add_argument("--restore", action="store_true")
    ap.add_argument("--ammo", type=int, default=5)
    ap.add_argument("--inv", type=int, default=24)
    ap.add_argument("--corpse", type=int, default=24)
    ap.add_argument("--radius", type=float, default=1.5)
    ap.add_argument("--slots", type=int, default=2)
    ap.add_argument("--only-map", action="store_true")
    ap.add_argument("--leads", type=int, default=3)
    ap.add_argument("--posts", action="store_true")
    ap.add_argument("--move-posts", action="store_true")
    ap.add_argument("--shuffle-shelters", action="store_true")
    ap.add_argument("--posts-min", type=int, default=2)
    ap.add_argument("--zombie", action="store_true")
    ap.add_argument("--move-spillzone", action="store_true")
    ap.add_argument("--june-lockpick", action="store_true")
    ap.add_argument("--otto-lockpick", action="store_true")
    ap.add_argument("--repair-any-level", action="store_true")
    ap.add_argument("--dismantle-any-level", action="store_true")
    ap.add_argument("--ammo-all-levels", action="store_true")
    ap.add_argument("--peek-standing", action="store_true")
    ap.add_argument("--wheel-gold", action="store_true")
    ap.add_argument("--shelter-move", action="store_true")
    ap.add_argument("--random-start", action="store_true")
    ap.add_argument("--panel", action="store_true")
    ap.add_argument("--keep-cleared", action="store_true", help=argparse.SUPPRESS)   # 제거된 기능(옛 인자 호환용, 무시)
    ap.add_argument("--unarmed-sound", action="store_true")
    ap.add_argument("--random-traits", action="store_true")
    ap.add_argument("--random-skills", action="store_true")
    ap.add_argument("--martial-h2h", action="store_true")
    ap.add_argument("--lock-notes", action="store_true")
    ap.add_argument("--hod-start", action="store_true")
    ap.add_argument("--spillzone-start", action="store_true")
    ap.add_argument("--quiet-steps", action="store_true")
    ap.add_argument("--quiet-toggle", action="store_true")
    ap.add_argument("--date-notice", action="store_true")
    ap.add_argument("--date-notice-test", default="", choices=["", "static", "day", "always", "e", "e_day", "prod23"])
    ap.add_argument("--workbench2", action="store_true", help=argparse.SUPPRESS)   # 제거된 기능(옛 인자 호환용, 무시)
    ap.add_argument("--romance", action="store_true")
    ap.add_argument("--romance-all", action="store_true")
    ap.add_argument("--trader-start", type=int, default=10, choices=list(range(0, 11)))
    ap.add_argument("--trader-sure", action="store_true")
    ap.add_argument("--unarmed-crit", action="store_true")
    ap.add_argument("--upgrade-occ", action="store_true")
    ap.add_argument("--vale-start", type=int, default=20, choices=[0, 10, 20])
    ap.add_argument("--vale", default="random", choices=["random", "crossbow", "s12riot", "s12only", "none"])
    a = ap.parse_args()
    if not a.folder:
        sys.exit(__doc__)
    ab = a.folder
    if a.quiet_toggle and a.quiet_steps:
        sys.exit("--quiet-toggle(게임 안에서 켜고 끄는 발걸음 소리 무음)과 --quiet-steps(발소리 항상 없음)는 같이 쓸 수 없습니다. 하나만 고르세요.")
    try:
        open(LOG, "w", encoding="utf-8").close()
    except OSError:
        pass
    try:
        import UnityPy
        uv = getattr(UnityPy, "__version__", "?")
    except Exception as e:
        uv = "import 실패: %r" % (e,)
    log("python %s | UnityPy %s | 폴더 %s" % (sys.version.split()[0], uv, ab))
    for f in FILES:
        if not os.path.isfile(os.path.join(ab, f)):
            sys.exit("%s 를 찾을 수 없습니다: %s" % (f, os.path.join(ab, f)))
    # 게임 실행 파일(GameAssembly.dll): AssetBundles 에서 세 단계 위가 게임 폴더. 공유용(지도 전용)도 금색 강조/지도 패널을 위해 쓴다 (켠 항목만, 원래대로 되돌릴 수 있음).
    dll = os.path.normpath(os.path.join(ab, "..", "..", "..", "GameAssembly.dll"))
    use_dll = True
    # 게임 업데이트로 GameAssembly.dll 이 바뀌어 이 도구의 코드 패치가 맞지 않으면, 코드 패치가 필요한 항목만 끄고 나머지(번들 수정)는 그대로 적용한다
    dll_ok = _dll_supported(dll)
    if not dll_ok:
        want = [lab for lab, on in (("지도 패널", a.panel), ("서서 문 엿보기", a.peek_standing), ("스테이션 휠 금색", a.wheel_gold), ("거점 수색 없이 이동", a.shelter_move),
                                    ("시나리오 랜덤 시작", a.random_start), ("발걸음 소리 무음 옵션", a.quiet_toggle), ("날짜 안내 문구", a.date_notice or a.date_notice_test)) if on]
        print("안내: 이 게임 빌드의 GameAssembly.dll 은 이 도구의 코드 패치와 맞지 않아(게임 업데이트) 코드 수정이 필요한 항목은 이번에는 적용하지 않습니다." + (" 건너뛴 항목: " + ", ".join(want) if want else ""))
        a.panel = a.peek_standing = a.wheel_gold = a.shelter_move = a.random_start = a.quiet_toggle = a.date_notice = False
        a.date_notice_test = ""
    DLL_PATCHES = (("patch_panelcode.py", a.panel, "지도 탐색 생존자 패널(코드)"), ("patch_peek.py", a.peek_standing, "서서 문 엿보기"), ("patch_cleared.py", False, "소탕 거점 재생성 방지(제거된 기능: 이전에 적용돼 있으면 되돌림)"), ("patch_wheelgold.py", a.wheel_gold, "스테이션 휠 특기 강조"), ("patch_shelter.py", a.shelter_move, "거점 수색 없이 이동"), ("patch_randstart.py", a.random_start, "시나리오 랜덤 시작"), ("patch_quietfoot.py", a.quiet_toggle, "발걸음 소리 무음 옵션(코드)"), ("patch_workbench2.py", False, "작업대 2명 동시(제거된 기능: 이전에 적용돼 있으면 되돌림)"))
    if use_dll and dll_ok and not a.restore:
        for script_, on_, label_ in DLL_PATCHES:
            if on_:
                print(run(script_, "check", dll).strip())     # 쓰기 전에 적용할 수 있는지 먼저 확인 (안 되면 아무것도 바꾸지 않고 중단)
    bdir = os.path.join(ab, "_mods_backup")
    mpath = os.path.join(bdir, "manifest.json")
    os.makedirs(bdir, exist_ok=True)
    man = json.load(open(mpath, encoding="utf-8")) if os.path.exists(mpath) else {}
    # 로컬라이제이션 번들은 '장소 설명 문구' 옵션을 쓰거나 예전에 썼을 때만 관리한다 (공유용/옵션 안 쓰는 사용자는 이 파일을 건드리지 않음)
    files = list(FILES)
    LOCF = ["loc.korean", "loc.english"]
    QOPT = "data_user_settings"      # 옵션 화면 번들: '발걸음 소리 무음' 토글(일반판 전용)을 쓰거나 예전에 썼을 때만 관리한다
    use_quiet = use_dll and dll_ok and os.path.isfile(os.path.join(ab, QOPT)) and (a.quiet_toggle or QOPT in man)
    if a.quiet_toggle and not use_quiet:
        sys.exit("발걸음 소리 무음 옵션(--quiet-toggle)에는 data_user_settings(옵션 번들)가 필요한데 찾지 못했습니다. 게임 파일을 확인하세요 (스팀 '게임 파일 무결성 검사').")
    use_loc = use_dll and all(os.path.isfile(os.path.join(ab, f)) for f in LOCF) and (a.lock_notes or a.panel or a.random_start or use_quiet or any(f in man for f in LOCF))
    if use_quiet and not use_loc:
        sys.exit("발걸음 소리 무음 옵션에는 loc.korean/loc.english 가 필요합니다. 게임 파일을 확인하세요.")
    if use_loc:
        files += LOCF
    elif a.lock_notes:
        sys.exit("장소 설명 문구(--lock-notes)는 일반판에서만 쓸 수 있고, loc.korean/loc.english 가 필요합니다.")
    if use_quiet:
        files.append(QOPT)
        files += sorted(n for n in os.listdir(ab) if n.startswith("loc.") and n not in LOCF and not n.endswith((".tmp", ".new", ".prev")) and os.path.isfile(os.path.join(ab, n)))
    if False:
        sys.exit("장소 설명 문구(--lock-notes)는 일반판에서만 쓸 수 있고, loc.korean/loc.english 가 필요합니다.")
    # 효과음 번들(data_visual, 약 530MB)도 '맨손 처형 효과음' 옵션을 쓰거나 예전에 썼을 때만 관리한다
    VISF = "data_visual"
    use_vis = use_dll and os.path.isfile(os.path.join(ab, VISF)) and (a.unarmed_sound or VISF in man)
    if use_vis:
        files.append(VISF)
    elif a.unarmed_sound:
        sys.exit("맨손 처형 효과음(--unarmed-sound)에는 data_visual(효과음 번들)이 필요한데 찾지 못했습니다. 게임 파일을 확인하세요 (스팀 '게임 파일 무결성 검사').")
    # 지도 UI 번들(ui_screens, 약 50MB)은 '탐색 생존자 패널' 옵션을 쓰거나 예전에 썼을 때만 관리한다
    PUI = "ui_screens"
    PUI_ORIG_SHA = "2DF7CE7FF7EC20F15C8CABA4F548550DDE5EC73097600B2C7E8727F1A2FF11C5".lower()      # 이 게임 빌드의 원본 ui_screens
    use_panel = use_dll and dll_ok and os.path.isfile(os.path.join(ab, PUI)) and (a.panel or a.random_start or a.date_notice or a.date_notice_test or PUI in man)
    if use_panel:
        files.append(PUI)
        _pc, _pb, _pi = os.path.join(ab, PUI), os.path.join(bdir, PUI), os.path.join(ab, PUI + ".itd_orig")
        if not os.path.exists(_pb) and sha(_pc) != PUI_ORIG_SHA and os.path.isfile(_pi) and sha(_pi) == PUI_ORIG_SHA:
            shutil.copy2(_pi, _pb)       # 개발 중 도구가 만들어 둔 원본 백업을 원본으로 삼는다 (수정된 파일을 원본으로 착각하지 않게)
            print("안내: 개발 중 도구로 수정된 ui_screens 를 알아봤습니다. 도구가 만든 원본 백업(ui_screens.itd_orig)을 원본으로 삼습니다.")
    elif a.panel or a.random_start or a.date_notice or a.date_notice_test:
        sys.exit("지도 탐색 생존자 패널(--panel)/날짜 안내 문구는 일반판에서만 쓸 수 있고, ui_screens 가 필요합니다.")

    # 1) 각 파일이 '원본 / 지난번 우리 결과 / 업데이트된 새 파일' 중 무엇인지 판정하고 백업을 맞춘다
    qopt_preset = False                  # data_user_settings 가 '우리 결과(옵션 줄 포함) + 프리셋 도구의 수정'인 경우 (프리셋 값을 다시 얹어야 함)
    for f in files:
        cur_p, bak_p = os.path.join(ab, f), os.path.join(bdir, f)
        cur = sha(cur_p)
        rec = man.get(f, {})
        has_bak = os.path.exists(bak_p)
        if f == QOPT and has_bak:
            import qopt_guard as G
            if G.has_option(bak_p):                # 백업에 옵션 줄이 섞여 있으면 깨끗한 원본 후보로 바꾼다 (옵션 줄이 든 파일을 원본으로 삼으면 끄기로 되돌릴 수 없다)
                clean = G.find_clean(ab)
                if clean:
                    shutil.copy2(bak_p, bak_p + ".contaminated")
                    shutil.copy2(clean, bak_p)
                    print("안내: data_user_settings 백업에 옵션 줄이 섞여 있어 깨끗한 원본(%s)으로 바꿨습니다." % os.path.basename(clean))
                else:
                    print("경고: data_user_settings 백업에 이미 옵션 줄이 들어 있고 깨끗한 원본을 찾지 못했습니다. 옵션을 꺼도 줄이 남을 수 있습니다 (스팀 '게임 파일 무결성 검사'로 복구하면 해결됩니다).")
        if f == PUI and has_bak and sha(bak_p) != PUI_ORIG_SHA and os.path.isfile(cur_p + ".itd_orig") and sha(cur_p + ".itd_orig") == PUI_ORIG_SHA:
            print("안내: 백업된 ui_screens 가 원본이 아니라(개발 도구 결과) 도구가 만든 원본 백업(ui_screens.itd_orig)으로 바꿉니다.")
            shutil.copy2(bak_p, bak_p + ".prev")
            shutil.copy2(cur_p + ".itd_orig", bak_p)
            state = "개발 도구 결과 (원본 백업 기준으로 다시 계산)"
        elif has_bak and rec.get("out") == cur:
            state = "이전 결과 (백업 기준으로 다시 계산)"
        elif has_bak and sha(bak_p) == cur:
            state = "원본 (수정 없음)"
        elif f == QOPT and has_bak and G.has_option(cur_p):
            # 현재 파일에 우리 옵션 줄이 들어 있는데 백업/지난 결과와 다르다 = 우리 결과를 프리셋 도구가 고친 파일. 게임 업데이트가 아니다.
            if G.has_option(bak_p):
                state = "옵션 줄이 포함된 파일 (원본을 찾지 못함, 현재 파일 기준)"
            else:
                state = "우리 결과 + 프리셋 (원본 백업 기준으로 다시 계산)"
                qopt_preset = True
        elif f == PUI and has_bak and sha(bak_p) == PUI_ORIG_SHA and os.path.isfile(cur_p + ".itd_orig"):
            state = "개발 도구 결과 (원본 백업 기준으로 다시 계산)"
        elif has_bak:
            print("안내: %s 이(가) 백업/이전 결과와 다릅니다. 게임 업데이트로 보고 현재 파일을 새 원본으로 삼습니다." % f)
            shutil.copy2(bak_p, bak_p + ".prev")
            shutil.copy2(cur_p, bak_p)
            state = "새 원본(업데이트)"
        else:
            shutil.copy2(cur_p, bak_p)
            state = "새 원본 (백업 생성)"
        man[f] = {"orig": sha(bak_p), "out": rec.get("out") if state.startswith("이전") or state.startswith("원본") else None}
        print("  %-15s %s" % (f, state))

    if a.restore:
        for f in files:
            tmp = os.path.join(ab, f + ".tmp")
            shutil.copy2(os.path.join(bdir, f), tmp)
            os.replace(tmp, os.path.join(ab, f))
            man[f]["out"] = None
        json.dump(man, open(mpath, "w", encoding="utf-8"), indent=1)
        print("모든 수정을 되돌렸습니다 (원본 백업으로 복원).")
        if use_dll and dll_ok:
            for script_, _on, _label in [DLL_PATCHES[0]] + list(reversed(DLL_PATCHES[1:])):      # 패널 코드(.itd2)를 먼저 걷어야 나머지가 새 구역 페이지를 정리할 수 있다
                out_ = run(script_, "revert", dll).strip()
                if out_:
                    print(out_)
        return

    # 2) 임시 작업 폴더에 원본을 복사해서 각 도구를 돌린다 (낡은 백업이 섞일 일이 없다)
    stage = tempfile.mkdtemp(prefix="itd_mods_")
    KEEP_STAGE.append(stage)
    ok_done = False
    try:
        for f in files:
            shutil.copy2(os.path.join(bdir, f), os.path.join(stage, f))
        # 망원경 검사 결과가 현재 장면 번들과 맞는지 (장면 번들 이름이 바뀌었으면 다시 검사)
        tj = os.path.join(HERE, "telescopes.json")
        need_scan = not os.path.exists(tj)
        if not need_scan:
            try:
                scanned = set(json.load(open(tj, encoding="utf-8")).get("bundles", {}))
                present = {n for n in os.listdir(ab) if n.startswith("multi_scene.")}
                if scanned and present and not scanned <= present:
                    print("안내: telescopes.json 이 현재 장면 번들과 맞지 않습니다 (장면 업데이트). 다시 검사합니다.")
                    need_scan = True
            except Exception:
                need_scan = True
        if need_scan:
            print("장면에 진짜 망원경이 있는 장소를 검사합니다 (몇 분 걸릴 수 있음)...")
            keep = None
            if os.path.exists(tj):
                keep = open(tj, "rb").read()
            run("scan_telescopes.py", ab)
            ok = False
            try:
                loc = json.load(open(tj, encoding="utf-8")).get("locations", {})
                ok = any(v.get("checked_bundles") for v in loc.values())
            except Exception:
                ok = False
            if ok:
                print("검사 완료")
            else:
                if keep is not None:
                    open(tj, "wb").write(keep)
                print("경고: 장면 번들을 검사하지 못했습니다. 기존 telescopes.json 을 그대로 사용합니다 (없으면 가짜 망원경 제외 없이 진행).")
        if not a.only_map:
            print(run("patch_balance.py", stage, a.ammo, a.inv, a.slots).strip())
        if not a.only_map:
            out_cfg = os.path.join(stage, "data_config.out")
            vale = []
            if a.vale != "none":
                import random
                first = a.vale if a.vale != "random" else random.Random(a.seed if a.seed is not None else None).choice(["crossbow", "s12riot"])
                vale = [first, str(a.vale_start)]
            print(run("patch_config.py", os.path.join(stage, "data_config"), a.corpse, out_cfg, *vale).strip())
            os.replace(out_cfg, os.path.join(stage, "data_config"))
        if a.leads != 3:
            out_bal = os.path.join(stage, "data_balancing.out")
            print(run("patch_leads.py", os.path.join(stage, "data_balancing"), a.leads, out_bal).strip())
            os.replace(out_bal, os.path.join(stage, "data_balancing"))
        if a.june_lockpick:
            out_bal7 = os.path.join(stage, "data_balancing.out")
            print(run("patch_june.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), out_bal7).strip())
            os.replace(out_bal7, os.path.join(stage, "data_balancing"))
        if a.otto_lockpick:
            out_bal7b = os.path.join(stage, "data_balancing.out")
            print(run("patch_otto.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), out_bal7b).strip())
            os.replace(out_bal7b, os.path.join(stage, "data_balancing"))
        for flag_, pre_ in ((a.repair_any_level, "Repair"), (a.dismantle_any_level, "Dismantle")):
            if flag_:
                out_bal8 = os.path.join(stage, "data_balancing.out")
                print(run("patch_repair.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), out_bal8, pre_).strip())
                os.replace(out_bal8, os.path.join(stage, "data_balancing"))
        if a.ammo_all_levels:
            out_bal9 = os.path.join(stage, "data_balancing.out")
            print(run("patch_ammolevel.py", os.path.join(stage, "data_balancing"), out_bal9).strip())
            os.replace(out_bal9, os.path.join(stage, "data_balancing"))
        if a.random_traits or a.random_skills or a.martial_h2h:
            import random as _rnd
            tseed = a.seed if a.seed is not None else _rnd.randrange(1, 2 ** 31)
            print("생존자 특성/스킬 시드: %d" % tseed)
        if a.random_traits:
            out_bal10 = os.path.join(stage, "data_balancing.out")
            print(run("patch_traits.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), out_bal10, tseed).strip())
            os.replace(out_bal10, os.path.join(stage, "data_balancing"))
        if a.random_skills or a.martial_h2h:
            out_bal11 = os.path.join(stage, "data_balancing.out")
            sk_extra = (["h2h"] if a.martial_h2h else []) + ([] if a.random_skills else ["noshuffle"])
            print(run("patch_skills.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), out_bal11, tseed, *sk_extra).strip())
            os.replace(out_bal11, os.path.join(stage, "data_balancing"))
        if a.hod_start or a.spillzone_start:
            out_bal5 = os.path.join(stage, "data_balancing.out")
            plans_ = (["hod"] if a.hod_start else []) + (["spillzone"] if a.spillzone_start else [])
            print(run("patch_hod.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), out_bal5, *plans_).strip())
            os.replace(out_bal5, os.path.join(stage, "data_balancing"))
        if a.romance_all:
            out_bal2 = os.path.join(stage, "data_balancing.out")
            print(run("patch_romance_compat.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), out_bal2).strip())
            os.replace(out_bal2, os.path.join(stage, "data_balancing"))
        if a.romance or a.romance_all:
            out_cfg2 = os.path.join(stage, "data_config.out")
            print(run("patch_romance.py", os.path.join(stage, "data_config"), out_cfg2, *((["all"] if a.romance else ["keep2"]) if a.romance_all else [])).strip())
            os.replace(out_cfg2, os.path.join(stage, "data_config"))
        if a.unarmed_crit:
            out_balc = os.path.join(stage, "data_balancing.out")
            print(run("patch_unarmedcrit.py", os.path.join(stage, "data_balancing"), out_balc).strip())
            os.replace(out_balc, os.path.join(stage, "data_balancing"))
        if a.upgrade_occ:
            out_balo = os.path.join(stage, "data_balancing.out")
            print(run("patch_upgradeocc.py", os.path.join(stage, "data_balancing"), out_balo).strip())
            os.replace(out_balo, os.path.join(stage, "data_balancing"))
        if a.quiet_steps:
            out_bal4 = os.path.join(stage, "data_balancing.out")
            print(run("patch_noise.py", os.path.join(stage, "data_balancing"), out_bal4).strip())
            os.replace(out_bal4, os.path.join(stage, "data_balancing"))
        if a.zombie:
            out_cfg3 = os.path.join(stage, "data_config.out")
            print(run("patch_zombie.py", os.path.join(stage, "data_config"), out_cfg3).strip())
            os.replace(out_cfg3, os.path.join(stage, "data_config"))
        if a.trader_start < 10 or a.trader_sure:
            out_bal = os.path.join(stage, "data_balancing.out")
            print(run("patch_traders.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), out_bal, a.trader_start, *(["nochance"] if a.trader_sure else [])).strip())
            os.replace(out_bal, os.path.join(stage, "data_balancing"))
        print(run("widen_map_radius.py", stage, a.radius).strip().splitlines()[-2])
        if not a.no_shuffle:
            args = [stage] + ([a.seed] if a.seed is not None else [])
            if a.move_posts:
                os.environ["ITD_MOVE_POSTS"] = "1"
            if a.shuffle_shelters:
                os.environ["ITD_SHUFFLE_SHELTERS"] = "1"
            if a.move_spillzone:
                os.environ["ITD_MOVE_SPILLZONE"] = "1"
            lines = run("shuffle_map.py", *args).strip().splitlines()
            print("\n".join(l for l in lines if l.startswith(("시드", "스토리", "telescopes", "교역소", "거점", "유출구역"))))
            hod = [l.split() for l in lines if l.startswith("어둠의심연거점")]
            if hod and a.shuffle_shelters:
                out_bal6 = os.path.join(stage, "data_balancing.out")
                print(run("patch_hod_shelters.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"), hod[0][1], hod[0][2], out_bal6).strip())
                os.replace(out_bal6, os.path.join(stage, "data_balancing"))
        if a.move_posts and a.no_shuffle:
            print("안내: 교역소 이동은 지도 섞기를 켠 경우에만 동작합니다 (이번에는 건너뜀).")
        if a.posts:
            print(run("add_trading_posts.py", stage, a.posts_min).strip())
        if a.lock_notes and use_loc:
            print(run("patch_lootnote.py", stage).strip())
        if a.quiet_toggle and use_quiet:
            print(run("patch_quietopt.py", stage).strip())
            print(run("patch_quietloc.py", stage).strip())
        if qopt_preset and use_quiet:
            print(run("patch_dus_presets.py", stage, ab).strip())        # 프리셋 도구로 설정한 값을 원본 백업에서 다시 만든 파일에 다시 얹는다
        if a.random_start and use_panel:
            if not use_loc:
                sys.exit("랜덤 시작의 '무술가 포함 뽑기' 버튼 라벨에는 loc.korean/loc.english 가 필요합니다. 게임 파일을 확인하세요 (스팀 '게임 파일 무결성 검사').")
        if a.panel and use_panel:
            print(run("patch_panelbundle.py", stage).strip())
            if use_loc:
                print(run("patch_loclabel.py", stage).strip())      # 종합 탭 라벨 '추천' (loc.korean 한 항목의 값)
        if a.random_start and use_panel:
            print(run("patch_scnbtn.py", stage).strip())              # 사용자 지정 시나리오 화면의 새 버튼 '무술가 포함 뽑기'
        if (a.date_notice or a.date_notice_test) and use_panel:
            print(run("patch_datenotice.py", stage, *(["prod", "2", "3"] if a.date_notice_test == "prod23" else [("test_" + a.date_notice_test) if a.date_notice_test else "prod"])).strip())      # 날짜 안내 화면에 8월 30일 낮 문구 (ui_screens + data_config)
        if a.unarmed_sound and use_vis:
            out_vis = os.path.join(stage, VISF + ".out")
            _ro = run("patch_unarmedsound.py", os.path.join(stage, VISF), out_vis, soft="안내: 맨손 처형 효과음은 이 게임 빌드의 효과음 번들 구조가 달라져(게임 업데이트) 이번에는 적용하지 않습니다.")
            if _ro is not None:
                print(_ro.strip())
                os.replace(out_vis, os.path.join(stage, VISF))
        if a.random_start:
            _mo = run("patch_rsmask.py", os.path.join(stage, "data_balancing"), os.path.join(stage, "data_config"))
            for _l in _mo.strip().splitlines():
                if _l.startswith("MASK "):
                    os.environ["ITD_RS_MASK"] = _l.split()[1]         # patch_randstart.py 가 코드 표에 쓴다 (섞기/맨손격투 보정까지 반영한 데이터 기준)
                elif _l.strip():
                    print(_l)
        else:
            os.environ.pop("ITD_RS_MASK", None)
        # 3) 결과를 설치 폴더에 반영
        for f in files:
            tmp = os.path.join(ab, f + ".tmp")
            shutil.copy2(os.path.join(stage, f), tmp)
            try:
                os.replace(tmp, os.path.join(ab, f))
            except PermissionError:
                sys.exit("%s 를 교체하지 못했습니다. 게임/스팀이 실행 중이면 끄고 다시 시도하세요." % f)
            man[f]["out"] = sha(os.path.join(ab, f))
        json.dump(man, open(mpath, "w", encoding="utf-8"), indent=1)
        if use_dll and dll_ok:
            # 항상 '원본에서 다시 계산'하는 규칙을 실행 파일에도 적용: 켰으면 적용, 껐는데 이전에 적용돼 있으면 되돌린다
            for script_, on_, label_ in DLL_PATCHES:
                try:
                    out_ = run(script_, "apply" if on_ else "revert", dll).strip()
                    if out_:
                        print(out_)
                except SystemExit as e:
                    sys.exit("지도/데이터 수정은 적용되었지만 %s(게임 실행 파일) 처리에 실패했습니다: %s\n"
                             "GameAssembly.dll 상태를 확인하세요 (GameAssembly.dll.bak 으로 복원하거나 스팀 '게임 파일 무결성 검사')." % (label_, e))
        log("단계별 시간(초): " + ", ".join("%s %.1f" % (n.replace(".py", ""), t) for n, t in STEP_TIMES) + " / 합계 %.1f" % sum(t for _n, t in STEP_TIMES))
        print("\n완료. 이제 스팀에서 게임을 켜고 새 게임을 시작하세요.")
        ok_done = True
    finally:
        if ok_done:
            shutil.rmtree(stage, ignore_errors=True)

if __name__ == "__main__":
    main()
