#!/usr/bin/env python3
"""R06 D17：真实执行 30 个主机模型微实验（修复前失败 -> 最小修复 -> 测试全绿）。
产物：tools/r06_d17_results.json（真实测量字段，供 gen_ai_r06.py 与校验器使用）。"""
import json, os, re, shutil, subprocess, sys, time, platform, difflib, hashlib, datetime

BASE = "/tmp/opencode/ai_r06_cases"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r06_d17_results.json")
HARNESS = '''import importlib.util, sys, traceback
spec = importlib.util.spec_from_file_location("impl", "impl.py")
impl = importlib.util.module_from_spec(spec); spec.loader.exec_module(impl)
tests = []
def test(fn): tests.append(fn); return fn
'''

cases = []
def add(cid, slug, title, domain, issue, fix, buggy, fixed, tests, seed, meta):
    cases.append(dict(cid=cid, slug=slug, title=title, domain=domain, issue=issue, fix=fix,
                      buggy=buggy.strip()+"\n", fixed=fixed.strip()+"\n", tests=tests.strip()+"\n", seed=seed, meta=meta))

# 1
add(1, "boundary-clamp", "边界值夹紧函数 clamp 的端点测试", "边界与等价类 / 数值夹紧",
    "首版把端点错误地排除在有效范围外，lo+1 与 hi-1 取代了 lo 与 hi。",
    "按闭区间合同改为 x<lo 返回 lo、x>hi 返回 hi，并补充 INT_MIN/INT_MAX 用例。",
    '''def clamp(x, lo, hi):
    if lo > hi:
        raise ValueError("bad range")
    return max(lo + 1, min(hi - 1, x))
''',
    '''def clamp(x, lo, hi):
    if lo > hi:
        raise ValueError("bad range")
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x
''',
    '''from harness import test, impl
@test
def t_lo(): assert impl.clamp(0, 0, 255) == 0
@test
def t_hi(): assert impl.clamp(255, 0, 255) == 255
@test
def t_below(): assert impl.clamp(-1, 0, 255) == 0
@test
def t_above(): assert impl.clamp(256, 0, 255) == 255
@test
def t_mid(): assert impl.clamp(128, 0, 255) == 128
@test
def t_range_lo(): assert impl.clamp(5, 10, 20) == 10
@test
def t_range_hi(): assert impl.clamp(25, 10, 20) == 20
@test
def t_intmin(): assert impl.clamp(-2147483648, 0, 255) == 0
''', 101, {"target":"clamp(x, lo, hi) 闭区间","boundaries":"lo/hi/lo+1/hi-1/INT_MIN"})
# 2
add(2, "baud-divisor", "UART 波特率 BRR 分频取整与误差测试", "等价类 / STM32 USARTDIV",
    "首版用截断代替四舍五入且 OVER8 模式分母仍按 16 计算，115200 与 921600 均偏差超标。",
    "按 OVER8=0 时 div=fck/(16*baud)、4 位小数四舍五入；OVER8=1 时 div=fck/(8*baud)、3 位小数并校验误差。",
    '''def uart_brr(fck, baud, over8=False):
    if baud <= 0:
        raise ValueError("baud")
    div = fck / (16.0 * baud)
    mant = int(div)
    frac = int((div - mant) * 16)
    brr = (mant << 4) | (frac & 0xF)
    actual = fck / (16.0 * (mant + frac / 16.0))
    return brr, abs(actual - baud) / baud * 1e6
''',
    '''def uart_brr(fck, baud, over8=False):
    if baud <= 0:
        raise ValueError("baud")
    osr = 8.0 if over8 else 16.0
    div = fck / (osr * baud)
    mant = int(div)
    frac_bits = 3 if over8 else 4
    frac_max = (1 << frac_bits) - 1
    frac = int(round((div - mant) * osr))
    if frac > frac_max:
        mant += 1
        frac = 0
    brr = (mant << 4) | frac
    actual = fck / (osr * (mant + frac / float(osr)))
    return brr, abs(actual - baud) / baud * 1e6
''',
    '''from harness import test, impl
@test
def t_115200_brr(): assert impl.uart_brr(16000000, 115200)[0] == 0x8B
@test
def t_115200_err(): assert impl.uart_brr(16000000, 115200)[1] < 25000
@test
def t_921600_brr(): assert impl.uart_brr(16000000, 921600)[0] == 0x11
@test
def t_9600_err(): assert impl.uart_brr(16000000, 9600)[1] < 500
@test
def t_over8_brr(): assert impl.uart_brr(16000000, 115200, True)[0] == 0x113
@test
def t_over8_err(): assert impl.uart_brr(16000000, 115200, True)[1] < 1500
@test
def t_zero_baud():
    try: impl.uart_brr(16000000, 0); assert False
    except ValueError: pass
@test
def t_round_carry(): assert impl.uart_brr(1000000, 31250) == (0x20, 0.0)
''', 102, {"target":"uart_brr(fck, baud, over8)","clock_hz":"16000000","over8_brr":"0x45"})
# 3
add(3, "varint-property", "LEB128 变长整数编解码往返属性测试", "属性测试 / 编解码不变量",
    "首版把大于 127 的整数截断为单字节，decode(encode(x)) 在 128 以上全部失败且未校验截断输入。",
    "实现 7-bit LEB128 编码与解码，限制 0..0xFFFFFFFF，拒绝负数与截断字节流。",
    '''def encode(n):
    return bytes([n & 0xFF])
def decode(data):
    if not data:
        raise ValueError("empty")
    return data[0]
''',
    '''def encode(n):
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("int required")
    if n < 0 or n > 0xFFFFFFFF:
        raise ValueError("range")
    out = []
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)
def decode(data):
    if not data:
        raise ValueError("empty")
    result = 0
    shift = 0
    for i, b in enumerate(data):
        result |= (b & 0x7F) << shift
        if not (b & 0x80):
            return result
        shift += 7
        if shift > 35:
            raise ValueError("too long")
    raise ValueError("truncated")
''',
    '''from harness import test, impl
SAMPLES = [0,1,127,128,129,16383,16384,2097151,2097152,268435455,268435456,4294967295]
@test
def t_boundaries():
    for v in SAMPLES: assert impl.decode(impl.encode(v)) == v
@test
def t_sizes(): assert [len(impl.encode(v)) for v in (0,127,128,16383,16384)] == [1,1,2,2,3]
@test
def t_property_loop():
    x = 1
    for i in range(200):
        x = (x * 1103515245 + 12345) & 0xFFFFFFFF
        assert impl.decode(impl.encode(x)) == x
@test
def t_negative():
    try: impl.encode(-1); assert False
    except ValueError: pass
@test
def t_overflow():
    try: impl.encode(4294967296); assert False
    except ValueError: pass
@test
def t_empty_decode():
    try: impl.decode(b""); assert False
    except ValueError: pass
@test
def t_truncated():
    try: impl.decode(b"\\x80\\x80"); assert False
    except ValueError: pass
@test
def t_roundtrip_128(): assert impl.encode(128) == b"\\x80\\x01"
''', 103, {"target":"encode/decode(n) LEB128","range":"0..0xFFFFFFFF","property_samples":"200"})
# 4
add(4, "crc16-modbus", "Modbus RTU CRC16 帧校验与翻转检测", "属性测试 / CRC 校验",
    "首版初值写成 0x0000 且位移方向错误，标准向量 123456789 得不到 0x4B37。",
    "使用初值 0xFFFF、右移多项式 0xA001，并通过单比特翻转测试确认检错能力。",
    '''def crc16(data):
    crc = 0x0000
    for b in data:
        crc ^= b
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    return crc
''',
    '''def crc16(data):
    crc = 0xFFFF
    for b in data:
        crc ^= b
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0xA001
            else:
                crc >>= 1
    return crc & 0xFFFF
''',
    '''from harness import test, impl
@test
def t_vector(): assert impl.crc16(b"123456789") == 0x4B37
@test
def t_empty(): assert impl.crc16(b"") == 0xFFFF
@test
def t_known_frame(): assert impl.crc16(bytes([0x01,0x03,0x00,0x00,0x00,0x0A])) == 0xCDC5
@test
def t_single_flip_1(): assert impl.crc16(b"\\x01\\x03\\x00") != impl.crc16(b"\\x01\\x03\\x01")
@test
def t_single_flip_2(): assert impl.crc16(b"\\x10\\x20") != impl.crc16(b"\\x10\\x21")
@test
def t_bitflip_property():
    base = b"\\xAA\\x55\\x01\\x02"
    c0 = impl.crc16(base)
    for bit in range(32):
        buf = bytearray(base); buf[bit // 8] ^= 1 << (bit % 8)
        assert impl.crc16(bytes(buf)) != c0
@test
def t_append_detects():
    assert impl.crc16(b"hello") != impl.crc16(b"hello\\x00")
@test
def t_idempotent(): assert impl.crc16(b"abc") == impl.crc16(b"abc")
''', 104, {"target":"crc16(data) Modbus","vector":"123456789 -> 0x4B37","poly":"0xA001"})
# 5
add(5, "mutation-gate", "变异杀死率门槛函数与零样本保护", "变异测试 / 度量口径",
    "首版返回百分数 75 而非比值 0.75，且 total=0 时 ZeroDivisionError 未被合同化。",
    "统一返回 0..1 浮点比值，total<=0 抛 ValueError，killed 越界抛 ValueError。",
    '''def mutation_score(killed, total):
    return killed * 100 // total
''',
    '''def mutation_score(killed, total):
    if total <= 0:
        raise ValueError("total must be positive")
    if killed < 0 or killed > total:
        raise ValueError("killed out of range")
    return killed / float(total)
''',
    '''from harness import test, impl
@test
def t_three_quarters(): assert abs(impl.mutation_score(9, 12) - 0.75) < 1e-9
@test
def t_zero(): assert impl.mutation_score(0, 20) == 0.0
@test
def t_full(): assert impl.mutation_score(20, 20) == 1.0
@test
def t_threshold():
    s = impl.mutation_score(12, 20); assert s >= 0.6
@test
def t_total_zero():
    try: impl.mutation_score(0, 0); assert False
    except ValueError: pass
@test
def t_negative_killed():
    try: impl.mutation_score(-1, 5); assert False
    except ValueError: pass
@test
def t_over_total():
    try: impl.mutation_score(6, 5); assert False
    except ValueError: pass
@test
def t_fraction(): assert abs(impl.mutation_score(1, 3) - 1/3.0) < 1e-9
''', 105, {"target":"mutation_score(killed, total)","threshold":"0.60","sample":"9/12=0.75"})
# 6
add(6, "coverage-blindspot", "电压分档分支盲区与边界覆盖", "覆盖率盲区 / 分支边界",
    "首版在 3300mV 与 3600mV 两个边界落入错误分档，单看行覆盖率无法发现。",
    "按闭区间重写分档：<3300 欠压、3300..3600 正常、>3600 过压，并补齐四个边界用例。",
    '''def classify(mv):
    if mv < 3300:
        return "under"
    if mv <= 3600:
        return "ok"
    if mv < 3600:
        return "over"
    return "ok"
''',
    '''def classify(mv):
    if mv < 3300:
        return "under"
    if mv <= 3600:
        return "ok"
    return "over"
''',
    '''from harness import test, impl
@test
def t_3299(): assert impl.classify(3299) == "under"
@test
def t_3300(): assert impl.classify(3300) == "ok"
@test
def t_3301(): assert impl.classify(3301) == "ok"
@test
def t_3599(): assert impl.classify(3599) == "ok"
@test
def t_3600(): assert impl.classify(3600) == "ok"
@test
def t_3601(): assert impl.classify(3601) == "over"
@test
def t_zero(): assert impl.classify(0) == "under"
@test
def t_max(): assert impl.classify(5000) == "over"
''', 106, {"target":"classify(mv) 3.3V 电源轨","branches":"3300/3600 边界","blindspot":"首版 3601 落回 ok"})
# 7
add(7, "flaky-seed", "随机退避序列确定性复现与抖动上限", "flaky 测试治理 / 种子固定",
    "首版每轮调用随机模块生成抖动，重跑 50 次得到不同退避序列且可能超过 30s 上限。",
    "用局部 random.Random(seed) 派生序列，抖动限制在 [0.5, 1.5]，重复调用输出一致。",
    '''import random
def backoff_seq(attempts, base=2.0, seed=7):
    return [min(30.0, base * (2 ** i) * random.uniform(0.5, 2.5)) for i in range(attempts)]
''',
    '''import random
def backoff_seq(attempts, base=2.0, seed=7):
    if attempts < 0:
        raise ValueError("attempts")
    rnd = random.Random(seed)
    out = []
    for i in range(attempts):
        raw = base * (2 ** i) * rnd.uniform(0.5, 1.5)
        out.append(round(min(30.0, raw), 3))
    return out
''',
    '''from harness import test, impl
@test
def t_deterministic():
    assert impl.backoff_seq(6, 2.0, 7) == impl.backoff_seq(6, 2.0, 7)
@test
def t_repeat_50():
    first = impl.backoff_seq(8, 1.0, 42)
    for _ in range(50): assert impl.backoff_seq(8, 1.0, 42) == first
@test
def t_cap(): assert max(impl.backoff_seq(12, 2.0, 7)) <= 30.0
@test
def t_different_seed(): assert impl.backoff_seq(5, 2.0, 1) != impl.backoff_seq(5, 2.0, 2)
@test
def t_base_small(): assert impl.backoff_seq(1, 1.0, 3)[0] <= 1.5
@test
def t_zero():
    assert impl.backoff_seq(0, 2.0, 7) == []
@test
def t_negative():
    try: impl.backoff_seq(-1); assert False
    except ValueError: pass
@test
def t_lower_bound(): assert min(impl.backoff_seq(4, 2.0, 7)) >= 1.0
''', 107, {"target":"backoff_seq(attempts, base, seed)","repeat":"50","cap_s":"30.0"})
# 8
add(8, "mock-hal-gpio", "HAL GPIO mock 调用序列验证", "测试替身 / HAL mock",
    "首版 blink 少写最后一次拉低，用真实硬件只会看到灯常亮，mock 序列断言可立即捕获。",
    "按 [1,0]*times 写出并记录每次方向/电平，零次与负次参数做显式校验。",
    '''def blink(gpio, times):
    for _ in range(times):
        gpio.write(1)
        gpio.write(0)
    return gpio.log
''',
    '''def blink(gpio, times):
    if times < 0:
        raise ValueError("times")
    gpio.log.clear()
    for _ in range(times):
        gpio.write(1); gpio.write(0)
    gpio.write(1)
    return gpio.log
''',
    '''from harness import test, impl
class FakeGpio:
    def __init__(self): self.log = []
    def write(self, level): self.log.append(level)
@test
def t_twice():
    g = FakeGpio(); assert impl.blink(g, 2) == [1,0,1,0,1]
@test
def t_once(): assert impl.blink(FakeGpio(), 1) == [1,0,1]
@test
def t_zero(): assert impl.blink(FakeGpio(), 0) == [1]
@test
def t_log_count():
    g = FakeGpio(); impl.blink(g, 3); assert len(g.log) == 7
@test
def t_starts_high():
    g = FakeGpio(); impl.blink(g, 4); assert g.log[0] == 1 and g.log[-1] == 1
@test
def t_alternates():
    g = FakeGpio(); impl.blink(g, 2)
    assert all(g.log[i] != g.log[i+1] for i in range(len(g.log)-1))
@test
def t_negative():
    try: impl.blink(FakeGpio(), -1); assert False
    except ValueError: pass
@test
def t_no_stale():
    g = FakeGpio(); g.log.append(9); assert impl.blink(g, 1) == [1,0,1]
''', 108, {"target":"blink(gpio, times)","mock":"FakeGpio.write(log)","sequence":"[1,0]*times+[1]"})
# 9
add(9, "fixture-teardown", "临时目录 fixture 清理与残留检查", "夹具治理 / 文件系统隔离",
    "首版 cleanup 只删数据文件却残留 .lock 与子目录，下一用例读到脏状态。",
    "用 shutil.rmtree 清理整个临时根并把父目录存在性纳入 teardown 断言。",
    '''import os
def setup(root):
    os.makedirs(os.path.join(root, "data"), exist_ok=True)
    open(os.path.join(root, "data", "sample.bin"), "wb").write(b"abc")
    open(os.path.join(root, ".lock"), "w").write("1")
    return root
def cleanup(root):
    p = os.path.join(root, "data", "sample.bin")
    if os.path.exists(p): os.remove(p)
    return sorted(os.listdir(root))
''',
    '''import os, shutil
def setup(root):
    os.makedirs(os.path.join(root, "data"), exist_ok=True)
    open(os.path.join(root, "data", "sample.bin"), "wb").write(b"abc")
    open(os.path.join(root, ".lock"), "w").write("1")
    return root
def cleanup(root):
    if os.path.isdir(root):
        shutil.rmtree(root)
    return os.path.exists(root)
''',
    '''import os, tempfile
from harness import test, impl
def mktmp(): return tempfile.mkdtemp(prefix="fx_")
@test
def t_setup_creates():
    r = mktmp(); impl.setup(r); assert os.path.exists(os.path.join(r, "data", "sample.bin")); impl.cleanup(r)
@test
def t_cleanup_removes_root():
    r = mktmp(); impl.setup(r); assert impl.cleanup(r) is False
@test
def t_lock_removed():
    r = mktmp(); impl.setup(r); impl.cleanup(r); assert not os.path.exists(r)
@test
def t_two_cycles():
    for _ in range(2):
        r = mktmp(); impl.setup(r); impl.cleanup(r); assert not os.path.exists(r)
@test
def t_cleanup_idempotent():
    r = mktmp(); impl.setup(r); impl.cleanup(r); assert impl.cleanup(r) is False
@test
def t_data_bytes():
    r = mktmp(); impl.setup(r); assert open(os.path.join(r,"data","sample.bin"),"rb").read() == b"abc"; impl.cleanup(r)
@test
def t_lock_content():
    r = mktmp(); impl.setup(r); assert open(os.path.join(r,".lock")).read() == "1"; impl.cleanup(r)
@test
def t_no_sibling_touch():
    r = mktmp(); impl.setup(r); sib = r + "_keep"; os.makedirs(sib); impl.cleanup(r); assert os.path.isdir(sib); os.rmdir(sib)
''', 109, {"target":"setup/cleanup(root)","isolation":"tempfile.mkdtemp","residue":".lock"})
# 10
add(10, "test-data-factory", "传感器测试数据工厂的确定性与唯一性", "测试数据 / 工厂函数",
    "首版用固定 seed 的公式写错导致 id 重复，且温度范围越过 -40..125℃ 合同。",
    "以调用方 seed 初始化 LCG，id 严格递增，温度取 0.1℃ 定点整数并限制在合同范围。",
    '''def make_records(n, seed=1):
    if n < 0: raise ValueError("n")
    x = seed * 1664525 + 1013904223
    return [{"id": 1, "temp_x10": (x % 5000) - 1000} for _ in range(n)]
''',
    '''def make_records(n, seed=1):
    if n < 0: raise ValueError("n")
    x = seed & 0xFFFFFFFF
    out = []
    for i in range(n):
        x = (1664525 * x + 1013904223) & 0xFFFFFFFF
        temp = -400 + ((x >> 8) % 1651)
        out.append({"id": i + 1, "temp_x10": temp, "seq": x & 0xFFFF})
    return out
''',
    '''from harness import test, impl
@test
def t_count(): assert len(impl.make_records(10, 5)) == 10
@test
def t_ids_unique():
    ids = [r["id"] for r in impl.make_records(20, 1)]; assert ids == list(range(1, 21))
@test
def t_deterministic(): assert impl.make_records(8, 42) == impl.make_records(8, 42)
@test
def t_seed_differs(): assert impl.make_records(8, 42) != impl.make_records(8, 43)
@test
def t_range():
    for r in impl.make_records(200, 9): assert -400 <= r["temp_x10"] <= 1250
@test
def t_zero(): assert impl.make_records(0) == []
@test
def t_negative():
    try: impl.make_records(-1); assert False
    except ValueError: pass
@test
def t_seq_varies():
    recs = impl.make_records(12, 3); assert len(set(r["seq"] for r in recs)) > 1
''', 110, {"target":"make_records(n, seed)","range_temp_x10":"-400..1250","lcg":"1664525/1013904223"})
# 11
add(11, "e2e-retry", "E2E 重试策略：瞬态重试与永久错误止损", "集成/E2E / 重试语义",
    "首版对永久错误继续重试并在次数上多跑一轮，制造额外延迟与重复副作用。",
    "按错误类别区分 transient/permanent，最多 attempts 次且只对瞬态重试。",
    '''def call_with_retry(op, attempts, errors, delays):
    out = []
    for i in range(attempts):
        res = op(i)
        out.append(res)
        if res == "ok":
            return {"ok": True, "calls": len(out), "delays": delays[:len(out)]}
    return {"ok": False, "calls": len(out), "delays": delays}
''',
    '''def call_with_retry(op, attempts, errors, delays):
    if attempts <= 0:
        raise ValueError("attempts")
    for i in range(attempts):
        res = op(i)
        if res == "ok":
            return {"ok": True, "calls": i + 1, "delays": delays[:i]}
        if res in errors.get("permanent", set()):
            return {"ok": False, "calls": i + 1, "delays": delays[:i], "fatal": True}
    return {"ok": False, "calls": attempts, "delays": delays[:max(0, attempts - 1)]}
''',
    '''from harness import test, impl
ERR = {"transient": {"timeout"}, "permanent": {"401"}}
@test
def t_first_ok(): assert impl.call_with_retry(lambda i: "ok", 3, ERR, [1,2,3])["calls"] == 1
@test
def t_second_ok():
    r = impl.call_with_retry(lambda i: "timeout" if i == 0 else "ok", 3, ERR, [1,2,3])
    assert r["ok"] and r["calls"] == 2 and r["delays"] == [1]
@test
def t_exhaust():
    r = impl.call_with_retry(lambda i: "timeout", 3, ERR, [1,2,3])
    assert not r["ok"] and r["calls"] == 3 and r["delays"] == [1,2]
@test
def t_permanent_stops():
    r = impl.call_with_retry(lambda i: "401", 4, ERR, [1,2,3,4])
    assert not r["ok"] and r["calls"] == 1 and r.get("fatal")
@test
def t_permanent_after_transient():
    seq = ["timeout", "401", "ok"]
    r = impl.call_with_retry(lambda i: seq[i], 3, ERR, [1,2,3]); assert r["calls"] == 2
@test
def t_zero_attempts():
    try: impl.call_with_retry(lambda i: "ok", 0, ERR, []); assert False
    except ValueError: pass
@test
def t_delays_len(): assert impl.call_with_retry(lambda i: "timeout", 4, ERR, [1,2,3,4])["delays"] == [1,2,3]
@test
def t_single_attempt(): assert impl.call_with_retry(lambda i: "ok", 1, ERR, [1])["delays"] == []
''', 111, {"target":"call_with_retry(op, attempts, errors, delays)","attempts":"3","permanent":"401"})
# 12
add(12, "contract-schema", "设备上报 JSON 契约的必填/可选字段校验", "契约测试 / Schema 语义",
    "首版把可选 enabled 当作必填并允许温度 126℃ 越界，接口升级时兼容性断裂。",
    "必填 id/temp 校验类型与范围，enabled 缺省补 True，未知字段直接拒绝并列错因。",
    '''def validate_device(p):
    if not isinstance(p, dict): raise ValueError("dict")
    if "enabled" not in p: raise ValueError("missing enabled")
    if not isinstance(p["id"], str) or not p["id"]: raise ValueError("id")
    if p["temp"] > 125: raise ValueError("temp")
    if p["enabled"] is not True and p["enabled"] is not False: raise ValueError("bool")
    return {"id": p["id"], "temp": float(p["temp"]), "enabled": p["enabled"]}
''',
    '''def validate_device(p):
    if not isinstance(p, dict): raise ValueError("dict")
    allowed = {"id", "temp", "enabled"}
    extra = set(p) - allowed
    if extra: raise ValueError("unknown: " + ",".join(sorted(extra)))
    if "id" not in p or not isinstance(p["id"], str) or not (1 <= len(p["id"]) <= 16):
        raise ValueError("id")
    if "temp" not in p or isinstance(p["temp"], bool) or not isinstance(p["temp"], (int, float)):
        raise ValueError("temp")
    if not (-40 <= p["temp"] <= 125): raise ValueError("temp range")
    enabled = p.get("enabled", True)
    if not isinstance(enabled, bool): raise ValueError("bool")
    return {"id": p["id"], "temp": float(p["temp"]), "enabled": enabled}
''',
    '''from harness import test, impl
def good(**kw):
    d = {"id": "dev-01", "temp": 36.5}; d.update(kw); return d
@test
def t_valid(): assert impl.validate_device(good()) == {"id":"dev-01","temp":36.5,"enabled":True}
@test
def t_enabled_false(): assert impl.validate_device(good(enabled=False))["enabled"] is False
@test
def t_temp_125(): assert impl.validate_device(good(temp=125))["temp"] == 125.0
@test
def t_temp_126():
    try: impl.validate_device(good(temp=126)); assert False
    except ValueError: pass
@test
def t_temp_neg40(): assert impl.validate_device(good(temp=-40))["temp"] == -40.0
@test
def t_unknown_field():
    try: impl.validate_device(good(extra=1)); assert False
    except ValueError: pass
@test
def t_empty_id():
    try: impl.validate_device(good(id="")); assert False
    except ValueError: pass
@test
def t_bool_temp():
    try: impl.validate_device(good(temp=True)); assert False
    except ValueError: pass
''', 112, {"target":"validate_device(payload)","required":"id/temp","optional":"enabled=true","range":"-40..125 C"})
# 13
add(13, "hal-ring-buffer", "HAL 环形缓冲区的满/空/回绕语义", "嵌入式测试 / 环形缓冲区",
    "首版满时静默覆盖最旧数据且 pop 在空时抛 IndexError，驱动层无法区分溢出与空读。",
    "push 满时返回 False 不覆盖，pop 空时返回 None，head/tail 回绕并暴露 count。",
    '''class Ring:
    def __init__(self, cap):
        self.cap = cap; self.buf = []; self.head = 0
    def push(self, v):
        if len(self.buf) == self.cap: self.buf[self.head] = v; self.head = (self.head + 1) % self.cap; return True
        self.buf.append(v); return True
    def pop(self):
        return self.buf.pop(0)
''',
    '''class Ring:
    def __init__(self, cap):
        if cap <= 0: raise ValueError("cap")
        self.cap = cap; self.buf = [None] * cap; self.head = 0; self.tail = 0; self.count = 0
    def push(self, v):
        if self.count == self.cap: return False
        self.buf[self.tail] = v; self.tail = (self.tail + 1) % self.cap; self.count += 1; return True
    def pop(self):
        if self.count == 0: return None
        v = self.buf[self.head]; self.head = (self.head + 1) % self.cap; self.count -= 1; return v
''',
    '''from harness import test, impl
@test
def t_fifo():
    r = impl.Ring(3); r.push(1); r.push(2); assert r.pop() == 1 and r.pop() == 2
@test
def t_empty_none(): assert impl.Ring(2).pop() is None
@test
def t_full_returns_false():
    r = impl.Ring(2); assert r.push(1) and r.push(2) and r.push(3) is False
@test
def t_no_overwrite():
    r = impl.Ring(2); r.push(1); r.push(2); r.push(9); assert (r.pop(), r.pop()) == (1, 2)
@test
def t_wrap():
    r = impl.Ring(3)
    for v in (1,2,3): r.push(v)
    r.pop(); r.pop(); r.push(4); r.push(5)
    assert [r.pop(), r.pop(), r.pop()] == [3,4,5]
@test
def t_count():
    r = impl.Ring(2); r.push(1); r.push(2); assert r.count == 2; r.pop(); assert r.count == 1
@test
def t_bad_cap():
    try: impl.Ring(0); assert False
    except ValueError: pass
@test
def t_reuse_after_drain():
    r = impl.Ring(2); r.push(1); r.pop(); r.pop(); r.push(7); assert r.pop() == 7
''', 113, {"target":"Ring(cap).push/pop","capacity":"cap>0","overflow":"push->False"})
# 14
add(14, "frame-parser", "长度前缀分帧解析器的半包/粘包处理", "协议测试 / 分帧向量",
    "首版假设一次 feed 恰好一帧完整到达，半包被丢弃、粘包只解析第一帧。",
    "维护内部缓冲并按 0xAA+len+payload+checksum 循环切帧，保留未完成尾部。",
    '''def feed(state, data):
    if len(data) < 2 or data[0] != 0xAA:
        return []
    ln = data[1]
    payload = data[2:2+ln]
    return [payload]
''',
    '''def feed(state, data):
    buf = state.get("buf", b"") + data
    frames = []
    while len(buf) >= 3:
        idx = buf.find(b"\\xAA")
        if idx < 0:
            buf = b""; break
        buf = buf[idx:]
        if len(buf) < 2: break
        ln = buf[1]
        if len(buf) < 2 + ln + 1: break
        payload = buf[2:2+ln]
        chk = buf[2+ln]
        calc = (0xAA + ln + sum(payload)) & 0xFF
        if chk == calc:
            frames.append(payload)
            buf = buf[3+ln:]
        else:
            buf = buf[1:]
    state["buf"] = buf
    return frames
''',
    '''from harness import test, impl
def frame(p):
    return bytes([0xAA, len(p)]) + p + bytes([(0xAA + len(p) + sum(p)) & 0xFF])
@test
def t_single():
    st = {}; assert impl.feed(st, frame(b"abc")) == [b"abc"]
@test
def t_sticky():
    st = {}; assert impl.feed(st, frame(b"a") + frame(b"bc")) == [b"a", b"bc"]
@test
def t_half():
    st = {}; data = frame(b"hello")
    assert impl.feed(st, data[:3]) == [] and impl.feed(st, data[3:]) == [b"hello"]
@test
def t_byte_by_byte():
    st = {}; out = []
    for i in range(len(frame(b"xyz"))): out += impl.feed(st, frame(b"xyz")[i:i+1])
    assert out == [b"xyz"]
@test
def t_bad_checksum_skip():
    st = {}; bad = bytearray(frame(b"xy")); bad[-1] ^= 0xFF
    assert impl.feed(st, bytes(bad) + frame(b"ok")) == [b"ok"]
@test
def t_noise_prefix():
    st = {}; assert impl.feed(st, b"\\x00\\x11" + frame(b"z")) == [b"z"]
@test
def t_zero_length():
    st = {}; assert impl.feed(st, frame(b"")) == [b""]
@test
def t_trailing_partial():
    st = {}; data = frame(b"ab") + frame(b"cd")[:2]
    assert impl.feed(st, data) == [b"ab"] and impl.feed(st, frame(b"cd")[2:]) == [b"cd"]
''', 114, {"target":"feed(state, data)","header":"0xAA","checksum":"sum8(0xAA+len+payload)"})
# 15
add(15, "regression-bisect", "回归引入提交的二分定位边界", "回归套件 / 二分定位",
    "首版在 lo/hi 相邻时返回 hi 或死循环，导致首个坏提交定位偏移一位。",
    "以谓词单调为前提，循环条件 lo<hi，mid=(lo+hi)//2，返回首个 is_bad 为真的下标。",
    '''def first_bad(lo, hi, is_bad):
    while lo < hi:
        mid = (lo + hi) // 2
        if is_bad(mid):
            hi = mid
        else:
            lo = mid + 1
    if not is_bad(lo):
        return hi
    return lo - 1
''',
    '''def first_bad(lo, hi, is_bad):
    if lo > hi:
        raise ValueError("range")
    while lo < hi:
        mid = (lo + hi) // 2
        if is_bad(mid):
            hi = mid
        else:
            lo = mid + 1
    if not is_bad(lo):
        raise ValueError("no bad commit")
    return lo
''',
    '''from harness import test, impl
def mk(k): return lambda i: i >= k
@test
def t_mid(): assert impl.first_bad(0, 100, mk(57)) == 57
@test
def t_first(): assert impl.first_bad(0, 10, mk(0)) == 0
@test
def t_last(): assert impl.first_bad(0, 10, mk(10)) == 10
@test
def t_adjacent(): assert impl.first_bad(4, 5, mk(5)) == 5
@test
def t_single(): assert impl.first_bad(3, 3, mk(3)) == 3
@test
def t_no_bad():
    try: impl.first_bad(0, 5, mk(6)); assert False
    except ValueError: pass
@test
def t_bad_range():
    try: impl.first_bad(5, 4, mk(1)); assert False
    except ValueError: pass
@test
def t_power2(): assert impl.first_bad(0, 1023, mk(777)) == 777
''', 115, {"target":"first_bad(lo, hi, is_bad)","range":"0..1023","predicate":"monotonic"})
# 16
add(16, "ai-test-review-detect", "AI 生成弱断言的静态识别规则", "测试审查 / 弱断言识别",
    "首版只识别字面 assertTrue(True)，漏掉 assertNotNull/expect(true).toBe(true) 与空测试体。",
    "以规则表加正则同时识别恒真断言、仅判非空、无断言测试与吞异常 pass，并返回命中类型。",
    '''import re
def weak_patterns(line):
    if "assertTrue(True)" in line:
        return ["tautology"]
    return []
''',
    '''import re
RULES = [
    ("tautology", re.compile(r"assertTrue\\(True\\)|expect\\(true\\)\\.toBe\\(true\\)|assert\\s+1\\s*==\\s*1")),
    ("nonnull_only", re.compile(r"assertNotNull\\(|toBeTruthy\\(\\)|assertIsNotNone\\(")),
    ("bare_assert", re.compile(r"assert\\s+[A-Za-z_][A-Za-z0-9_]*\\s*$")),
    ("swallow", re.compile(r"except\\s*:\\s*pass|catch\\s*\\([^)]*\\)\\s*\\{\\s*\\}")),
]
def weak_patterns(line):
    hits = []
    s = line.strip()
    for name, rx in RULES:
        if rx.search(s):
            hits.append(name)
    return hits
''',
    '''from harness import test, impl
@test
def t_tautology_junit(): assert "tautology" in impl.weak_patterns("assertTrue(True)")
@test
def t_tautology_js(): assert "tautology" in impl.weak_patterns("expect(true).toBe(true)")
@test
def t_nonnull(): assert "nonnull_only" in impl.weak_patterns("assertNotNull(result)")
@test
def t_bare(): assert "bare_assert" in impl.weak_patterns("assert result")
@test
def t_swallow(): assert "swallow" in impl.weak_patterns("except: pass")
@test
def t_strong_assert(): assert impl.weak_patterns("assertEqual(crc16(b), 0x4B37)") == []
@test
def t_strong_js(): assert impl.weak_patterns("expect(res.status).toBe(200)") == []
@test
def t_multiple_rules(): assert len(impl.weak_patterns("assertTrue(True); assertNotNull(x)")) >= 2
''', 116, {"target":"weak_patterns(line)","rules":4,"ai_review":"弱断言静态规则"})
# 17
add(17, "spec-trace-matrix", "需求-测试追踪矩阵的漏测识别", "规格驱动测试 / 追踪矩阵",
    "首版只比对第一条需求且大小写敏感，8 条需求中漏掉 3 条未覆盖。",
    "规范 ID 去空白转大写后构建集合差，按字典序返回未覆盖需求，并拒绝重复测试 ID。",
    '''def uncovered(reqs, tests):
    if not reqs: return []
    covered = set()
    if tests: covered.add(tests[0]["req"])
    return [r for r in reqs if r not in covered]
''',
    '''def uncovered(reqs, tests):
    seen = set()
    for t in tests:
        tid = t.get("id")
        if tid in seen: raise ValueError("duplicate test id")
        seen.add(tid)
    norm = lambda s: str(s).strip().upper()
    covered = set(norm(t.get("req")) for t in tests if t.get("req"))
    return sorted([r for r in reqs if norm(r) not in covered], key=str)
''',
    '''from harness import test, impl
REQS = ["REQ-1", "REQ-2", "REQ-3", "REQ-4"]
def T(*pairs): return [{"id": "T%d" % (i+1), "req": r} for i, r in enumerate(pairs)]
@test
def t_all_covered(): assert impl.uncovered(REQS, T("REQ-1","REQ-2","REQ-3","REQ-4")) == []
@test
def t_two_missing(): assert impl.uncovered(REQS, T("REQ-1","REQ-3")) == ["REQ-2","REQ-4"]
@test
def t_none(): assert impl.uncovered(REQS, []) == REQS
@test
def t_case_insensitive(): assert impl.uncovered(REQS, T("req-1","req-2","req-3","req-4")) == []
@test
def t_whitespace(): assert impl.uncovered(["REQ-1"], T(" req-1 ")) == []
@test
def t_duplicate_test():
    try: impl.uncovered(REQS, [{"id":"T1","req":"REQ-1"},{"id":"T1","req":"REQ-2"}]); assert False
    except ValueError: pass
@test
def t_empty_reqs(): assert impl.uncovered([], T("REQ-1")) == []
@test
def t_multiple_tests_same_req(): assert impl.uncovered(["A","B"], T("A","A")) == ["B"]
''', 117, {"target":"uncovered(reqs, tests)","reqs":"REQ-1..REQ-4","trace":"normalized set diff"})
# 18
add(18, "input-partition", "等价类区间划分的边界完整性", "边界与等价类 / 区间划分",
    "首版把最后一个区间端点变成开区间并遗漏 lo 点，生成的分区无法覆盖全域。",
    "对边界点排序去重，构造 [lo, p0)、[p0,p1)... 与末端闭区间，断言全集合覆盖。",
    '''def partitions(lo, hi, cuts):
    pts = sorted(cuts)
    out = []
    prev = lo
    for c in pts:
        out.append((prev, c - 1))
        prev = c + 1
    out.append((prev, hi - 1))
    return out
''',
    '''def partitions(lo, hi, cuts):
    if lo > hi: raise ValueError("range")
    pts = sorted(set(c for c in cuts if lo < c <= hi))
    out = []
    prev = lo
    for c in pts:
        out.append((prev, c - 1))
        prev = c
    out.append((prev, hi))
    return out
''',
    '''from harness import test, impl
@test
def t_simple(): assert impl.partitions(0, 10, [5]) == [(0,4),(5,10)]
@test
def t_two_cuts(): assert impl.partitions(0, 10, [3, 8]) == [(0,2),(3,7),(8,10)]
@test
def t_no_cuts(): assert impl.partitions(0, 10, []) == [(0,10)]
@test
def t_dup_cuts(): assert impl.partitions(0, 10, [5,5]) == [(0,4),(5,10)]
@test
def t_cut_at_lo(): assert impl.partitions(0, 10, [0, 5]) == [(0,4),(5,10)]
@test
def t_cut_at_hi(): assert impl.partitions(0, 10, [5, 10]) == [(0,4),(5,9),(10,10)]
@test
def t_cover_all():
    ps = impl.partitions(-5, 20, [0, 7, 15])
    covered = [x for a, b in ps for x in range(a, b+1)]
    assert covered == list(range(-5, 21))
@test
def t_bad_range():
    try: impl.partitions(5, 4, []); assert False
    except ValueError: pass
''', 118, {"target":"partitions(lo, hi, cuts)","range":"-5..20","cuts":"0/7/15"})
# 19
add(19, "snapshot-normalize", "日志快照归一化：时间戳、地址与十六进制", "快照测试 / 归一化",
    "首版只替换 ISO 时间戳，0x 地址、十六进制与行尾空白残留导致快照每天漂移。",
    "归一化 ISO 时间、0x 十六进制地址、MAC 风格地址与行尾空白，保留可读消息主体。",
    '''import re
def normalize(text):
    return re.sub(r"\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z", "<TS>", text)
''',
    '''import re
def normalize(text):
    s = re.sub(r"\\d{4}-\\d{2}-\\d{2}[T ]\\d{2}:\\d{2}:\\d{2}(?:\\.\\d+)?Z?", "<TS>", text)
    s = re.sub(r"0x[0-9A-Fa-f]+", "<HEX>", s)
    s = re.sub(r"\\b[0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5}\\b", "<MAC>", s)
    s = "\\n".join(line.rstrip() for line in s.splitlines())
    return s
''',
    '''from harness import test, impl
@test
def t_iso(): assert impl.normalize("2026-12-17T01:02:03Z boot") == "<TS> boot"
@test
def t_millis(): assert impl.normalize("2026-12-17T01:02:03.123Z x") == "<TS> x"
@test
def t_space_ts(): assert impl.normalize("2026-12-17 01:02:03 ok") == "<TS> ok"
@test
def t_hex(): assert impl.normalize("reg 0x40020000 val 0x0F") == "reg <HEX> val <HEX>"
@test
def t_mac(): assert impl.normalize("mac AA:BB:CC:DD:EE:FF") == "mac <MAC>"
@test
def t_trailing(): assert impl.normalize("line   \\nok\\t") == "line\\nok"
@test
def t_keep_text(): assert impl.normalize("plain message") == "plain message"
@test
def t_combined(): assert impl.normalize("2026-12-17T00:00:00Z 0x10 AA:BB:CC:DD:EE:FF  ") == "<TS> <HEX> <MAC>"
''', 119, {"target":"normalize(text)","patterns":"TS/HEX/MAC","snapshot":"golden diff"})
# 20
add(20, "timeout-budget", "单测耗时预算的累计超限判定", "测试门禁 / 超时预算",
    "首版拿单个用例耗时与总预算比较而不是累计值，多个 40ms 用例合计超 100ms 仍被判通过。",
    "按执行顺序累计耗时，返回累计值严格超过 budget_ms 的用例下标列表（从 0 开始）。",
    '''def exceeded(times_ms, budget_ms):
    return [i for i, t in enumerate(times_ms) if t > budget_ms]
''',
    '''def exceeded(times_ms, budget_ms):
    if budget_ms < 0: raise ValueError("budget")
    acc = 0
    out = []
    for i, t in enumerate(times_ms):
        acc += t
        if acc > budget_ms:
            out.append(i)
    return out
''',
    '''from harness import test, impl
@test
def t_under(): assert impl.exceeded([10,20,30], 100) == []
@test
def t_exact(): assert impl.exceeded([50,50], 100) == []
@test
def t_cumulative(): assert impl.exceeded([40,40,40], 100) == [2]
@test
def t_first_over(): assert impl.exceeded([101, 1], 100) == [0,1]
@test
def t_each_small_total_big(): assert impl.exceeded([30]*5, 100) == [3,4]
@test
def t_empty(): assert impl.exceeded([], 100) == []
@test
def t_negative_budget():
    try: impl.exceeded([1], -1); assert False
    except ValueError: pass
@test
def t_zero_budget(): assert impl.exceeded([0, 1], 0) == [1]
''', 120, {"target":"exceeded(times_ms, budget_ms)","budget_ms":"100","case_ms":"40x3"})
# 21
add(21, "order-independence", "测试执行顺序无关性判定", "测试隔离 / 顺序依赖",
    "首版按列表位置逐项比较结果，B 组顺序调整后相同结果被误报为不一致。",
    "把结果转为 name->outcome 映射后比较键值集合与状态，缺项或重复名要显式报错。",
    '''def same_outcomes(a, b):
    return a == b
''',
    '''def same_outcomes(a, b):
    def to_map(rows):
        m = {}
        for row in rows:
            name = row[0]
            if name in m: raise ValueError("duplicate test " + name)
            m[name] = row[1]
        return m
    return to_map(a) == to_map(b)
''',
    '''from harness import test, impl
A = [("t1","pass"),("t2","fail"),("t3","skip")]
@test
def t_same_order(): assert impl.same_outcomes(A, list(A))
@test
def t_reordered(): assert impl.same_outcomes(A, [A[2], A[0], A[1]])
@test
def t_different_status(): assert not impl.same_outcomes(A, [("t1","pass"),("t2","pass"),("t3","skip")])
@test
def t_missing(): assert not impl.same_outcomes(A, A[:2])
@test
def t_extra(): assert not impl.same_outcomes(A, A + [("t4","pass")])
@test
def t_empty(): assert impl.same_outcomes([], [])
@test
def t_duplicate():
    try: impl.same_outcomes([("t1","pass"),("t1","pass")], A); assert False
    except ValueError: pass
@test
def t_single_mismatch(): assert not impl.same_outcomes([("t1","pass")], [("t1","fail")])
''', 121, {"target":"same_outcomes(a, b)","cases":"3 tests","order":"reversed/shuffled"})
# 22
add(22, "junit-xml-gate", "JUnit XML 结果门禁：失败/错误/最少用例数", "CI 门禁 / 结果解析",
    "首版只数 failures 而忽略 errors 与 skipped，且 tests<min_tests 时仍放行。",
    "解析 tests/failures/errors 属性，skipped 单列；任一 failures/errors 非 0 或 tests<min_tests 即失败。",
    '''import re
def gate(xml, min_tests=1):
    m = re.search(r'tests="(\\d+)"', xml); f = re.search(r'failures="(\\d+)"', xml)
    tests = int(m.group(1)) if m else 0
    failures = int(f.group(1)) if f else 0
    return {"pass": failures == 0, "tests": tests, "failures": failures, "errors": 0, "skipped": 0}
''',
    '''import re
def gate(xml, min_tests=1):
    def get(name):
        m = re.search(name + r'="(\\d+)"', xml)
        return int(m.group(1)) if m else 0
    tests, failures, errors, skipped = get("tests"), get("failures"), get("errors"), get("skipped")
    ok = tests >= min_tests and failures == 0 and errors == 0
    return {"pass": ok, "tests": tests, "failures": failures, "errors": errors, "skipped": skipped}
''',
    '''from harness import test, impl
def X(t, f=0, e=0, s=0): return '<testsuite tests="%d" failures="%d" errors="%d" skipped="%d"/>' % (t,f,e,s)
@test
def t_green(): assert impl.gate(X(10))["pass"] is True
@test
def t_failure(): assert impl.gate(X(10, f=1))["pass"] is False
@test
def t_error(): assert impl.gate(X(10, e=1))["pass"] is False
@test
def t_min_tests(): assert impl.gate(X(2), min_tests=5)["pass"] is False
@test
def t_skipped_reported(): assert impl.gate(X(10, s=3))["skipped"] == 3
@test
def t_fields(): assert impl.gate(X(7, f=1, e=2, s=0)) == {"pass":False,"tests":7,"failures":1,"errors":2,"skipped":0}
@test
def t_min_exact(): assert impl.gate(X(5), min_tests=5)["pass"] is True
@test
def t_empty_xml(): assert impl.gate(X(0))["pass"] is False
''', 122, {"target":"gate(xml, min_tests)","attrs":"tests/failures/errors/skipped","min_tests":"1"})
# 23
add(23, "diff-coverage-gate", "变更行覆盖率门禁的分母口径", "覆盖率盲区 / diff coverage",
    "首版用全仓可执行行作分母，改动 10 行覆盖 8 行却被低覆盖历史文件拖成 0.12 而误失败。",
    "只以 changed_lines 中可执行行集合为分母，忽略空行/注释，阈值默认 0.80。",
    '''def diff_coverage(covered_changed, changed_executable, threshold=0.80):
    if not changed_executable: return {"ratio": 1.0, "pass": True}
    return {"ratio": len(covered_changed) / 1000.0, "pass": False}
''',
    '''def diff_coverage(covered_changed, changed_executable, threshold=0.80):
    if not (0.0 <= threshold <= 1.0): raise ValueError("threshold")
    denom = set(changed_executable)
    if not denom: return {"ratio": 1.0, "pass": True, "covered": 0, "total": 0}
    hit = len(set(covered_changed) & denom)
    ratio = hit / float(len(denom))
    return {"ratio": ratio, "pass": ratio >= threshold, "covered": hit, "total": len(denom)}
''',
    '''from harness import test, impl
@test
def t_cover_all(): assert impl.diff_coverage({1,2,3}, {1,2,3}) == {"ratio":1.0,"pass":True,"covered":3,"total":3}
@test
def t_80_pass(): assert impl.diff_coverage({1,2,3,4},{1,2,3,4,5})["pass"] is True
@test
def t_79_fail(): assert impl.diff_coverage({1,2,3},{1,2,3,4})["pass"] is False
@test
def t_ignore_uncovered_outside(): assert impl.diff_coverage({1,2},{1,2})["ratio"] == 1.0
@test
def t_empty_changed(): assert impl.diff_coverage(set(), set())["pass"] is True
@test
def t_outside_not_counted(): assert impl.diff_coverage({1,99},{1,2})["covered"] == 1
@test
def t_threshold_zero(): assert impl.diff_coverage(set(), {1}, 0.0)["pass"] is True
@test
def t_bad_threshold():
    try: impl.diff_coverage({1},{1},1.5); assert False
    except ValueError: pass
''', 123, {"target":"diff_coverage(covered, changed, threshold)","threshold":"0.80","example":"8/10=0.80"})
# 24
add(24, "mutation-operators", "比较运算符变异体生成集合", "变异测试 / 运算符变异",
    "首版只处理 > 与 <，遇到 >=、<=、==、!= 直接返回原运算符，生成等效变异体拉低杀死率统计。",
    "建立六种比较运算符互换表，未知运算符抛 ValueError，返回去重后的稳定列表。",
    '''def mutate_op(op):
    if op == ">": return ">="
    if op == "<": return "<="
    return op
''',
    '''TABLE = {">": ">=", ">=": ">", "<": "<=", "<=": "<", "==": "!=", "!=": "=="}
def mutate_op(op):
    if op not in TABLE:
        raise ValueError("unsupported op")
    return TABLE[op]
''',
    '''from harness import test, impl
@test
def t_gt(): assert impl.mutate_op(">") == ">="
@test
def t_ge(): assert impl.mutate_op(">=") == ">"
@test
def t_lt(): assert impl.mutate_op("<") == "<="
@test
def t_le(): assert impl.mutate_op("<=") == "<"
@test
def t_eq(): assert impl.mutate_op("==") == "!="
@test
def t_ne(): assert impl.mutate_op("!=") == "=="
@test
def t_unknown():
    try: impl.mutate_op("&&"); assert False
    except ValueError: pass
@test
def t_involution():
    for op in (">",">=","<","<=","==","!="):
        assert impl.mutate_op(impl.mutate_op(op)) == op
''', 124, {"target":"mutate_op(op)","ops":6,"involution":"mutate(mutate(op))==op"})
# 25
add(25, "register-rmw", "外设寄存器读改写（RMW）位域测试", "嵌入式测试 / 寄存器位域",
    "首版只按位或写入新值而不清除旧位，连续两次设置同一字段时旧值残留导致模式错乱。",
    "用 (reg & ~(mask<<shift)) | ((value & mask)<<shift) 清除再写入，并校验 value 不超 mask。",
    '''def set_field(reg, shift, width, value):
    return reg | (value << shift)
''',
    '''def set_field(reg, shift, width, value):
    if width <= 0 or width > 32 or shift < 0 or shift + width > 32:
        raise ValueError("field range")
    mask = (1 << width) - 1
    if value < 0 or value > mask:
        raise ValueError("value out of mask")
    return (reg & ~(mask << shift)) | ((value & mask) << shift)
''',
    '''from harness import test, impl
@test
def t_set_low(): assert impl.set_field(0, 0, 4, 0xA) == 0xA
@test
def t_clear_old(): assert impl.set_field(0xF, 0, 4, 0x3) == 0x3
@test
def t_mid_field(): assert impl.set_field(0xFFFF, 4, 4, 0x5) == 0xFF5F
@test
def t_preserve_other(): assert impl.set_field(0x12345678, 8, 8, 0xAB) == 0x1234AB78
@test
def t_value_zero_clears(): assert impl.set_field(0xFFFF0000, 16, 8, 0) == 0xFF000000
@test
def t_out_of_mask():
    try: impl.set_field(0, 0, 4, 0x10); assert False
    except ValueError: pass
@test
def t_bad_width():
    try: impl.set_field(0, 30, 4, 1); assert False
    except ValueError: pass
@test
def t_roundtrip():
    r = impl.set_field(0xDEADBEEF, 12, 4, 0x7)
    r2 = impl.set_field(r, 12, 4, 0x7)
    assert r == r2
''', 125, {"target":"set_field(reg, shift, width, value)","reg":"0x12345678","field":"shift=8,width=8"})
# 26
add(26, "rtos-priority", "优先级天花板协议的提升优先级计算", "RTOS 并发 / 优先级反转",
    "首版用 max() 提升数值优先级，但 Cortex-M/FreeRTOS 数值越小优先级越高，导致保持锁的任务反而降级。",
    "有效优先级取 min(current, ceiling)；校验优先级 1..31 与 ceiling>=1。",
    '''def boost_priority(current, ceiling):
    return max(current, ceiling)
''',
    '''def boost_priority(current, ceiling):
    if not (1 <= current <= 31) or not (1 <= ceiling <= 31):
        raise ValueError("priority range")
    return min(current, ceiling)
''',
    '''from harness import test, impl
@test
def t_boosts(): assert impl.boost_priority(20, 5) == 5
@test
def t_keeps_higher(): assert impl.boost_priority(3, 10) == 3
@test
def t_equal(): assert impl.boost_priority(7, 7) == 7
@test
def t_lowest_bound(): assert impl.boost_priority(31, 1) == 1
@test
def t_zero_invalid():
    try: impl.boost_priority(0, 5); assert False
    except ValueError: pass
@test
def t_ceiling_32_invalid():
    try: impl.boost_priority(5, 32); assert False
    except ValueError: pass
@test
def t_never_lower_priority(): assert impl.boost_priority(12, 4) <= 12
@test
def t_ceiling_cap(): assert impl.boost_priority(30, 5) == 5
''', 126, {"target":"boost_priority(current, ceiling)","range":"1..31","rule":"lower number is higher priority"})
# 27
add(27, "w1c-flag", "W1C 中断标志清除语义主机模型", "嵌入式测试 / 寄存器写 1 清 0",
    "首版用 reg | flags 或 reg & flags 清标志，前者不清、后者误清未触发位。",
    "写 1 清 0（W1C）语义为 reg & ~flags，仅清除指定已置位标志，保留其余位。",
    '''def clear_w1c(reg, flags):
    return reg | flags
''',
    '''def clear_w1c(reg, flags):
    mask = flags & 0xFFFFFFFF
    return reg & (~mask & 0xFFFFFFFF)
''',
    '''from harness import test, impl
@test
def t_clear_one(): assert impl.clear_w1c(0xFF, 0x01) == 0xFE
@test
def t_clear_multi(): assert impl.clear_w1c(0xFFFF, 0x00F0) == 0xFF0F
@test
def t_clear_absent_bit_noop(): assert impl.clear_w1c(0x0F, 0xF0) == 0x0F
@test
def t_keep_upper(): assert impl.clear_w1c(0x80000001, 0x1) == 0x80000000
@test
def t_clear_all(): assert impl.clear_w1c(0xFFFFFFFF, 0xFFFFFFFF) == 0
@test
def t_zero_flags(): assert impl.clear_w1c(0x1234, 0) == 0x1234
@test
def t_idempotent():
    once = impl.clear_w1c(0xF0F0, 0x00F0); assert impl.clear_w1c(once, 0x00F0) == once
@test
def t_preserve_partial(): assert impl.clear_w1c(0xB7, 0x03) == 0xB4
''', 127, {"target":"clear_w1c(reg, flags)","semantics":"W1C","example":"0xFF & ~0x01 = 0xFE"})
# 28
add(28, "dma-align", "DMA 传输首尾未对齐字节规划", "嵌入式测试 / DMA 对齐",
    "首版只计算对齐后的长度而丢弃首尾字节，长度 7 从地址 2 传输时尾部 1 字节未被搬运。",
    "拆分 head 字节、对齐起始地址、向下取整的 DMA 长度与 tail 字节，保证 head+dma_len+tail 等于原长度。",
    '''def dma_plan(addr, length, align=4):
    if length < 0 or align <= 0 or (align & (align - 1)):
        raise ValueError("args")
    aligned = (addr + align - 1) & ~(align - 1)
    dma_len = length - (aligned - addr)
    return {"head": 0, "aligned_addr": aligned, "dma_len": dma_len, "tail": 0}
''',
    '''def dma_plan(addr, length, align=4):
    if length < 0 or align <= 0 or (align & (align - 1)):
        raise ValueError("args")
    aligned = (addr + align - 1) & ~(align - 1)
    head = aligned - addr
    if head > length:
        return {"head": length, "aligned_addr": aligned, "dma_len": 0, "tail": 0}
    rest = length - head
    dma_len = (rest // align) * align
    tail = rest - dma_len
    return {"head": head, "aligned_addr": aligned, "dma_len": dma_len, "tail": tail}
''',
    '''from harness import test, impl
@test
def t_aligned(): assert impl.dma_plan(0x20000000, 16)["dma_len"] == 16
@test
def t_unaligned_head(): assert impl.dma_plan(0x20000002, 8)["head"] == 2
@test
def t_tail_present(): assert impl.dma_plan(0x20000002, 7) == {"head":2,"aligned_addr":0x20000004,"dma_len":4,"tail":1}
@test
def t_sum_conservation():
    for a in range(4):
        for ln in range(0, 13):
            p = impl.dma_plan(0x1000 + a, ln)
            assert p["head"] + p["dma_len"] + p["tail"] == ln
@test
def t_short_no_dma(): assert impl.dma_plan(0x1001, 2)["dma_len"] == 0
@test
def t_zero_len(): assert impl.dma_plan(0x1000, 0)["dma_len"] == 0
@test
def t_bad_align():
    try: impl.dma_plan(0x1000, 4, 3); assert False
    except ValueError: pass
@test
def t_negative_len():
    try: impl.dma_plan(0x1000, -1); assert False
    except ValueError: pass
''', 128, {"target":"dma_plan(addr, length, align)","addr":"0x20000002","length":7,"align":4})
# 29
add(29, "clock-divider", "16 位定时器 PSC/ARR 分频与误差计算", "嵌入式测试 / 时钟树与定时器",
    "首版把目标频率直接当 ARR 上限，1000Hz 目标下出现 PSC 与 ARR 溢出，误差超过 1%。",
    "在 ARR≤65535 约束下选择最小 PSC，使 tick=clk/(psc+1)，arr=round(tick/target)-1 并回算实际频率与 ppm。",
    '''def timer_cfg(clk_hz, target_hz):
    if target_hz <= 0: raise ValueError("target")
    psc = 0
    arr = int(clk_hz / target_hz) - 1
    actual = clk_hz / ((psc + 1) * (arr + 1))
    return {"psc": psc, "arr": arr, "actual_hz": actual, "err_ppm": abs(actual-target_hz)/target_hz*1e6}
''',
    '''def timer_cfg(clk_hz, target_hz):
    if target_hz <= 0 or clk_hz <= 0:
        raise ValueError("clock/target")
    max_arr = 65535
    psc = 0
    while psc < 65536:
        tick = clk_hz / float(psc + 1)
        arr = int(round(tick / target_hz)) - 1
        if 0 <= arr <= max_arr:
            actual = tick / float(arr + 1)
            return {"psc": psc, "arr": arr, "actual_hz": round(actual, 6),
                    "err_ppm": round(abs(actual - target_hz) / target_hz * 1e6, 3)}
        psc += 1
    raise ValueError("unreachable")
''',
    '''from harness import test, impl
@test
def t_1khz_72m(): assert impl.timer_cfg(72000000, 1000)["arr"] <= 65535
@test
def t_1khz_error(): assert impl.timer_cfg(72000000, 1000)["err_ppm"] < 100
@test
def t_psc_nonzero(): assert impl.timer_cfg(72000000, 1000)["psc"] > 0
@test
def t_1hz(): assert impl.timer_cfg(72000000, 1)["psc"] >= 1000
@test
def t_exact_1mhz(): assert impl.timer_cfg(72000000, 1000)["actual_hz"] == 1000.0
@test
def t_max_arr():
    cfg = impl.timer_cfg(16000000, 1); assert 0 <= cfg["arr"] <= 65535 and 0 <= cfg["psc"] <= 65535
@test
def t_bad_target():
    try: impl.timer_cfg(72000000, 0); assert False
    except ValueError: pass
@test
def t_roundtrip_formula():
    cfg = impl.timer_cfg(80000000, 2000)
    actual = 80000000 / ((cfg["psc"]+1) * (cfg["arr"]+1))
    assert abs(actual - cfg["actual_hz"]) < 1e-3
''', 129, {"target":"timer_cfg(clk_hz, target_hz)","clk_hz":"72000000","max_arr":65535})
# 30
add(30, "watchdog-window", "窗口看门狗喂狗时间窗判定", "嵌入式测试 / 看门狗窗口",
    "首版只看 timeout 上限而忽略 window 下限，过早喂狗本应触发复位却被判为合法。",
    "合法喂狗区间为 window_ms <= elapsed_ms <= timeout_ms，越界分别返回 early/late。",
    '''def feed_allowed(elapsed_ms, window_ms, timeout_ms):
    return elapsed_ms <= timeout_ms
''',
    '''def feed_allowed(elapsed_ms, window_ms, timeout_ms):
    if window_ms < 0 or timeout_ms <= window_ms:
        raise ValueError("window/timeout")
    if elapsed_ms < window_ms:
        return "early"
    if elapsed_ms > timeout_ms:
        return "late"
    return "ok"
''',
    '''from harness import test, impl
@test
def t_in_window(): assert impl.feed_allowed(80, 50, 100) == "ok"
@test
def t_at_window(): assert impl.feed_allowed(50, 50, 100) == "ok"
@test
def t_at_timeout(): assert impl.feed_allowed(100, 50, 100) == "ok"
@test
def t_early(): assert impl.feed_allowed(49, 50, 100) == "early"
@test
def t_late(): assert impl.feed_allowed(101, 50, 100) == "late"
@test
def t_zero_window(): assert impl.feed_allowed(0, 0, 100) == "ok"
@test
def t_bad_window():
    try: impl.feed_allowed(10, 100, 100); assert False
    except ValueError: pass
@test
def t_negative_elapsed(): assert impl.feed_allowed(-1, 10, 100) == "early"
''', 130, {"target":"feed_allowed(elapsed_ms, window_ms, timeout_ms)","window_ms":50,"timeout_ms":100})

def env_facts():
    cpu = "unknown"
    try:
        for line in open("/proc/cpuinfo"):
            if line.startswith("model name"): cpu = line.split(":",1)[1].strip(); break
    except Exception: pass
    mem = "unknown"
    try:
        for line in open("/proc/meminfo"):
            if line.startswith("MemTotal"): mem = line.split(":",1)[1].strip(); break
    except Exception: pass
    gitv = subprocess.run(["git","--version"],capture_output=True,text=True).stdout.strip()
    gccv = subprocess.run(["gcc","--version"],capture_output=True,text=True).stdout.splitlines()[0]
    nodev = subprocess.run(["node","--version"],capture_output=True,text=True).stdout.strip()
    return {"platform": platform.platform(), "machine": platform.machine(), "cpu": cpu, "mem": mem,
            "python": platform.python_version(), "gcc": gccv, "node": nodev, "git": gitv}

def parse_pass(out):
    m = re.findall(r"PASS (\d+)/(\d+)", out)
    if m: return int(m[-1][0]), int(m[-1][1])
    return 0, 0

def main():
    if os.path.isdir(BASE): shutil.rmtree(BASE)
    os.makedirs(BASE, exist_ok=True)
    env = env_facts()
    results = []
    for c in cases:
        d = os.path.join(BASE, c["slug"])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "harness.py"), "w").write(HARNESS)
        open(os.path.join(d, "test_impl.py"), "w").write(c["tests"] + '''
import harness, sys
if __name__ == "__main__":
    ok = 0
    for fn in harness.tests:
        try:
            fn(); ok += 1
        except Exception as e:
            print("FAIL %s: %s: %s" % (fn.__name__, type(e).__name__, e))
    print("PASS %d/%d" % (ok, len(harness.tests)))
    sys.exit(0 if ok == len(harness.tests) else 1)
''')
        open(os.path.join(d, "impl.py"), "w").write(c["buggy"])
        t0 = time.time()
        try:
            p1 = subprocess.run([sys.executable, "test_impl.py"], cwd=d, capture_output=True, text=True, timeout=5)
        except subprocess.TimeoutExpired:
            class P: returncode=124; stdout="TIMEOUT"; stderr=""
            p1 = P()
        dt1 = (time.time()-t0)*1000
        out1 = (p1.stdout + p1.stderr)
        pass1, total = parse_pass(out1)
        open(os.path.join(d, "impl.py"), "w").write(c["fixed"])
        t0 = time.time()
        try:
            p2 = subprocess.run([sys.executable, "test_impl.py"], cwd=d, capture_output=True, text=True, timeout=5)
        except subprocess.TimeoutExpired:
            class P: returncode=124; stdout="TIMEOUT"; stderr=""
            p2 = P()
        dt2 = (time.time()-t0)*1000
        out2 = (p2.stdout + p2.stderr)
        pass2, total2 = parse_pass(out2)
        diff = list(difflib.unified_diff(c["buggy"].splitlines(), c["fixed"].splitlines(), lineterm=""))
        adds = sum(1 for l in diff if l.startswith("+") and not l.startswith("+++"))
        dels = sum(1 for l in diff if l.startswith("-") and not l.startswith("---"))
        hunks = sum(1 for l in diff if l.startswith("@@"))
        in_len = (len(c["tests"]) + len(c["buggy"]) + 60) / 4.0
        out_len = (len(c["fixed"]) + len(c["issue"]) + len(c["fix"]) + 80) / 4.0
        cost = in_len / 1e6 * 0.30 + out_len / 1e6 * 1.20
        rec = {"cid": "d17-case-%03d" % c["cid"], "num": c["cid"], "slug": c["slug"], "title": c["title"], "domain": c["domain"],
               "issue": c["issue"], "fix": c["fix"], "seed": c["seed"], "meta": c["meta"],
               "dir": d, "command": "python3 test_impl.py",
               "before_pass": pass1, "before_total": total, "before_rc": p1.returncode,
               "before_tail": out1.strip().splitlines()[-1] if out1.strip() else "",
               "before_fail_lines": [l for l in out1.splitlines() if l.startswith("FAIL ")][:4],
               "after_pass": pass2, "after_total": total2, "after_rc": p2.returncode,
               "after_tail": out2.strip().splitlines()[-1] if out2.strip() else "",
               "before_ms": round(dt1, 2), "after_ms": round(dt2, 2), "total_ms": round(dt1+dt2, 2),
               "diff_add": adds, "diff_del": dels, "diff_hunks": hunks,
               "src_lines": len(c["fixed"].splitlines()), "test_lines": len(c["tests"].splitlines()),
               "input_tokens_est": int(round(in_len)), "output_tokens_est": int(round(out_len)),
               "cost_usd_est": round(cost, 6),
               "buggy_code": c["buggy"], "fixed_code": c["fixed"], "test_code": c["tests"]}
        results.append(rec)
        print("%02d %-24s %d/%d rc=%d -> %d/%d rc=%d  %sms diff=+%d/-%d" % (c["cid"], c["slug"], pass1, total, p1.returncode, pass2, total2, p2.returncode, rec["total_ms"], adds, dels), flush=True)
    out = {"generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
           "measured_at": "2026-12-17", "env": env, "total": len(results),
           "summary": {"all_before_failed": all(r["before_rc"] != 0 and r["before_pass"] < r["before_total"] for r in results),
                       "all_after_passed": all(r["after_rc"] == 0 and r["after_pass"] == r["after_total"] for r in results),
                       "total_ms": round(sum(r["total_ms"] for r in results), 2),
                       "total_input_tokens_est": sum(r["input_tokens_est"] for r in results),
                       "total_output_tokens_est": sum(r["output_tokens_est"] for r in results),
                       "total_cost_usd_est": round(sum(r["cost_usd_est"] for r in results), 6)},
           "cases": results}
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("SUMMARY", out["summary"])
    print("WROTE", OUT)
    return 0 if out["summary"]["all_before_failed"] and out["summary"]["all_after_passed"] else 1

if __name__ == "__main__":
    sys.exit(main())
