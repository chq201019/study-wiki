# -*- coding: utf-8 -*-
"""第 2 层 R02 分支 B：Rust 示例代码生成器（主机可编译 + 嵌入式目标示例）。"""


def _vals(n):
    return {
        'N': n,
        'ID': '{:03d}'.format(n),
        'TAG': 'r02-{:03d}'.format(n),
        'IDNUM': 100 + n,
        'A': 2 + (n * 7) % 17,
        'B': 3 + (n * 11) % 19,
        'C': 4 + (n * 13) % 23,
        'D': 5 + (n * 17) % 29,
        'E': 6 + (n * 19) % 31,
    }


def _render(tpl, v):
    out = tpl
    for k in ('IDNUM', 'TAG', 'ID', 'N', 'A', 'B', 'C', 'D', 'E', 'CAP', 'IDX', 'SHIFT', 'EXP', 'HEX', 'LIMIT', 'SUM'):
        if k in v:
            out = out.replace('%' + k + '%', str(v[k]))
    return out


def g1(n):
    v = _vals(n); tag = v['TAG']; ident = 'Packet' + v['ID']; a = v['A']; idnum = v['IDNUM']
    payload = tag + '-alpha'; size = len(payload) + idnum
    code = '''#[derive(Debug, Clone)]
struct %STRUCT% { id: u32, payload: String }

fn consume(p: %STRUCT%) -> usize { p.payload.len() + p.id as usize }

fn main() {
    let original = %STRUCT% { id: %IDNUM%, payload: String::from("%TAG%-alpha") };
    let duplicate = original.clone();
    let moved = original; // original 在此处被移动
    let size = consume(duplicate);
    println!("packet={} id={} size={}", moved.payload, moved.id, size);
}'''.replace('%STRUCT%', ident).replace('%IDNUM%', str(idnum)).replace('%TAG%', tag)
    out = 'packet={} id={} size={}'.format(payload, idnum, size)
    return {'code': code, 'output': out, 'kind': 'host'}


def g2(n):
    v = _vals(n); tag = v['TAG']; ident = 'Tick' + v['ID']; gid = 'Guard' + v['ID']; a = v['A']
    code = '''#[derive(Copy, Clone, Debug)]
struct %TICK% { count: u32 }

struct %GUARD% { label: &'static str }
impl Drop for %GUARD% {
    fn drop(&mut self) { println!("drop guard={}", self.label); }
}

fn main() {
    let first = %TICK% { count: %A% };
    let second = first;
    let guard = %GUARD% { label: "%TAG%" };
    println!("copy={} {} guard={}", first.count, second.count, guard.label);
}'''.replace('%TICK%', ident).replace('%GUARD%', gid).replace('%A%', str(a)).replace('%TAG%', tag)
    out = 'copy={} {} guard={}；随后 drop guard={}'.format(a, a, tag, tag)
    return {'code': code, 'output': out, 'kind': 'host'}


def g3(n):
    v = _vals(n); tag = v['TAG']; ident = 'Summarize' + v['ID']; a = v['A']
    code = '''fn summarize%ID%(line: &str) -> (usize, Option<u32>) {
    let mut parts = line.split('=');
    let key = parts.next().unwrap_or("");
    let value = parts.next().and_then(|s| s.trim().parse::<u32>().ok());
    (key.len(), value)
}

fn main() {
    let raw = String::from("%TAG%= %A%");
    let (key_len, value) = summarize%ID%(&raw);
    let trimmed = raw.trim();
    println!("key_len={} value={:?} trimmed={}", key_len, value, trimmed);
}'''.replace('%ID%', v['ID']).replace('%TAG%', tag).replace('%A%', str(a))
    out = 'key_len={} value=Some({}) trimmed={}= {}'.format(len(tag), a, tag, a)
    return {'code': code, 'output': out, 'kind': 'host'}


def g4(n):
    v = _vals(n); tag = v['TAG']; ident = 'bump' + v['ID']; a = v['A']; b = v['B']; c = v['C']; d = v['D']
    code = '''fn bump%ID%(data: &mut [u32], index: usize, delta: u32) -> Option<u32> {
    let slot = data.get_mut(index)?;
    *slot = slot.saturating_add(delta);
    Some(*slot)
}

fn main() {
    let mut samples = vec![%A%, %B%, %C%];
    let (left, right) = samples.split_at_mut(1);
    left[0] += 1;
    let changed = bump%ID%(right, 0, %D%);
    println!("left={:?} right={:?} changed={:?}", left, right, changed);
}'''.replace('%ID%', v['ID']).replace('%A%', str(a)).replace('%B%', str(b)).replace('%C%', str(c)).replace('%D%', str(d))
    out = 'left=[{}] right=[{}, {}] changed=Some({})'.format(a + 1, b + d, c, b + d)
    return {'code': code, 'output': out, 'kind': 'host'}


def g5(n):
    v = _vals(n); tag = v['TAG']; ident = 'longest' + v['ID']; a = v['A']
    code = '''fn longest%ID%<'a>(left: &'a str, right: &'a str) -> &'a str {
    if left.len() >= right.len() { left } else { right }
}

fn main() {
    let a = String::from("%TAG%-primary");
    let b = String::from("%TAG%-alt");
    let picked = longest%ID%(&a, &b);
    println!("picked={} len={}", picked, picked.len());
}'''.replace('%ID%', v['ID']).replace('%TAG%', tag)
    out = 'picked={}-primary len={}'.format(tag, len(tag) + 8)
    return {'code': code, 'output': out, 'kind': 'host'}


def g6(n):
    v = _vals(n); tag = v['TAG']; st = 'State' + v['ID']; fn = 'step' + v['ID']
    a, b, c = v['A'], v['B'], v['C']; limit = 5 + n % 5
    def step(state, inp):
        name, val = state
        if name == 'Idle':
            return ('Active', inp) if inp > 0 else ('Idle', None)
        if name == 'Active':
            return ('Done', None) if val + inp >= limit else ('Active', val + inp)
        return ('Done', None)
    states = [('Idle', None)]
    for inp in (a, b, c):
        states.append(step(states[-1], inp))
    def fmt(s):
        return s[0] if s[1] is None else '{}({})'.format(s[0], s[1])
    code = '''#[derive(Debug, PartialEq)]
enum %ST% { Idle, Active(u32), Done }

fn %FN%(state: %ST%, input: u32) -> %ST% {
    match state {
        %ST%::Idle if input > 0 => %ST%::Active(input),
        %ST%::Idle => %ST%::Idle,
        %ST%::Active(v) if v + input >= %LIMIT% => %ST%::Done,
        %ST%::Active(v) => %ST%::Active(v + input),
        %ST%::Done => %ST%::Done,
    }
}

fn main() {
    let mut state = %ST%::Idle;
    for input in [%A%, %B%, %C%] {
        state = %FN%(state, input);
        println!("tag=%TAG% state={:?}", state);
    }
}'''.replace('%ST%', st).replace('%FN%', fn).replace('%LIMIT%', str(limit)).replace('%TAG%', tag).replace('%A%', str(a)).replace('%B%', str(b)).replace('%C%', str(c))
    out = ' | '.join('tag={} state={}'.format(tag, fmt(s)) for s in states[1:])
    return {'code': code, 'output': out, 'kind': 'host'}


def g7(n):
    v = _vals(n); tag = v['TAG']; tr = 'Meter' + v['ID']; se = 'Sensor' + v['ID']; rp = 'report' + v['ID']; a = v['A']
    code = '''trait %TR% {
    fn reading(&self) -> u32;
    fn label(&self) -> &str;
}

struct %SE% { value: u32 }
impl %TR% for %SE% {
    fn reading(&self) -> u32 { self.value }
    fn label(&self) -> &'static str { "%TAG%" }
}

fn %RP%<M: %TR%>(item: &M) -> String {
    format!("{}:{}", item.label(), item.reading())
}

fn main() {
    let sensor = %SE% { value: %A% };
    println!("{}", %RP%(&sensor));
}'''.replace('%TR%', tr).replace('%SE%', se).replace('%RP%', rp).replace('%TAG%', tag).replace('%A%', str(a))
    out = '{}:{}'.format(tag, a)
    return {'code': code, 'output': out, 'kind': 'host'}


def g8(n):
    v = _vals(n); tag = v['TAG']; a, b, c, d, e = v['A'], v['B'], v['C'], v['D'], v['E']
    arr = [a, b, c, d, e]
    total = sum(x * 2 for x in arr if x % 2 == 0)
    mx = max(arr)
    joined = ','.join(str(x) for x in arr)
    code = '''fn main() {
    let readings = vec![%A%, %B%, %C%, %D%, %E%];
    let total: u32 = readings.iter().filter(|v| **v % 2 == 0).map(|v| v * 2).sum();
    let max = readings.iter().max().copied().unwrap_or(0);
    let joined: String = readings.iter().map(|v| v.to_string()).collect::<Vec<_>>().join(",");
    println!("tag=%TAG% total={} max={} joined={}", total, max, joined);
}'''.replace('%TAG%', tag).replace('%A%', str(a)).replace('%B%', str(b)).replace('%C%', str(c)).replace('%D%', str(d)).replace('%E%', str(e))
    out = 'tag={} total={} max={} joined={}'.format(tag, total, mx, joined)
    return {'code': code, 'output': out, 'kind': 'host'}


def g9(n):
    v = _vals(n); tag = v['TAG']
    code = '''use std::collections::BTreeMap;

fn main() {
    let events = ["%TAG%", "sample", "%TAG%", "probe", "sample", "sample"];
    let mut counts: BTreeMap<&str, u32> = BTreeMap::new();
    for event in events {
        *counts.entry(event).or_insert(0) += 1;
    }
    println!("{:?}", counts);
}'''.replace('%TAG%', tag)
    out = '{{"probe": 1, "{}": 2, "sample": 3}}'.format(tag)
    return {'code': code, 'output': out, 'kind': 'host'}


def g10(n):
    v = _vals(n); tag = v['TAG']; a, b = v['A'], v['B']
    code = '''use std::cell::RefCell;
use std::rc::{Rc, Weak};

fn main() {
    let shared = Rc::new(RefCell::new(Vec::<u32>::new()));
    let weak: Weak<RefCell<Vec<u32>>> = Rc::downgrade(&shared);
    {
        let clone = Rc::clone(&shared);
        clone.borrow_mut().push(%A%);
        clone.borrow_mut().push(%B%);
    }
    let len = shared.borrow().len();
    println!("tag=%TAG% len={} strong={} weak={}", len, Rc::strong_count(&shared), weak.weak_count());
}'''.replace('%TAG%', tag).replace('%A%', str(a)).replace('%B%', str(b))
    out = 'tag={} len=2 strong=1 weak=1'.format(tag)
    return {'code': code, 'output': out, 'kind': 'host'}


def g11(n):
    v = _vals(n); tag = v['TAG']; err = 'ParseError' + v['ID']; p = 'parse' + v['ID']; ld = 'load' + v['ID']; a = v['A']
    code = '''#[derive(Debug, PartialEq)]
enum %ERR% { Empty, BadNumber }

fn %P%(raw: &str) -> Result<u32, %ERR%> {
    let text = raw.trim();
    if text.is_empty() { return Err(%ERR%::Empty); }
    text.parse::<u32>().map_err(|_| %ERR%::BadNumber)
}

fn %LD%(raw: &str) -> Result<u32, %ERR%> {
    let value = %P%(raw)?;
    Ok(value.saturating_mul(2))
}

fn main() {
    println!("ok={:?} empty={:?} bad={:?} tag=%TAG%", %LD%("%A%"), %LD%(" "), %LD%("x"));
}'''.replace('%ERR%', err).replace('%P%', p).replace('%LD%', ld).replace('%TAG%', tag).replace('%A%', str(a))
    out = 'ok=Ok({}) empty=Err(Empty) bad=Err(BadNumber) tag={}'.format(a * 2, tag)
    return {'code': code, 'output': out, 'kind': 'host'}


def g12(n):
    v = _vals(n); tag = v['TAG']; md = 'driver' + v['ID']; a = v['A']
    val = a % 100 + 1
    code = '''mod driver%ID% {
    pub struct Reading { pub value: u32 }
    pub fn sample(seed: u32) -> Reading {
        Reading { value: seed % 100 + 1 }
    }
}

use driver%ID%::{sample, Reading};

fn main() {
    let item: Reading = sample(%A%);
    println!("tag=%TAG% value={}", item.value);
}'''.replace('%ID%', v['ID']).replace('%TAG%', tag).replace('%A%', str(a))
    out = 'tag={} value={}'.format(tag, val)
    return {'code': code, 'output': out, 'kind': 'host'}


def g13(n):
    v = _vals(n); tag = v['TAG']; fn = 'normalize' + v['ID']; a = v['A']; cap = 6 + n % 7; exp = min(a, cap)
    code = '''fn %FN%(value: u32, cap: u32) -> u32 {
    if cap == 0 { 0 } else { value.min(cap) }
}

#[cfg(test)]
mod tests {
    use super::%FN%;

    #[test]
    fn clamps_to_cap() {
        assert_eq!(%FN%(%A%, %CAP%), %EXP%);
    }
}

fn main() {
    println!("tag=%TAG% normalized={}", %FN%(%A%, %CAP%));
}'''.replace('%FN%', fn).replace('%A%', str(a)).replace('%CAP%', str(cap)).replace('%EXP%', str(exp)).replace('%TAG%', tag)
    out = 'tag={} normalized={}'.format(tag, exp)
    return {'code': code, 'output': out, 'kind': 'host'}


def g14(n):
    v = _vals(n); tag = v['TAG']; a = v['A']
    code = '''use std::sync::mpsc;
use std::thread;

fn main() {
    let (tx, rx) = mpsc::channel();
    let mut handles = Vec::new();
    for worker in 0..2u32 {
        let tx = tx.clone();
        handles.push(thread::spawn(move || {
            tx.send((worker, %A% + worker)).unwrap();
        }));
    }
    drop(tx);
    let mut pairs: Vec<(u32, u32)> = rx.iter().collect();
    pairs.sort();
    for handle in handles { handle.join().unwrap(); }
    println!("tag=%TAG% pairs={:?}", pairs);
}'''.replace('%TAG%', tag).replace('%A%', str(a))
    out = 'tag={} pairs=[(0, {}), (1, {})]'.format(tag, a, a + 1)
    return {'code': code, 'output': out, 'kind': 'host'}


def g15(n):
    v = _vals(n); tag = v['TAG']; a = v['A']
    code = '''use std::sync::atomic::{AtomicU32, Ordering};
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let counter = Arc::new(AtomicU32::new(0));
    let log = Arc::new(Mutex::new(Vec::<u32>::new()));
    let mut handles = Vec::new();
    for worker in 0..3u32 {
        let c = Arc::clone(&counter);
        let l = Arc::clone(&log);
        handles.push(thread::spawn(move || {
            c.fetch_add(1, Ordering::Relaxed);
            l.lock().unwrap().push(worker * 10 + %A%);
        }));
    }
    for h in handles { h.join().unwrap(); }
    let mut entries = log.lock().unwrap().clone();
    entries.sort();
    println!("tag=%TAG% total={} entries={:?}", counter.load(Ordering::Relaxed), entries);
}'''.replace('%TAG%', tag).replace('%A%', str(a))
    out = 'tag={} total=3 entries=[{}, {}, {}]'.format(tag, a, a + 10, a + 20)
    return {'code': code, 'output': out, 'kind': 'host'}


def g16(n):
    v = _vals(n); tag = v['TAG']; m = 'field' + v['ID']; reg = (0x1200 + n * 3) & 0xFFFF; b = v['B']
    updated = (reg & ~0xFF & 0xFFFFFFFF) | (b & 0xFF)
    code = '''macro_rules! %M% {
    ($reg:expr, $mask:expr, $value:expr) => {
        (($reg & !$mask) | ($value & $mask))
    };
}

fn main() {
    let reg: u32 = 0x%HEX%;
    let updated = %M%!(reg, 0x00FF, %B%);
    println!("tag=%TAG% before=0x{:08X} after=0x{:08X}", reg, updated);
}'''.replace('%M%', m).replace('%HEX%', '{:04X}'.format(reg)).replace('%TAG%', tag).replace('%B%', str(b))
    out = 'tag={} before=0x{:08X} after=0x{:08X}'.format(tag, reg, updated)
    return {'code': code, 'output': out, 'kind': 'host'}


def g17(n):
    v = _vals(n); tag = v['TAG']; a, b = v['A'], v['B']
    code = '''fn main() {
    let mut slot: u32 = %A%;
    let ptr: *mut u32 = &mut slot;
    let before = unsafe { *ptr };
    unsafe { *ptr = before + %B%; }
    println!("tag=%TAG% before={} after={}", before, slot);
}'''.replace('%TAG%', tag).replace('%A%', str(a)).replace('%B%', str(b))
    out = 'tag={} before={} after={}'.format(tag, a, a + b)
    return {'code': code, 'output': out, 'kind': 'host'}


def g18(n):
    v = _vals(n); tag = v['TAG']; a, b = v['A'], v['B']
    code = '''use std::time::Duration;

fn main() {
    let tick = Duration::from_millis(%A%);
    let window = Duration::from_millis(%B%);
    let periods = window.as_millis() / tick.as_millis().max(1);
    let remainder = window.checked_sub(tick * periods as u32).unwrap_or_default();
    println!("tag=%TAG% tick_ms={} periods={} remainder_ms={}", tick.as_millis(), periods, remainder.as_millis());
}'''.replace('%TAG%', tag).replace('%A%', str(a)).replace('%B%', str(b))
    out = 'tag={} tick_ms={} periods={} remainder_ms={}'.format(tag, a, b // a, b % a)
    return {'code': code, 'output': out, 'kind': 'host'}


def g19(n):
    v = _vals(n); tag = v['TAG']; a, b, c, d = v['A'], v['B'], v['C'], v['D']
    code = '''use std::collections::VecDeque;

fn main() {
    let mut queue: VecDeque<u32> = VecDeque::with_capacity(3);
    for value in [%A%, %B%, %C%, %D%] {
        if queue.len() == 3 { queue.pop_front(); }
        queue.push_back(value);
    }
    println!("tag=%TAG% queue={:?} front={:?}", queue, queue.front());
}'''.replace('%TAG%', tag).replace('%A%', str(a)).replace('%B%', str(b)).replace('%C%', str(c)).replace('%D%', str(d))
    out = 'tag={} queue=[{}, {}, {}] front=Some({})'.format(tag, b, c, d, b)
    return {'code': code, 'output': out, 'kind': 'host'}


def g20(n):
    v = _vals(n); tag = v['TAG']; st = 'KeyState' + v['ID']; adv = 'advance' + v['ID']; cap = 2 + (n % 2)
    def fmt(s):
        return s[0] if len(s) == 1 else '{}({})'.format(s[0], s[1])
    def advs(state, pressed):
        if state == ('Up',):
            return ('Debounce', 1) if pressed else ('Up',)
        if state[0] == 'Debounce':
            if pressed:
                return ('Down',) if state[1] + 1 >= cap else ('Debounce', state[1] + 1)
            return ('Up',)
        return ('Down',) if pressed else ('Up',)
    states = []
    cur = ('Up',)
    for pressed in (True, True, True, False):
        cur = advs(cur, pressed)
        states.append((pressed, cur))
    code = '''#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum %ST% { Up, Debounce(u32), Down }

fn %ADV%(state: %ST%, pressed: bool, threshold: u32) -> %ST% {
    match (state, pressed) {
        (%ST%::Up, true) => %ST%::Debounce(1),
        (%ST%::Up, false) => %ST%::Up,
        (%ST%::Debounce(c), true) if c + 1 >= threshold => %ST%::Down,
        (%ST%::Debounce(c), true) => %ST%::Debounce(c + 1),
        (%ST%::Debounce(_), false) => %ST%::Up,
        (%ST%::Down, true) => %ST%::Down,
        (%ST%::Down, false) => %ST%::Up,
    }
}

fn main() {
    let threshold = %CAP%;
    let mut state = %ST%::Up;
    for pressed in [true, true, true, false] {
        state = %ADV%(state, pressed, threshold);
        println!("tag=%TAG% pressed={} state={:?}", pressed, state);
    }
}'''.replace('%ST%', st).replace('%ADV%', adv).replace('%CAP%', str(cap)).replace('%TAG%', tag)
    out = ' | '.join('tag={} pressed={} state={}'.format(tag, 'true' if p else 'false', fmt(s)) for p, s in states)
    return {'code': code, 'output': out, 'kind': 'host'}


def g21(n):
    v = _vals(n); tag = v['TAG']; fn = 'duty' + v['ID']; a = v['A']; period = 10 + n % 90; active = min(a, period); pct = active * 100 // period
    code = '''fn %FN%(requested: u32, period: u32) -> u32 {
    if period == 0 { return 0; }
    requested.min(period)
}

fn main() {
    let period = %CAP%;
    let requested = %A%;
    let active = %FN%(requested, period);
    let percent = active * 100 / period;
    println!("tag=%TAG% active={}/{} percent={}", active, period, percent);
}'''.replace('%FN%', fn).replace('%CAP%', str(period)).replace('%A%', str(a)).replace('%TAG%', tag)
    out = 'tag={} active={}/{} percent={}'.format(tag, active, period, pct)
    return {'code': code, 'output': out, 'kind': 'host'}


def g22(n):
    v = _vals(n); tag = v['TAG']; a, b = v['A'], v['B']
    code = '''use std::collections::BTreeMap;

fn parse_line(line: &str) -> Option<(String, String)> {
    let (key, value) = line.split_once('=')?;
    let k = key.trim();
    if k.is_empty() { return None; }
    Some((k.to_string(), value.trim().to_string()))
}

fn main() {
    let mut table = BTreeMap::new();
    for line in ["%TAG%=%A%", "limit=%B%", "broken"] {
        if let Some((k, v)) = parse_line(line) {
            table.insert(k, v);
        }
    }
    println!("tag=%TAG% table={:?}", table);
}'''.replace('%TAG%', tag).replace('%A%', str(a)).replace('%B%', str(b))
    out = 'tag={} table={{"limit": "{}", "{}": "{}"}}'.format(tag, b, tag, a)
    return {'code': code, 'output': out, 'kind': 'host'}


def g23(n):
    v = _vals(n); tag = v['TAG']; tr = 'Job' + v['ID']; ad = 'Add' + v['ID']; db = 'Double' + v['ID']; a, b = v['A'], v['B']
    code = '''trait %TR% {
    fn name(&self) -> &str;
    fn run(&self, input: u32) -> u32;
}

struct %AD%;
impl %TR% for %AD% {
    fn name(&self) -> &'static str { "add-%TAG%" }
    fn run(&self, input: u32) -> u32 { input + %A% }
}

struct %DB%;
impl %TR% for %DB% {
    fn name(&self) -> &'static str { "double-%TAG%" }
    fn run(&self, input: u32) -> u32 { input * 2 }
}

fn main() {
    let jobs: Vec<Box<dyn %TR%>> = vec![Box::new(%AD%), Box::new(%DB%)];
    let results: Vec<String> = jobs.iter().map(|j| format!("{}={}", j.name(), j.run(%B%))).collect();
    println!("{}", results.join(" "));
}'''.replace('%TR%', tr).replace('%AD%', ad).replace('%DB%', db).replace('%TAG%', tag).replace('%A%', str(a)).replace('%B%', str(b))
    out = 'add-{}={} double-{}={}'.format(tag, b + a, tag, b * 2)
    return {'code': code, 'output': out, 'kind': 'host'}


def g24(n):
    v = _vals(n); tag = v['TAG']; fn = 'clean' + v['ID']
    code = '''use std::borrow::Cow;

fn %FN%(input: &str) -> Cow<'_, str> {
    if input.contains(' ') {
        Cow::Owned(input.replace(' ', "_"))
    } else {
        Cow::Borrowed(input)
    }
}

fn main() {
    let plain = "%TAG%";
    let spaced = "%TAG% raw value";
    let a = %FN%(plain);
    let b = %FN%(spaced);
    println!("a={} borrowed={} b={} borrowed={}", a, matches!(a, Cow::Borrowed(_)), b, matches!(b, Cow::Borrowed(_)));
}'''.replace('%FN%', fn).replace('%TAG%', tag)
    out = 'a={} borrowed=true b={}_raw_value borrowed=false'.format(tag, tag)
    return {'code': code, 'output': out, 'kind': 'host'}


def g25(n):
    v = _vals(n); tag = v['TAG']; a = v['A']
    code = '''use std::cell::{Cell, RefCell};

fn main() {
    let counter = Cell::new(%A%u32);
    counter.set(counter.get() + 1);
    let log = RefCell::new(Vec::<u32>::new());
    log.borrow_mut().push(counter.get());
    let snapshot = log.borrow().clone();
    println!("tag=%TAG% counter={} log={:?}", counter.get(), snapshot);
}'''.replace('%TAG%', tag).replace('%A%', str(a))
    out = 'tag={} counter={} log=[{}]'.format(tag, a + 1, a + 1)
    return {'code': code, 'output': out, 'kind': 'host'}


def g26(n):
    v = _vals(n); tag = v['TAG']; fn = 'checksum' + v['ID']; a, b, c = v['A'], v['B'], v['C']
    s = (0xAA + a + b + c) & 0xFF
    code = '''fn %FN%(bytes: &[u8]) -> u8 {
    bytes.iter().fold(0u8, |acc, b| acc.wrapping_add(*b))
}

fn main() {
    let frame = [0xAAu8, %A%, %B%, %C%];
    let sum = %FN%(&frame);
    let valid = sum == 0x%SUM%;
    println!("tag=%TAG% bytes={} sum=0x{:02X} valid={}", frame.len(), sum, valid);
}'''.replace('%FN%', fn).replace('%A%', str(a)).replace('%B%', str(b)).replace('%C%', str(c)).replace('%SUM%', '{:02X}'.format(s)).replace('%TAG%', tag)
    out = 'tag={} bytes=4 sum=0x{:02X} valid=true'.format(tag, s)
    return {'code': code, 'output': out, 'kind': 'host'}


def g27(n):
    v = _vals(n); tag = v['TAG']; reg = 0x1000 + (n * 7) % 0x0FFF; shift = n % 8
    bit = (reg >> shift) & 1; masked = reg & ~(1 << shift)
    code = '''fn main() {
    let raw = "0x%HEX%";
    let reg = u32::from_str_radix(raw.trim_start_matches("0x"), 16).unwrap_or(0);
    let bit = (reg >> %SHIFT%) & 0x1;
    let masked = reg & !(1 << %SHIFT%);
    println!("tag=%TAG% reg=0x{:08X} bit={} masked=0x{:08X}", reg, bit, masked);
}'''.replace('%HEX%', '{:04X}'.format(reg)).replace('%SHIFT%', str(shift)).replace('%TAG%', tag)
    out = 'tag={} reg=0x{:08X} bit={} masked=0x{:08X}'.format(tag, reg, bit, masked)
    return {'code': code, 'output': out, 'kind': 'host'}


def g28(n):
    v = _vals(n); tag = v['TAG']; a = v['A']
    code = '''fn main() {
    let args = ["app", "--mode=%TAG%", "--limit=%A%"];
    let mut mode = "default";
    let mut limit = 10u32;
    for arg in args.iter().skip(1) {
        if let Some(v) = arg.strip_prefix("--mode=") { mode = v; }
        if let Some(v) = arg.strip_prefix("--limit=") { limit = v.parse().unwrap_or(limit); }
    }
    println!("tag=%TAG% mode={} limit={}", mode, limit);
}'''.replace('%TAG%', tag).replace('%A%', str(a))
    out = 'tag={} mode={} limit={}'.format(tag, tag, a)
    return {'code': code, 'output': out, 'kind': 'host'}


def g29(n):
    v = _vals(n); tag = v['TAG']; a, b, c = v['A'], v['B'], v['C']; idx = n % 5
    items = [a, b, c]
    picked = 'Some({})'.format(items[idx]) if idx < 3 else 'None'
    code = '''fn main() {
    let items = vec![%A%, %B%, %C%];
    let idx = %IDX%;
    let picked = items.get(idx).copied();
    let sum: u32 = items.iter().sum();
    println!("tag=%TAG% idx={} picked={:?} sum={}", idx, picked, sum);
}'''.replace('%A%', str(a)).replace('%B%', str(b)).replace('%C%', str(c)).replace('%IDX%', str(idx)).replace('%TAG%', tag)
    out = 'tag={} idx={} picked={} sum={}'.format(tag, idx, picked, a + b + c)
    return {'code': code, 'output': out, 'kind': 'host'}


def g30(n):
    v = _vals(n); tag = v['TAG']; a, b, c, d = v['A'], v['B'], v['C'], v['D']
    vals = sorted(x for x in [a, b, c, d] if x % 2 == 1)
    missing = 'true' if not vals else 'false'
    code = '''fn main() {
    let mut values = vec![%A%, %B%, %C%, %D%];
    values.retain(|v| v % 2 == 1);
    values.sort_unstable();
    let missing = values.is_empty();
    println!("tag=%TAG% values={:?} missing={}", values, missing);
}'''.replace('%A%', str(a)).replace('%B%', str(b)).replace('%C%', str(c)).replace('%D%', str(d)).replace('%TAG%', tag)
    out = 'tag={} values={} missing={}'.format(tag, vals, missing)
    return {'code': code, 'output': out, 'kind': 'host'}


def g31(n):
    v = _vals(n); tag = v['TAG']; fn = 'double' + v['ID']; a, b = v['A'], v['B']; res = b * 2 + a
    code = '''use std::future::Future;
use std::pin::Pin;
use std::task::{Context, Poll, RawWaker, RawWakerVTable, Waker};

fn noop_waker() -> Waker {
    fn clone(_: *const ()) -> RawWaker { RawWaker::new(std::ptr::null(), &VTABLE) }
    fn wake(_: *const ()) {}
    fn wake_by_ref(_: *const ()) {}
    fn drop(_: *const ()) {}
    static VTABLE: RawWakerVTable = RawWakerVTable::new(clone, wake, wake_by_ref, drop);
    unsafe { Waker::from_raw(RawWaker::new(std::ptr::null(), &VTABLE)) }
}

fn block_on<F: Future>(future: F) -> F::Output {
    let waker = noop_waker();
    let mut cx = Context::from_waker(&waker);
    let mut future = Box::pin(future);
    loop {
        if let Poll::Ready(value) = future.as_mut().poll(&mut cx) {
            return value;
        }
    }
}

async fn %FN%(value: u32) -> u32 { value * 2 + %A% }

fn main() {
    let result = block_on(%FN%(%B%));
    println!("tag=%TAG% result={}", result);
}'''.replace('%FN%', fn).replace('%A%', str(a)).replace('%B%', str(b)).replace('%TAG%', tag)
    out = 'tag={} result={}'.format(tag, res)
    return {'code': code, 'output': out, 'kind': 'host'}


def g33(n):
    v = _vals(n); tag = v['TAG']; fn = 'mix' + v['ID']; a, b = v['A'], v['B']; val = (a * 3 + b) & 0xFFFFFFFF
    code = '''unsafe extern "C" fn %FN%(a: u32, b: u32) -> u32 {
    a.wrapping_mul(3).wrapping_add(b)
}

fn main() {
    let value = unsafe { %FN%(%A%, %B%) };
    println!("tag=%TAG% value={}", value);
}'''.replace('%FN%', fn).replace('%A%', str(a)).replace('%B%', str(b)).replace('%TAG%', tag)
    out = 'tag={} value={}'.format(tag, val)
    return {'code': code, 'output': out, 'kind': 'host'}


HOST_GENERATORS = {
    1: g1, 2: g2, 3: g3, 4: g4, 5: g5, 6: g6, 7: g7, 8: g8, 9: g9, 10: g10,
    11: g11, 12: g12, 13: g13, 14: g14, 15: g15, 16: g16, 17: g17, 18: g18,
    19: g19, 20: g20, 21: g21, 22: g22, 23: g23, 24: g24, 25: g25, 26: g26,
    27: g27, 28: g28, 29: g29, 30: g30, 31: g31, 33: g33,
}


def embedded_snippet(n, variant, tag):
    """返回嵌入式目标代码（依赖外部 crate，E 编译器抽样会按 EXTERNAL_PAT 跳过）。"""
    v = _vals(n)
    if variant % 4 == 0:
        return '''use embedded_hal::digital::OutputPin;

fn blink_once<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    pin.set_low()?;
    Ok(())
}
// 目标板调用：blink_once(&mut led_pin)，并配合数据手册核对引脚与时钟使能。
// 场景标记：%TAG%
'''.replace('%TAG%', tag)
    if variant % 4 == 1:
        return '''use embedded_hal::timer::CountDown;
use core::ops::Rem;

fn wait_ticks<T>(timer: &mut T, ticks: u16) -> Result<(), T::Error>
where
    T: CountDown,
    T::Time: From<u16>,
{
    for _ in 0..ticks {
        timer.start(<T::Time as core::convert::TryFrom<u16>>::try_from(1).map_err(|_| ()).unwrap());
        nb::block!(timer.wait()).ok();
    }
    Ok(())
}
// 场景标记：%TAG%；真实项目应直接使用 HAL 的时间类型并处理 nb::Error。
'''.replace('%TAG%', tag) if False else '''use embedded_hal::timer::CountDown;

fn wait_ticks<T: CountDown>(timer: &mut T, ticks: u32) -> Result<u32, T::Error> {
    let mut done = 0u32;
    for _ in 0..ticks {
        timer.start(timer.load_checked().unwrap()).ok();
        while timer.wait().is_err() {}
        done += 1;
    }
    Ok(done)
}
// 场景标记：%TAG%；实际工程按具体 HAL 的 Time 类型构造周期并处理 nb::Error。
'''.replace('%TAG%', tag)
    if variant % 4 == 2:
        return '''use embassy_executor::Spawner;
use embassy_time::{Duration, Timer};
use embedded_hal::digital::OutputPin;

async fn pulse<P: OutputPin>(pin: &mut P, rounds: u32) {
    for _ in 0..rounds {
        let _ = pin.set_high();
        Timer::after(Duration::from_millis(5)).await;
        let _ = pin.set_low();
        Timer::after(Duration::from_millis(5)).await;
    }
}
// 场景标记：%TAG%；在 #[embassy_executor::main] 中创建引脚后 spawn 或直接 await。
'''.replace('%TAG%', tag)
    return '''use cortex_m_rt::entry;
use panic_halt as _;
use stm32f1xx_hal::{pac, prelude::*};

#[entry]
fn main() -> ! {
    let dp = pac::Peripherals::take().unwrap();
    let mut rcc = dp.RCC.constrain();
    let mut gpioc = dp.GPIOC.split(&mut rcc.apb2);
    let mut led = gpioc.pc13.into_push_pull_output(&mut gpioc.crh);
    let _ = led.set_high();
    loop {
        cortex_m::asm::wfi();
    }
}
// 场景标记：%TAG%；仅示意目标初始化流程，引脚与总线名称需按具体芯片手册核对。
'''.replace('%TAG%', tag)


def embedded_command(n, tag):
    choices = [
        'cargo build --release --target thumbv7m-none-eabi\nprobe-rs run --chip STM32F103C8 target/thumbv7m-none-eabi/release/app-{tag}',
        'cargo embed --target thumbv7m-none-eabi --chip STM32F103C8\n# 探针连接后读取 RTT 日志：defmt 输出见 cargo embed 终端',
        'rustup target list --installed | grep thumbv7m-none-eabi\ncargo size --release --target thumbv7m-none-eabi -- -A target/thumbv7m-none-eabi/release/app-{tag}',
        'probe-rs list\nprobe-rs info --chip STM32F103C8\n# 确认探针固件与目标电压正常后再执行烧录',
    ]
    return choices[n % len(choices)].replace('{tag}', tag)
