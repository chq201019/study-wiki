# -*- coding: utf-8 -*-
"""第 2 层 R03 分支 B：主机可编译 Rust 示例生成器（60 个模板）+ 错误诊断块 + 工具链命令 + 目标侧片段。

所有 `rust` 围栏块均为自包含、无第三方依赖、含 fn main 的主机可编译程序；
期望输出由本模块与 Rust 逻辑同步计算，并由 tools/check_rust_r03.py 逐个编译运行核对。
"""


def vals(n):
    return {
        'ID': '{:03d}'.format(n),
        'TAG': 'r04-{:03d}'.format(n),
        'A': 2 + (n * 7) % 17,
        'B': 3 + (n * 11) % 19,
        'C': 4 + (n * 13) % 23,
        'D': 5 + (n * 17) % 29,
        'E': 6 + (n * 19) % 31,
    }


def render(tpl, v):
    out = tpl
    for k in ('ID', 'TAG', 'A', 'B', 'C', 'D', 'E'):
        out = out.replace('%' + k + '%', str(v[k]))
    return out


def _wrap(code, v, n):
    src = '// 主题：%s（r04-%03d 示例 · edition 2024 \u00b7 rustc 1.85）\n' % (v['TOPIC'], n) + code.strip() + '\n'
    return {'code': src, 'output': ''}


def _u8(x):
    return x & 0xFF


def _u16(x):
    return x & 0xFFFF


def _u32(x):
    return x & 0xFFFFFFFF


# ==================== 生命周期 / 引用组 L01-L12 ====================

def g01(v, n):
    a = v['A']; b = v['B']; c = v['C']
    code = '''fn longest%ID%<'a>(left: &'a str, right: &'a str) -> &'a str {
    if left.len() >= right.len() { left } else { right }
}

fn main() {
    let left = "%TAG%-alpha";
    let right = "%TAG%-beta-long";
    let pick = longest%ID%(left, right);
    println!("tag=%TAG% pick={} len={}", pick, pick.len());
}'''
    out = 'tag={} pick={}-beta-long len={}'.format(v['TAG'], v['TAG'], len(v['TAG'] + '-beta-long'))
    return code, out


def g02(v, n):
    a, b, c = v['A'], v['B'], v['C']
    code = '''struct View%ID%<'a> {
    tag: &'a str,
    data: &'a [u8],
}

impl<'a> View%ID%<'a> {
    fn new(tag: &'a str, data: &'a [u8]) -> Self { Self { tag, data } }
    fn sum(&self) -> u32 { self.data.iter().map(|b| *b as u32).sum() }
    fn label_len(&self) -> usize { self.tag.len() }
}

fn main() {
    let buf = [%A%u8, %B%u8, %C%u8];
    let view = View%ID%::new("%TAG%", &buf);
    println!("tag=%TAG% sum={} label={}", view.sum(), view.label_len());
}'''
    out = 'tag={} sum={} label={}'.format(v['TAG'], a + b + c, len(v['TAG']))
    return code, out


def g03(v, n):
    a = v['A']
    code = '''struct Parser%ID%<'a> {
    input: &'a str,
}

impl<'a> Parser%ID%<'a> {
    fn new(input: &'a str) -> Self { Self { input } }
    fn key(&self) -> &str { self.input.split('=').next().unwrap_or("") }
    fn value(&self) -> Option<&str> { self.input.split_once('=').map(|(_, v)| v) }
}

fn main() {
    let raw = String::from("%TAG%=%A%");
    let p = Parser%ID%::new(&raw);
    println!("tag=%TAG% key={} value={:?}", p.key(), p.value());
}'''
    out = 'tag={} key={} value=Some("{}")'.format(v['TAG'], v['TAG'], a)
    return code, out


def g04(v, n):
    a, b, c, d = v['A'], v['B'], v['C'], v['D']
    code = '''fn main() {
    let mut items = vec![%A%u32, %B%u32, %C%u32];
    {
        let first = &mut items[0];
        *first += %D%u32;
    }
    let sum: u32 = items.iter().sum();
    println!("tag=%TAG% first={} sum={}", items[0], sum);
}'''
    out = 'tag={} first={} sum={}'.format(v['TAG'], a + d, a + d + b + c)
    return code, out


def g05(v, n):
    tag = v['TAG']
    code = '''fn static_label() -> &'static str {
    "%TAG%-static"
}

fn main() {
    let owned = String::from("%TAG%-owned");
    let a: &'static str = static_label();
    let b: &str = &owned;
    println!("tag=%TAG% static={} owned={} lens={}", a, b, a.len() + b.len());
}'''
    out = 'tag={} static={}-static owned={}-owned lens={}'.format(tag, tag, tag, len(tag + '-static') + len(tag + '-owned'))
    return code, out


def g06(v, n):
    a = v['A']
    code = '''use std::fmt::Display;

struct Wrap%ID%<'a, T: Display> {
    tag: &'a str,
    value: T,
}

fn show%ID%<'a, T: Display>(w: &'a Wrap%ID%<'a, T>) -> &'a str {
    let _ = &w.value;
    w.tag
}

fn main() {
    let w = Wrap%ID% { tag: "%TAG%", value: %A%u32 };
    println!("tag={} value_display={}", show%ID%(&w), w.value);
}'''
    out = 'tag={} value_display={}'.format(v['TAG'], a)
    return code, out


def g07(v, n):
    a = v['A']
    code = '''fn parse_pair%ID%<'a>(line: &'a str) -> Option<(&'a str, &'a str)> {
    line.split_once('=')
}

fn main() {
    let raw = String::from("%TAG%=%A%");
    let Some((key, value)) = parse_pair%ID%(&raw) else {
        println!("none");
        return;
    };
    println!("tag=%TAG% key={} value={} kb={}", key, value, key.len());
}'''
    out = 'tag={} key={} value={} kb={}'.format(v['TAG'], v['TAG'], a, len(v['TAG']))
    return code, out


def g08(v, n):
    tag = v['TAG']
    code = '''enum Text%ID%<'a> {
    Borrowed(&'a str),
    Owned(String),
}

impl<'a> Text%ID%<'a> {
    fn as_str(&self) -> &str {
        match self {
            Text%ID%::Borrowed(s) => s,
            Text%ID%::Owned(s) => s.as_str(),
        }
    }
}

fn main() {
    let base = String::from("%TAG%-base");
    let borrowed = Text%ID%::Borrowed(&base);
    let owned = Text%ID%::Owned(format!("{}-copy", base));
    println!("tag=%TAG% b={} o={} sum={}", borrowed.as_str(), owned.as_str(), borrowed.as_str().len() + owned.as_str().len());
}'''
    out = 'tag={} b={}-base o={}-base-copy sum={}'.format(tag, tag, tag, len(tag + '-base') + len(tag + '-base-copy'))
    return code, out


def g09(v, n):
    a = v['A']
    code = '''fn first_seg%ID%(s: &str) -> &str {
    s.split('/').next().unwrap_or("")
}

fn apply%ID%<F>(f: F, input: &str) -> usize
where
    F: for<'a> Fn(&'a str) -> &'a str,
{
    f(input).len()
}

fn main() {
    let path = String::from("%TAG%/part/%A%");
    println!("tag=%TAG% seg={} n={}", first_seg%ID%(&path), apply%ID%(first_seg%ID%, &path));
}'''
    out = 'tag={} seg={} n={}'.format(v['TAG'], v['TAG'], len(v['TAG']))
    return code, out


def g10(v, n):
    tag = v['TAG']; a = v['A']
    code = '''trait Named%ID%<'a> {
    fn name(&self) -> &'a str;
}

struct Entry%ID%<'a> {
    label: &'a str,
}

impl<'a> Named%ID%<'a> for Entry%ID%<'a> {
    fn name(&self) -> &'a str { self.label }
}

fn main() {
    let label = String::from("%TAG%-entry-%A%");
    let entry = Entry%ID% { label: &label };
    let obj: Box<dyn Named%ID%<'_> + '_> = Box::new(entry);
    println!("tag=%TAG% name={} len={}", obj.name(), obj.name().len());
}'''
    name = '{}-entry-{}'.format(tag, a)
    out = 'tag={} name={} len={}'.format(tag, name, len(name))
    return code, out


def g11(v, n):
    a = v['A']
    code = '''fn first_word%ID%(s: &str) -> &str {
    s.split_whitespace().next().unwrap_or("")
}

fn main() {
    let line = String::from("%TAG% alpha %A%");
    println!("tag=%TAG% word={} rest={}", first_word%ID%(&line), line);
}'''
    out = 'tag={} word={} rest={} alpha {}'.format(v['TAG'], v['TAG'], v['TAG'], a)
    return code, out


def g12(v, n):
    tag = v['TAG']
    code = '''struct Inner%ID%<'a> {
    value: &'a str,
}

struct Outer%ID%<'a> {
    inner: &'a Inner%ID%<'a>,
}

fn main() {
    let owned = String::from("%TAG%-nested");
    let inner = Inner%ID% { value: &owned };
    let outer = Outer%ID% { inner: &inner };
    let doubled: &&str = &outer.inner.value;
    println!("tag=%TAG% v={} deref={} len={}", outer.inner.value, *doubled, doubled.len());
}'''
    s = tag + '-nested'
    out = 'tag={} v={} deref={} len={}'.format(tag, s, s, len(s))
    return code, out


def g13(v, n):
    tag = v['TAG']
    code = '''fn main() {
    let a = String::from("%TAG%-c");
    let b = String::from("%TAG%-a");
    let c = String::from("%TAG%-b");
    let mut refs: Vec<&str> = vec![&a, &b, &c];
    refs.sort();
    println!("tag=%TAG% first={} last={} n={}", refs[0], refs[refs.len() - 1], refs.len());
}'''
    out = 'tag={} first={}-a last={}-c n=3'.format(tag, tag, tag)
    return code, out


def g14(v, n):
    tag = v['TAG']; a = v['A']
    code = '''fn main() {
    let tag = String::from("%TAG%");
    let prefix = String::from("pfx");
    let build = move |n: u32| format!("{}-{}-{}", tag, prefix, n);
    let out = build(%A%);
    println!("tag=%TAG% out={} len={}", out, out.len());
}'''
    s = '{}-pfx-{}'.format(tag, a)
    out = 'tag={} out={} len={}'.format(tag, s, len(s))
    return code, out


# ==================== 结构体 / 枚举 / 模式匹配组 S01-S12 ====================

def s01(v, n):
    a, d = v['A'], v['D']
    code = '''#[derive(Debug, Clone, PartialEq)]
struct Config%ID% {
    tag: String,
    limit: u32,
}

impl Config%ID% {
    fn new(tag: &str, limit: u32) -> Result<Self, String> {
        if limit == 0 { return Err(format!("bad-limit:{}", tag)); }
        Ok(Self { tag: tag.to_string(), limit })
    }
    fn bump(&mut self, delta: u32) { self.limit = self.limit.saturating_add(delta); }
    fn is_valid(&self) -> bool { self.limit > 0 }
}

fn main() {
    match Config%ID%::new("%TAG%", %A%) {
        Ok(mut cfg) => {
            cfg.bump(%D%);
            println!("tag=%TAG% cfg={:?} valid={}", cfg, cfg.is_valid());
        }
        Err(err) => println!("err={}", err),
    }
}'''
    out = 'tag={} cfg=Config{} {{ tag: "{}", limit: {} }} valid=true'.format(v['TAG'], v['ID'], v['TAG'], a + d)
    return code, out


def s02(v, n):
    a, b = v['A'], v['B']
    code = '''#[derive(Debug, Clone, Copy, PartialEq)]
struct Millis%ID%(u32);

impl Millis%ID% {
    fn from_secs(s: u32) -> Self { Self(s * 1000) }
    fn value(self) -> u32 { self.0 }
}

fn main() {
    let first = Millis%ID%::from_secs(%A%);
    let second = Millis%ID%(%B%);
    println!("tag=%TAG% ms1={} ms2={} total={}", first.value(), second.value(), first.value() + second.value());
}'''
    out = 'tag={} ms1={} ms2={} total={}'.format(v['TAG'], a * 1000, b, a * 1000 + b)
    return code, out


def s03(v, n):
    a, b = v['A'], v['B']
    code = '''#[derive(Debug, PartialEq)]
enum Cmd%ID% {
    Set(u32),
    Add(u32),
    Stop,
}

fn parse%ID%(line: &str) -> Option<Cmd%ID%> {
    let mut it = line.split_whitespace();
    let head = it.next()?;
    let arg = it.next();
    match head {
        "set" => {
            let Some(v) = arg.and_then(|s| s.parse::<u32>().ok()) else { return None; };
            Some(Cmd%ID%::Set(v))
        }
        "add" => arg.and_then(|s| s.parse::<u32>().ok()).map(Cmd%ID%::Add),
        "stop" => Some(Cmd%ID%::Stop),
        _ => None,
    }
}

fn main() {
    let lines = ["set %A%", "set xyz", "stop"];
    for (i, line) in lines.iter().enumerate() {
        println!("tag=%TAG% {} {:?}", i, parse%ID%(line));
    }
}'''
    out = 'tag={} 0 Some(Set({})) | tag={} 1 None | tag={} 2 Some(Stop)'.format(v['TAG'], a, v['TAG'], v['TAG'])
    return code, out


def s04(v, n):
    a, b = v['A'], v['B']
    code = '''#[derive(Debug, Clone, Copy, PartialEq)]
enum State%ID% {
    Idle,
    Running(u32),
    Done,
}

fn step%ID%(state: State%ID%, event: u8) -> State%ID% {
    match (state, event) {
        (State%ID%::Idle, 1) => State%ID%::Running(%A%),
        (State%ID%::Running(n), 2) => State%ID%::Running(n + %B%),
        (State%ID%::Running(_), 3) => State%ID%::Done,
        (s, _) => s,
    }
}

fn main() {
    let s = State%ID%::Idle;
    let s = step%ID%(s, 1);
    let s = step%ID%(s, 2);
    let end = step%ID%(s, 3);
    println!("tag=%TAG% mid={:?} end={:?}", s, end);
}'''
    out = 'tag={} mid=Running({}) end=Done'.format(v['TAG'], a + b)
    return code, out


def s05(v, n):
    a, b = v['A'], v['B']
    def classify(x):
        if x == 0:
            return 'zero'
        if x >= 1000:
            return 'large'
        if 1 <= x <= 9:
            return 'small-even' if x % 2 == 0 else 'small-odd'
        return 'even' if x % 2 == 0 else 'odd'
    code = '''fn classify%ID%(n: u32) -> &'static str {
    match n {
        0 => "zero",
        x @ 1..=9 => if x % 2 == 0 { "small-even" } else { "small-odd" },
        x if x >= 1000 => "large",
        x if x % 2 == 0 => "even",
        _ => "odd",
    }
}

fn main() {
    println!("tag=%TAG% a={} b={}", classify%ID%(%A%), classify%ID%(%B%));
}'''
    out = 'tag={} a={} b={}'.format(v['TAG'], classify(a), classify(b))
    return code, out


def s06(v, n):
    a, b, c = v['A'], v['B'], v['C']
    code = '''fn parse_num%ID%(s: &str) -> Option<u32> {
    s.trim().parse().ok()
}

fn main() {
    let a = parse_num%ID%("%A%")
        .map(|v| v + %B%)
        .and_then(|v| if v > 0 { Some(v) } else { None })
        .unwrap_or(0);
    let b = parse_num%ID%("%TAG% bad").unwrap_or(%C%);
    println!("tag=%TAG% a={} b={} sum={}", a, b, a + b);
}'''
    out = 'tag={} a={} b={} sum={}'.format(v['TAG'], a + b, c, a + b + c)
    return code, out


def s07(v, n):
    a, b, c, d = v['A'], v['B'], v['C'], v['D']
    code = '''#[derive(Debug)]
struct Point%ID% {
    x: i32,
    y: i32,
}

#[derive(Debug)]
enum Shape%ID% {
    Dot(Point%ID%),
    Rect { top: Point%ID%, w: i32, h: i32 },
}

fn main() {
    let shape = Shape%ID%::Rect {
        top: Point%ID% { x: %A%i32, y: %B%i32 },
        w: %C%i32,
        h: %D%i32,
    };
    let area = match shape {
        Shape%ID%::Dot(Point%ID% { x, y }) => x + y,
        Shape%ID%::Rect { top: Point%ID% { x, y }, w, h } => (x + y) + w * h,
    };
    println!("tag=%TAG% area={}", area);
}'''
    out = 'tag={} area={}'.format(v['TAG'], a + b + c * d)
    return code, out


def s08(v, n):
    a, b, c, d = v['A'], v['B'], v['C'], v['D']
    if (a, 1) <= (b, 2):
        first = 'Key{} {{ channel: {}, slot: 1 }}'.format(v['ID'], a)
    else:
        first = 'Key{} {{ channel: {}, slot: 2 }}'.format(v['ID'], b)
    code = '''use std::collections::{BTreeMap, HashSet};

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash, PartialOrd, Ord)]
struct Key%ID% {
    channel: u8,
    slot: u8,
}

fn main() {
    let mut map = BTreeMap::new();
    let k1 = Key%ID% { channel: %A%u8, slot: 1 };
    let k2 = Key%ID% { channel: %B%u8, slot: 2 };
    *map.entry(k1).or_insert(0u32) += %C%u32;
    *map.entry(k2).or_insert(0u32) += %D%u32;
    let set: HashSet<Key%ID%> = [k1, k2, k1].into_iter().collect();
    println!("tag=%TAG% entries={} set={} first={:?}", map.len(), set.len(), map.keys().next().unwrap());
}'''
    out = 'tag={} entries=2 set=2 first={}'.format(v['TAG'], first)
    return code, out


def s09(v, n):
    a = v['A']
    code = '''#[derive(Debug, Clone, PartialEq)]
struct Options%ID% {
    retries: u8,
    timeout_ms: u32,
    verbose: bool,
}

impl Default for Options%ID% {
    fn default() -> Self { Self { retries: 3, timeout_ms: 500, verbose: false } }
}

fn main() {
    let base = Options%ID%::default();
    let custom = Options%ID% { timeout_ms: %A% * 10, verbose: true, ..base.clone() };
    println!("tag=%TAG% retries={} timeout={} verbose={} base_timeout={}", custom.retries, custom.timeout_ms, custom.verbose, base.timeout_ms);
}'''
    out = 'tag={} retries=3 timeout={} verbose=true base_timeout=500'.format(v['TAG'], a * 10)
    return code, out


def s10(v, n):
    a = v['A']
    code = '''struct Marker%ID%;

impl Marker%ID% {
    fn tag() -> &'static str { "%TAG%" }
}

fn main() {
    let _marker = Marker%ID%;
    let mut evens = 0u32;
    for i in 1..=%A%u32 {
        if i % 2 == 0 { evens += 1; }
    }
    println!("tag={} evens={}", Marker%ID%::tag(), evens);
}'''
    out = 'tag={} evens={}'.format(v['TAG'], a // 2)
    return code, out


def s11(v, n):
    nums = [v['A'], v['B'], v['C']]
    total = sum(x for x in nums if x % 2 == 0)
    maybe = 'Some({})'.format(total) if total > 0 else 'None'
    code = '''fn main() {
    let mut stack = vec![%A%u32, %B%u32, %C%u32];
    let mut total = 0u32;
    while let Some(v) = stack.pop() {
        if let 0 = v % 2 { total += v; }
    }
    let maybe = if total > 0 { Some(total) } else { None };
    println!("tag=%TAG% total={:?} left={}", maybe, stack.len());
}'''
    out = 'tag={} total={} left=0'.format(v['TAG'], maybe)
    return code, out


def s12(v, n):
    a = v['A']
    code = '''use std::mem::discriminant;

#[derive(Debug, Clone, Copy, PartialEq)]
enum Evt%ID% {
    Press(u32),
    Release,
    Tick,
}

fn main() {
    let evt = Evt%ID%::Press(%A%);
    let is_press = matches!(evt, Evt%ID%::Press(_));
    let same_variant = discriminant(&evt) == discriminant(&Evt%ID%::Release);
    let code = match evt {
        Evt%ID%::Press(n) => n as i32,
        Evt%ID%::Release => -1,
        Evt%ID%::Tick => 0,
    };
    println!("tag=%TAG% press={} same={} code={}", is_press, same_variant, code);
}'''
    out = 'tag={} press=true same=false code={}'.format(v['TAG'], a)
    return code, out


# ==================== 工程 / 总线主机模型组 E01-E36 ====================

def e01(v, n):
    code = '''trait Bus%ID% {
    fn tag(&self) -> &'static str;
    fn write(&mut self, reg: u8, val: u8) -> Result<(), String>;
    fn write_log(&mut self, reg: u8, vals: &[u8]) -> Result<usize, String> {
        for (i, val) in vals.iter().enumerate() {
            self.write(reg.wrapping_add(i as u8), *val)?;
        }
        Ok(vals.len())
    }
}

struct MockBus%ID% {
    tag: &'static str,
    written: usize,
}

impl Bus%ID% for MockBus%ID% {
    fn tag(&self) -> &'static str { self.tag }
    fn write(&mut self, _reg: u8, _val: u8) -> Result<(), String> {
        self.written += 1;
        Ok(())
    }
}

fn main() {
    let mut bus = MockBus%ID% { tag: "%TAG%", written: 0 };
    let n = bus.write_log(0x10, &[%A%u8, %B%u8, %C%u8]).unwrap();
    println!("tag={} written={} n={}", bus.tag(), bus.written, n);
}'''
    out = 'tag={} written=3 n=3'.format(v['TAG'])
    return code, out


def e02(v, n):
    a, b = v['A'], v['B']
    code = '''trait Device%ID% {
    fn name(&self) -> &'static str;
    fn read(&self, reg: u8) -> u8;
}

struct DevA%ID%;
impl Device%ID% for DevA%ID% {
    fn name(&self) -> &'static str { "A" }
    fn read(&self, reg: u8) -> u8 { reg.wrapping_add(%A%u8) }
}

struct DevB%ID%;
impl Device%ID% for DevB%ID% {
    fn name(&self) -> &'static str { "B" }
    fn read(&self, reg: u8) -> u8 { reg ^ %B%u8 }
}

fn main() {
    let devices: Vec<Box<dyn Device%ID%>> = vec![Box::new(DevA%ID%), Box::new(DevB%ID%)];
    for d in &devices {
        println!("tag=%TAG% dev={} reg5={}", d.name(), d.read(5));
    }
}'''
    r1 = _u8(5 + a); r2 = _u8(5 ^ b)
    out = 'tag={} dev=A reg5={} | tag={} dev=B reg5={}'.format(v['TAG'], r1, v['TAG'], r2)
    return code, out


def e03(v, n):
    a, b = v['A'], v['B']
    code = '''trait Convert%ID% {
    type Out;
    fn convert(&self, n: u32) -> Self::Out;
}

struct Double%ID%;
impl Convert%ID% for Double%ID% {
    type Out = u32;
    fn convert(&self, n: u32) -> u32 { n * 2 }
}

struct Label%ID%;
impl Convert%ID% for Label%ID% {
    type Out = String;
    fn convert(&self, n: u32) -> String { format!("%TAG%-{}", n) }
}

fn run%ID%<C: Convert%ID%>(c: &C, n: u32) -> C::Out { c.convert(n) }

fn main() {
    let d = run%ID%(&Double%ID%, %A%);
    let l = run%ID%(&Label%ID%, %B%);
    println!("tag=%TAG% d={} l={}", d, l);
}'''
    out = 'tag={} d={} l={}-{}'.format(v['TAG'], a * 2, v['TAG'], b)
    return code, out


def e04(v, n):
    data = [v['A'], v['B'], v['C'], v['D']]
    picks = ['{}:{}'.format(i, x) for i, x in enumerate(data) if x % 2 == 0 or x > 10]
    total = sum(x for x in data if x > 5)
    code = '''fn main() {
    let data = vec![%A%u32, %B%u32, %C%u32, %D%u32];
    let out: Vec<String> = data.iter().enumerate()
        .filter(|(_, v)| **v % 2 == 0 || **v > 10)
        .map(|(i, v)| format!("{}:{}", i, v))
        .collect();
    let total: u32 = data.iter().filter(|v| **v > 5).sum();
    println!("tag=%TAG% out={} total={}", out.join(","), total);
}'''
    out = 'tag={} out={} total={}'.format(v['TAG'], ','.join(picks), total)
    return code, out


def e05(v, n):
    a = v['A']
    bonus = a % 3
    code = '''use std::collections::BTreeMap;

fn main() {
    let events = [("i2c", "ok"), ("spi", "nack"), ("i2c", "nack"), ("i2c", "ok"), ("uart", "ok")];
    let mut counts: BTreeMap<&str, u32> = BTreeMap::new();
    for (bus, status) in events {
        if status == "ok" || %A% > 0 {
            *counts.entry(bus).or_insert(0) += 1;
        }
    }
    let mut parts = Vec::new();
    for (k, v) in &counts { parts.push(format!("{}={}", k, v)); }
    println!("tag=%TAG% {} bonus=%A%", parts.join(" "));
}'''
    out = 'tag={} i2c=3 spi=1 uart=1 bonus={}'.format(v['TAG'], a)
    return code, out


def e06(v, n):
    a, b, c = v['A'], v['B'], v['C']
    code = '''use std::cell::RefCell;
use std::rc::Rc;

fn main() {
    let counter = Rc::new(RefCell::new(%A%u32));
    let first = Rc::clone(&counter);
    let second = Rc::clone(&counter);
    *first.borrow_mut() += %B%u32;
    *second.borrow_mut() += %C%u32;
    let total = *counter.borrow();
    println!("tag=%TAG% count={} strong={}", total, Rc::strong_count(&counter));
}'''
    out = 'tag={} count={} strong=3'.format(v['TAG'], a + b + c)
    return code, out


def e07(v, n):
    code = '''use std::cell::RefCell;
use std::rc::{Rc, Weak};

struct Node%ID% {
    name: &'static str,
    parent: RefCell<Option<Weak<Node%ID%>>>,
}

fn main() {
    let root = Rc::new(Node%ID% { name: "%TAG%-root", parent: RefCell::new(None) });
    let child = Rc::new(Node%ID% { name: "%TAG%-child", parent: RefCell::new(Some(Rc::downgrade(&root))) });
    let parent_name = child.parent.borrow().as_ref().and_then(|w| w.upgrade()).map(|n| n.name).unwrap_or("none");
    println!("tag=%TAG% parent={} strong_root={}", parent_name, Rc::strong_count(&root));
}'''
    out = 'tag={} parent={}-root strong_root=1'.format(v['TAG'], v['TAG'])
    return code, out


def e08(v, n):
    a, b = v['A'], v['B']
    code = '''use std::fmt;

#[derive(Debug, PartialEq)]
enum BusErr%ID% {
    Nack(u8),
    Timeout(u32),
}

impl fmt::Display for BusErr%ID% {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            BusErr%ID%::Nack(addr) => write!(f, "%TAG% nack at {}", addr),
            BusErr%ID%::Timeout(ms) => write!(f, "%TAG% timeout after {}ms", ms),
        }
    }
}

impl std::error::Error for BusErr%ID% {}

fn read_reg%ID%(addr: u8) -> Result<u8, BusErr%ID%> {
    if addr == 0 { Err(BusErr%ID%::Nack(%A%u8)) } else { Ok(addr.wrapping_add(%B%u8)) }
}

fn run%ID%() -> Result<u8, BusErr%ID%> {
    let ok = read_reg%ID%(1)?;
    let missing = read_reg%ID%(0).unwrap_or(0);
    Ok(ok.wrapping_add(missing))
}

fn main() {
    match run%ID%() {
        Ok(v) => println!("tag=%TAG% ok={} err={}", v, read_reg%ID%(0).unwrap_err()),
        Err(e) => println!("tag=%TAG% fail={}", e),
    }
}'''
    out = 'tag={} ok={} err={} nack at {}'.format(v['TAG'], _u8(1 + b), v['TAG'], a)
    return code, out


def e09(v, n):
    a = v['A']
    code = '''fn try_op%ID%(n: u32, fail_until: u32) -> Result<u32, u8> {
    if n <= fail_until { Err(n as u8) } else { Ok(n * %A%u32) }
}

fn retry%ID%(max: u32, fail_until: u32) -> Result<u32, u8> {
    let mut last = 0u8;
    for i in 1..=max {
        match try_op%ID%(i, fail_until) {
            Ok(v) => return Ok(v),
            Err(e) => last = e,
        }
    }
    Err(last)
}

fn main() {
    let first = retry%ID%(5, 2);
    let second = retry%ID%(2, 3);
    println!("tag=%TAG% first={:?} second={:?}", first, second);
}'''
    out = 'tag={} first=Ok({}) second=Err(2)'.format(v['TAG'], 3 * a)
    return code, out


def e10(v, n):
    a = v['A']
    code = '''mod bus%ID% {
    pub mod proto {
        pub fn frame(tag: &str, value: u32) -> String {
            format!("{}:{}", tag, value)
        }
    }
    pub fn version() -> &'static str { "%TAG%-v1" }
}

fn main() {
    let frame = bus%ID%::proto::frame("%TAG%", %A%);
    println!("tag=%TAG% frame={} version={}", frame, bus%ID%::version());
}'''
    out = 'tag={} frame={}:{} version={}-v1'.format(v['TAG'], v['TAG'], a, v['TAG'])
    return code, out


def e11(v, n):
    a, b, c = v['A'], v['B'], v['C']
    total = a + b + c
    code = '''fn checksum%ID%(data: &[u8]) -> u8 {
    data.iter().fold(0u8, |acc, b| acc.wrapping_add(*b))
}

fn main() {
    let data = [%A%u8, %B%u8, %C%u8];
    let sum = checksum%ID%(&data);
    assert_eq!(sum, %A%u8 + %B%u8 + %C%u8);
    let status = if sum == checksum%ID%(&data) { "pass" } else { "fail" };
    println!("tag=%TAG% checksum={} test={}", sum, status);
}'''
    out = 'tag={} checksum={} test=pass'.format(v['TAG'], total)
    return code, out


def e12(v, n):
    a, b = v['A'], v['B']
    code = '''struct MockI2c%ID% {
    log: Vec<(u8, Vec<u8>)>,
}

impl MockI2c%ID% {
    fn new() -> Self { Self { log: Vec::new() } }
    fn write(&mut self, addr: u8, data: &[u8]) -> Result<(), &'static str> {
        if addr == 0 { return Err("%TAG%-nack"); }
        self.log.push((addr, data.to_vec()));
        Ok(())
    }
}

fn main() {
    let mut bus = MockI2c%ID%::new();
    let ok = bus.write(%A%u8, &[0x01, %B%u8]);
    let err = bus.write(0, &[0xFF]);
    println!("tag=%TAG% ok={} log={} err={:?}", ok.is_ok(), bus.log.len(), err);
    println!("tag=%TAG% first={:?}", bus.log[0]);
}'''
    out = 'tag={} ok=true log=1 err=Err("{}-nack") | tag={} first=({}, [1, {}])'.format(v['TAG'], v['TAG'], v['TAG'], a, b)
    return code, out


def e13(v, n):
    a = v['A']
    code = '''use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let shared = Arc::new(Mutex::new(0u32));
    let mut handles = Vec::new();
    for i in 1..=3u32 {
        let counter = Arc::clone(&shared);
        handles.push(thread::spawn(move || {
            let mut guard = counter.lock().unwrap();
            *guard += i * %A%u32;
        }));
    }
    for h in handles { h.join().unwrap(); }
    let total = *shared.lock().unwrap();
    println!("tag=%TAG% total={} strong={}", total, Arc::strong_count(&shared));
}'''
    out = 'tag={} total={} strong=1'.format(v['TAG'], 6 * a)
    return code, out


def e14(v, n):
    a = v['A']
    total = a * (a + 1) // 2
    code = '''use std::sync::atomic::{AtomicUsize, Ordering};

fn main() {
    let counter = AtomicUsize::new(0);
    for i in 1..=%A%usize {
        counter.fetch_add(i, Ordering::Relaxed);
    }
    let old = counter.fetch_add(10, Ordering::AcqRel);
    println!("tag=%TAG% old={} new={}", old, counter.load(Ordering::SeqCst));
}'''
    out = 'tag={} old={} new={}'.format(v['TAG'], total, total + 10)
    return code, out


def e15(v, n):
    a = v['A']
    code = '''use std::sync::mpsc;
use std::thread;

fn main() {
    let (tx, rx) = mpsc::channel();
    let mut handles = Vec::new();
    for i in 0..2u32 {
        let worker = tx.clone();
        handles.push(thread::spawn(move || {
            for k in 1..=2u32 {
                worker.send(i * 10 + k + %A%u32).unwrap();
            }
        }));
    }
    drop(tx);
    let mut got: Vec<u32> = rx.iter().collect();
    for h in handles { h.join().unwrap(); }
    got.sort();
    println!("tag=%TAG% n={} min={} max={}", got.len(), got[0], got[got.len() - 1]);
}'''
    out = 'tag={} n=4 min={} max={}'.format(v['TAG'], a + 1, a + 12)
    return code, out


def e16(v, n):
    a = v['A']
    code = '''#[derive(Debug, Clone, Copy, PartialEq)]
enum Poll%ID% {
    Pending(u8),
    Ready(u8),
}

fn poll_step%ID%(round: u8, need: u8, base: u8) -> Poll%ID% {
    if round < need { Poll%ID%::Pending(round) } else { Poll%ID%::Ready(base + round) }
}

fn main() {
    let mut ready = None;
    for round in 0..5u8 {
        match poll_step%ID%(round, 2, %A%u8) {
            Poll%ID%::Pending(_) => continue,
            Poll%ID%::Ready(value) => { ready = Some(value); break; }
        }
    }
    println!("tag=%TAG% ready={:?}", ready);
}'''
    out = 'tag={} ready=Some({})'.format(v['TAG'], a + 2)
    return code, out


def e17(v, n):
    a, b = v['A'], v['B']
    reg = a * 256 + b
    field = a & 15
    code = '''macro_rules! bits%ID% {
    ($val:expr, $lo:expr, $width:expr) => {{
        let mask = (1u32 << $width) - 1;
        ($val >> $lo) & mask
    }};
}

fn main() {
    let reg = (%A%u32) << 8 | (%B%u32);
    let field = bits%ID%!(reg, 8, 4);
    println!("tag=%TAG% reg={} field={}", reg, field);
}'''
    out = 'tag={} reg={} field={}'.format(v['TAG'], reg, field)
    return code, out


def e18(v, n):
    a, b = v['A'], v['B']
    code = '''#[repr(C)]
#[derive(Debug, PartialEq)]
struct Hdr%ID% {
    addr: u8,
    len: u16,
}

fn main() {
    let header = Hdr%ID% { addr: %A%u8, len: %B%u16 };
    let ptr: *const Hdr%ID% = &header;
    let copy = unsafe { std::ptr::read(ptr) };
    println!("tag=%TAG% addr={} len={} eq={}", copy.addr, copy.len, copy == header);
}'''
    out = 'tag={} addr={} len={} eq=true'.format(v['TAG'], a, b)
    return code, out


def e19(v, n):
    a, b, c, d = v['A'], v['B'], v['C'], v['D']
    code = '''struct Queue%ID% {
    buf: [u8; 4],
    head: usize,
    len: usize,
}

impl Queue%ID% {
    fn new() -> Self { Self { buf: [0; 4], head: 0, len: 0 } }
    fn push(&mut self, v: u8) -> Result<(), u8> {
        if self.len == 4 { return Err(v); }
        let idx = (self.head + self.len) % 4;
        self.buf[idx] = v;
        self.len += 1;
        Ok(())
    }
    fn pop(&mut self) -> Option<u8> {
        if self.len == 0 { return None; }
        let value = self.buf[self.head];
        self.head = (self.head + 1) % 4;
        self.len -= 1;
        Some(value)
    }
}

fn main() {
    let mut q = Queue%ID%::new();
    let mut overflow = 0u32;
    for value in [%A%u8, %B%u8, %C%u8, %D%u8, %A%u8 + 1] {
        if q.push(value).is_err() { overflow += 1; }
    }
    let first = q.pop().unwrap_or(0);
    println!("tag=%TAG% overflow={} first={} len={}", overflow, first, q.len);
}'''
    out = 'tag={} overflow=1 first={} len=3'.format(v['TAG'], a)
    return code, out


def e20(v, n):
    a, b = v['A'], v['B']
    code = '''trait OutputPin%ID% {
    type Error;
    fn set_high(&mut self) -> Result<(), Self::Error>;
    fn set_low(&mut self) -> Result<(), Self::Error>;
}

trait I2c%ID% {
    type Error;
    fn write(&mut self, addr: u8, bytes: &[u8]) -> Result<(), Self::Error>;
}

struct FakePin%ID% { state: bool }
impl OutputPin%ID% for FakePin%ID% {
    type Error = ();
    fn set_high(&mut self) -> Result<(), ()> { self.state = true; Ok(()) }
    fn set_low(&mut self) -> Result<(), ()> { self.state = false; Ok(()) }
}

struct FakeBus%ID% { last: u8 }
impl I2c%ID% for FakeBus%ID% {
    type Error = ();
    fn write(&mut self, addr: u8, bytes: &[u8]) -> Result<(), ()> {
        if addr == 0 { return Err(()); }
        self.last = bytes[0];
        Ok(())
    }
}

fn blink%ID%(pin: &mut impl OutputPin%ID%, bus: &mut impl I2c%ID%) -> Result<(), ()> {
    pin.set_high().map_err(|_| ())?;
    bus.write(%A%u8, &[%B%u8]).map_err(|_| ())?;
    pin.set_low().map_err(|_| ())?;
    Ok(())
}

fn main() {
    let mut pin = FakePin%ID% { state: false };
    let mut bus = FakeBus%ID% { last: 0 };
    let result = blink%ID%(&mut pin, &mut bus);
    println!("tag=%TAG% ok={} pin={} last={}", result.is_ok(), pin.state, bus.last);
}'''
    out = 'tag={} ok=true pin=false last={}'.format(v['TAG'], b)
    return code, out


def e21(v, n):
    a, b, c, d = v['A'], v['B'], v['C'], v['D']
    frame = [(a << 1) & 0xFE, b, c, d]
    total = _u8(sum(frame))
    code = '''fn encode_i2c%ID%(addr: u8, reg: u8, data: &[u8]) -> Vec<u8> {
    let mut frame = vec![(addr << 1) & 0xFE, reg];
    frame.extend_from_slice(data);
    frame
}

fn checksum%ID%(bytes: &[u8]) -> u8 {
    bytes.iter().fold(0u8, |acc, b| acc.wrapping_add(*b))
}

fn main() {
    let frame = encode_i2c%ID%((%A%u8 & 0x7F), %B%u8, &[%C%u8, %D%u8]);
    println!("tag=%TAG% frame={:?} sum={}", frame, checksum%ID%(&frame));
}'''
    out = 'tag={} frame={} sum={}'.format(v['TAG'], frame, total)
    return code, out


def e22(v, n):
    a, b, c = v['A'], v['B'], v['C']
    def rotl1(x):
        return ((x << 1) | (x >> 7)) & 0xFF
    outv = [_u8(rotl1(b) ^ a), _u8(rotl1(c) ^ a)]
    code = '''fn spi_exchange%ID%(bytes: &[u8]) -> Vec<u8> {
    bytes.iter().map(|b| b.rotate_left(1) ^ (%A%u8)).collect()
}

fn main() {
    let out = spi_exchange%ID%(&[%B%u8, %C%u8]);
    println!("tag=%TAG% out={:?} len={}", out, out.len());
}'''
    out = 'tag={} out={} len=2'.format(v['TAG'], outv)
    return code, out


def e23(v, n):
    a = v['A']
    frame = (a << 1) | (1 << 9)
    bits = format(frame, '010b')
    byte = (frame >> 1) & 0xFF
    code = '''fn uart_frame%ID%(byte: u8) -> u16 {
    let start = 0u16;
    let data = (byte as u16) << 1;
    let stop = 1u16 << 9;
    start | data | stop
}

fn main() {
    let frame = uart_frame%ID%(%A%u8);
    println!("tag=%TAG% frame={:010b} byte={}", frame, ((frame >> 1) & 0xFF) as u8);
}'''
    out = 'tag={} frame={} byte={}'.format(v['TAG'], bits, byte)
    return code, out


def e24(v, n):
    a, b, c = v['A'], v['B'], v['C']
    code = '''#[derive(Debug, Clone, PartialEq)]
struct CanFrame%ID% {
    id: u16,
    data: Vec<u8>,
}

impl CanFrame%ID% {
    fn new(id: u16, data: &[u8]) -> Self {
        Self { id: id & 0x7FF, data: data.to_vec() }
    }
    fn dlc(&self) -> u8 { self.data.len() as u8 }
}

fn main() {
    let frame = CanFrame%ID%::new(%A%u16, &[%B%u8, %C%u8]);
    println!("tag=%TAG% id={} dlc={} data={:?}", frame.id, frame.dlc(), frame.data);
}'''
    out = 'tag={} id={} dlc=2 data={}'.format(v['TAG'], a, [b, c])
    return code, out


def e25(v, n):
    a, b, c, d = v['A'], v['B'], v['C'], v['D']
    code = '''struct Ring%ID% {
    data: Vec<u8>,
    cap: usize,
    head: usize,
    len: usize,
}

impl Ring%ID% {
    fn new(cap: usize) -> Self { Self { data: vec![0; cap], cap, head: 0, len: 0 } }
    fn push(&mut self, v: u8) -> bool {
        if self.len == self.cap { return false; }
        let idx = (self.head + self.len) % self.cap;
        self.data[idx] = v;
        self.len += 1;
        true
    }
    fn pop(&mut self) -> Option<u8> {
        if self.len == 0 { return None; }
        let value = self.data[self.head];
        self.head = (self.head + 1) % self.cap;
        self.len -= 1;
        Some(value)
    }
}

fn main() {
    let mut ring = Ring%ID%::new(3);
    for value in [%A%u8, %B%u8, %C%u8, %D%u8] { let _ = ring.push(value); }
    let first = ring.pop();
    let second = ring.pop();
    println!("tag=%TAG% first={:?} second={:?} len={}", first, second, ring.len);
}'''
    out = 'tag={} first=Some({}) second=Some({}) len=1'.format(v['TAG'], a, b)
    return code, out


def e26(v, n):
    code = '''#[derive(Debug, Clone, Copy, PartialEq)]
enum Deb%ID% {
    Idle,
    Count(u8),
    Stable(bool),
}

fn tick%ID%(state: Deb%ID%, raw: bool, need: u8) -> Deb%ID% {
    match (state, raw) {
        (Deb%ID%::Idle, false) => Deb%ID%::Idle,
        (Deb%ID%::Idle, true) => Deb%ID%::Count(1),
        (Deb%ID%::Count(n), true) if n + 1 >= need => Deb%ID%::Stable(true),
        (Deb%ID%::Count(n), true) => Deb%ID%::Count(n + 1),
        (Deb%ID%::Count(_), false) => Deb%ID%::Idle,
        (Deb%ID%::Stable(v), b) if b != v => Deb%ID%::Count(1),
        (s, _) => s,
    }
}

fn main() {
    let mut state = Deb%ID%::Idle;
    for raw in [true, true, true, false] { state = tick%ID%(state, raw, 3); }
    println!("tag=%TAG% state={:?}", state);
}'''
    out = 'tag={} state=Count(1)'.format(v['TAG'])
    return code, out


def e27(v, n):
    a = v['A']
    code = '''fn parse_header%ID%(buf: &[u8]) -> Result<(u8, usize), &'static str> {
    if buf.len() < 2 { return Err("%TAG%-short"); }
    let len = (buf[0] as usize) << 8 | buf[1] as usize;
    if len > 64 { return Err("%TAG%-too-long"); }
    Ok((buf[0], len))
}

fn main() {
    let good = parse_header%ID%(&[0, %A%u8]);
    let bad = parse_header%ID%(&[0, 200]);
    println!("tag=%TAG% good={:?} bad={:?}", good, bad);
}'''
    out = 'tag={} good=Ok((0, {})) bad=Err("{}-too-long")'.format(v['TAG'], a, v['TAG'])
    return code, out


def e28(v, n):
    a = v['A']
    code = '''fn parse_args%ID%(args: &[&str]) -> Result<(u8, bool), String> {
    let mut addr = None;
    let mut verbose = false;
    for arg in args {
        if let Some(v) = arg.strip_prefix("--addr=") {
            let n: u8 = v.parse().map_err(|_| format!("%TAG%-bad-addr:{}", v))?;
            addr = Some(n);
        } else if *arg == "--verbose" {
            verbose = true;
        }
    }
    addr.map(|a| (a, verbose)).ok_or_else(|| "%TAG%-missing-addr".to_string())
}

fn main() {
    let good = parse_args%ID%(&["--verbose", "--addr=%A%"]);
    let bad = parse_args%ID%(&["--addr=xyz"]);
    println!("tag=%TAG% good={:?} bad={:?}", good, bad);
}'''
    out = 'tag={} good=Ok(({}, true)) bad=Err("{}-bad-addr:xyz")'.format(v['TAG'], a, v['TAG'])
    return code, out


def e29(v, n):
    a, b = v['A'], v['B']
    ta, tb = (1, a, 0), (1, b, 2)
    cmp = 'a<b' if ta < tb else ('a==b' if ta == tb else 'a>b')
    code = '''fn parse_ver%ID%(s: &str) -> Option<(u32, u32, u32)> {
    let mut it = s.split('.');
    Some((it.next()?.parse().ok()?, it.next()?.parse().ok()?, it.next()?.parse().ok()?))
}

fn main() {
    let a = parse_ver%ID%("1.%A%.0");
    let b = parse_ver%ID%("1.%B%.2");
    let cmp = match (a, b) {
        (Some(x), Some(y)) => if x < y { "a<b" } else if x == y { "a==b" } else { "a>b" },
        _ => "invalid",
    };
    println!("tag=%TAG% a={:?} b={:?} cmp={}", a, b, cmp);
}'''
    out = 'tag={} a=Some((1, {}, 0)) b=Some((1, {}, 2)) cmp={}'.format(v['TAG'], a, b, cmp)
    return code, out


def e30(v, n):
    a, b, c, d = v['A'], v['B'], v['C'], v['D']
    flash = (a * 100 + 37) + (b * 10 + 5) + c
    ram = c + d
    code = '''fn main() {
    let sections = [("text", %A%u32 * 100 + 37), ("rodata", %B%u32 * 10 + 5), ("data", %C%u32), ("bss", %D%u32)];
    let flash: u32 = sections.iter().filter(|(n, _)| *n != "bss").map(|(_, s)| *s).sum();
    let ram: u32 = sections.iter().filter(|(n, _)| *n == "data" || *n == "bss").map(|(_, s)| *s).sum();
    println!("tag=%TAG% flash={} ram={} sections={}", flash, ram, sections.len());
}'''
    out = 'tag={} flash={} ram={} sections=4'.format(v['TAG'], flash, ram)
    return code, out


def e31(v, n):
    a, b, c = v['A'], v['B'], v['C']
    def crc8(data):
        crc = 0
        for x in data:
            crc ^= x
            for _ in range(8):
                if crc & 0x80:
                    crc = ((crc << 1) ^ 0x07) & 0xFF
                else:
                    crc = (crc << 1) & 0xFF
        return crc
    val = crc8([a, b, c])
    code = '''fn crc8%ID%(data: &[u8]) -> u8 {
    let mut crc = 0u8;
    for b in data {
        crc ^= *b;
        for _ in 0..8 {
            if crc & 0x80 != 0 { crc = (crc << 1) ^ 0x07; } else { crc <<= 1; }
        }
    }
    crc
}

fn main() {
    let data = [%A%u8, %B%u8, %C%u8];
    println!("tag=%TAG% crc=0x{:02X} len={}", crc8%ID%(&data), data.len());
}'''
    out = 'tag={} crc=0x{:02X} len=3'.format(v['TAG'], val)
    return code, out


def e32(v, n):
    a, b, c = v['A'], v['B'], v['C']
    text = 'tag={};retry={};timeout={}'.format(a, b, c)
    code = '''fn render%ID%(pairs: &[(&str, u32)]) -> String {
    pairs.iter().map(|(k, v)| format!("{}={}", k, v)).collect::<Vec<_>>().join(";")
}

fn main() {
    let text = render%ID%(&[("tag", %A%), ("retry", %B%), ("timeout", %C%)]);
    println!("tag=%TAG% text={} len={}", text, text.len());
}'''
    out = 'tag={} text={} len={}'.format(v['TAG'], text, len(text))
    return code, out


def e33(v, n):
    a = v['A']
    base = a * 10
    seq = []
    for att in range(4):
        raw = min(base * (1 << att), 500)
        seq.append(raw + (att % 3))
    code = '''fn backoff%ID%(attempt: u32, base_ms: u32, cap_ms: u32) -> u32 {
    let factor = 1u32 << attempt.min(10);
    let raw = base_ms.saturating_mul(factor);
    raw.min(cap_ms) + (attempt % 3)
}

fn main() {
    let seq: Vec<u32> = (0..4).map(|a| backoff%ID%(a, %A%u32 * 10, 500)).collect();
    println!("tag=%TAG% seq={:?} total={}", seq, seq.iter().sum::<u32>());
}'''
    out = 'tag={} seq={} total={}'.format(v['TAG'], seq, sum(seq))
    return code, out


def e34(v, n):
    a, b = v['A'], v['B']
    mask = 0xF3
    value = ((a & 0xF) << 4) | (b & 0x3)
    nxt = (0xF0 & ~mask & 0xFF) | (value & mask)
    nxt &= 0xFF
    field = (nxt >> 4) & 0xF
    code = '''fn set_bits%ID%(reg: u32, mask: u32, value: u32) -> u32 {
    (reg & !mask) | (value & mask)
}

fn main() {
    let reg = 0x0000_00F0u32;
    let mask = 0x0000_00F3u32;
    let value = ((%A%u32 & 0xF) << 4) | (%B%u32 & 0x3);
    let next = set_bits%ID%(reg, mask, value);
    let field = (next >> 4) & 0xF;
    println!("tag=%TAG% reg=0x{:08X} field={}", next, field);
}'''
    out = 'tag={} reg=0x{:08X} field={}'.format(v['TAG'], nxt, field)
    return code, out


def e35(v, n):
    a, b, c = v['A'], v['B'], v['C']
    code = '''#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
struct Event%ID% {
    prio: u8,
    seq: u8,
    code: u8,
}

fn main() {
    let mut queue = vec![
        Event%ID% { prio: 3, seq: 1, code: %A%u8 },
        Event%ID% { prio: 1, seq: 2, code: %B%u8 },
        Event%ID% { prio: 3, seq: 0, code: %C%u8 },
    ];
    queue.sort();
    let first = queue[0];
    let order: Vec<u8> = queue.iter().map(|e| e.seq).collect();
    println!("tag=%TAG% first=({},{},{}) order={:?}", first.prio, first.seq, first.code, order);
}'''
    out = 'tag={} first=(1,2,{}) order=[2, 0, 1]'.format(v['TAG'], b)
    return code, out


def e36(v, n):
    code = '''const FEATURE_I2C%ID%: bool = true;
const FEATURE_CAN%ID%: bool = %A% > 0;

fn main() {
    let mut report = Vec::new();
    if FEATURE_I2C%ID% { report.push("i2c"); }
    if FEATURE_CAN%ID% { report.push("can"); }
    if !FEATURE_CAN%ID% { report.push("no-can"); }
    println!("tag=%TAG% features={}", report.join("+"));
}'''
    out = 'tag={} features=i2c+can'.format(v['TAG'])
    return code, out


# ==================== R04 新增：模拟/电源/电机/集合管线模板 ====================

def a01(v, n):
    a = v['A']; b = v['B']
    raw = (a * 137 + b * 31) % 4096
    mv = raw * 3300 // 4095
    code = '''fn adc_to_mv%ID%(raw: u32) -> u32 {
    raw * 3300 / 4095
}

fn main() {
    let raw = ((%A%u32 * 137 + %B%u32 * 31) % 4096) as u32;
    let mv = adc_to_mv%ID%(raw);
    println!("tag=%TAG% raw={} mv={}", raw, mv);
}'''
    out = 'tag={} raw={} mv={}'.format(v['TAG'], raw, mv)
    return code, out


def a02(v, n):
    a = v['A']
    pct = (a * 7) % 101
    max = 1000
    duty = max * pct // 100
    code = '''fn duty_count%ID%(percent: u32, max_duty: u32) -> u32 {
    let clamped = percent.min(100);
    max_duty * clamped / 100
}

fn main() {
    let pct = (%A%u32 * 7) % 101;
    let duty = duty_count%ID%(pct, 1000);
    println!("tag=%TAG% pct={} duty={}", pct, duty);
}'''
    out = 'tag={} pct={} duty={}'.format(v['TAG'], pct, duty)
    return code, out


def a03(v, n):
    a = v['A']
    steps = a % 5 + 2
    code = '''#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum MotorState%ID% { Idle, Running, Braking }

fn next%ID%(state: MotorState%ID%, cmd: u8) -> MotorState%ID% {
    match (state, cmd) {
        (MotorState%ID%::Idle, 1) => MotorState%ID%::Running,
        (MotorState%ID%::Running, 2) => MotorState%ID%::Braking,
        (MotorState%ID%::Braking, 0) => MotorState%ID%::Idle,
        (s, _) => s,
    }
}

fn main() {
    let mut state = MotorState%ID%::Idle;
    let cmds = [1u8, 2, 0, 1];
    let mut trace = Vec::new();
    for c in cmds {
        state = next%ID%(state, c);
        trace.push(format!("{:?}", state));
    }
    println!("tag=%TAG% steps=%STEPS% trace={}", trace.join(">"));
}'''
    st = 'Idle'; trace = []
    for c in [1, 2, 0, 1]:
        if st == 'Idle' and c == 1:
            st = 'Running'
        elif st == 'Running' and c == 2:
            st = 'Braking'
        elif st == 'Braking' and c == 0:
            st = 'Idle'
        trace.append(st)
    code = code.replace('%STEPS%', str(steps))
    out = 'tag={} steps={} trace={}'.format(v['TAG'], steps, '>'.join(trace))
    return code, out


def a04(v, n):
    a = v['A']; b = v['B']; c = v['C']
    raws = [(a * 53) % 4096, (b * 53) % 4096, (c * 53) % 4096]
    mvs = [r * 3600 // 4095 for r in raws]
    avg = sum(mvs) // 3
    raw_expr = 'vec![%du32, %du32, %du32]' % tuple(raws)
    code = '''fn avg_mv%ID%(raws: &[u32]) -> u32 {
    let total: u32 = raws.iter().map(|r| r * 3600 / 4095).sum();
    total / raws.len() as u32
}

fn main() {
    let raws = %RAWS%;
    let mv = avg_mv%ID%(&raws);
    println!("tag=%TAG% avg_mv={} samples={}", mv, raws.len());
}'''.replace('%RAWS%', raw_expr)
    out = 'tag={} avg_mv={} samples=3'.format(v['TAG'], avg)
    return code, out


def a05(v, n):
    a = v['A']; b = v['B']
    code = '''trait Storage%ID% {
    fn kind(&self) -> &'static str;
    fn capacity(&self) -> u32;
}

struct MemStore%ID%(u32);
struct FlashStore%ID%(u32);

impl Storage%ID% for MemStore%ID% {
    fn kind(&self) -> &'static str { "mem" }
    fn capacity(&self) -> u32 { self.0 }
}

impl Storage%ID% for FlashStore%ID% {
    fn kind(&self) -> &'static str { "flash" }
    fn capacity(&self) -> u32 { self.0 }
}

fn total%ID%<S: Storage%ID%>(items: &[S]) -> u32 {
    items.iter().map(|s| s.capacity()).sum()
}

fn main() {
    let stores: Vec<Box<dyn Storage%ID%>> = vec![
        Box::new(MemStore%ID%(%A%)),
        Box::new(FlashStore%ID%(%B%)),
    ];
    let names: Vec<&str> = stores.iter().map(|s| s.kind()).collect();
    let total = total%ID%(&[MemStore%ID%(%A%)]) + total%ID%(&[FlashStore%ID%(%B%)]);
    println!("tag=%TAG% kinds={} total={}", names.join("+"), total);
}'''
    out = 'tag={} kinds=mem+flash total={}'.format(v['TAG'], a + b)
    return code, out


def a06(v, n):
    a = v['A']; b = v['B']
    tokens = ['adc', 'pwm', 'adc', 'can', 'pwm', 'adc']
    from collections import Counter
    cnt = Counter(tokens)
    code = '''use std::collections::BTreeMap;

fn main() {
    let tokens = ["adc", "pwm", "adc", "can", "pwm", "adc"];
    let mut freq: BTreeMap<&str, u32> = BTreeMap::new();
    for t in tokens {
        *freq.entry(t).or_insert(0) += 1;
    }
    let pairs: Vec<String> = freq.iter().map(|(k, v)| format!("{}={}", k, v)).collect();
    println!("tag=%TAG% freq={}", pairs.join(","));
}'''
    pairs = ','.join('{}={}'.format(k, cnt[k]) for k in sorted(cnt))
    out = 'tag={} freq={}'.format(v['TAG'], pairs)
    return code, out


def a07(v, n):
    a = v['A']
    nums = [1 + (a + i) % 9 for i in range(5)]
    evens = [x * 2 for x in nums if x % 2 == 0]
    code = '''fn main() {
    let nums = vec![%NUMS%];
    let doubled: Vec<u32> = nums.iter().copied().filter(|x| x % 2 == 0).map(|x| x * 2).collect();
    let sum: u32 = doubled.iter().sum();
    println!("tag=%TAG% doubled={:?} sum={}", doubled, sum);
}'''.replace('%NUMS%', ', '.join(str(x) + 'u32' for x in nums))
    out = 'tag={} doubled={} sum={}'.format(v['TAG'], evens, sum(evens))
    return code, out


def a08(v, n):
    a = v['A']; b = v['B']
    code = '''trait Adc%ID% {
    fn read(&mut self) -> Result<u16, &'static str>;
}

struct MockAdc%ID% { next: Vec<u16>, fail_at: usize, calls: usize }
impl Adc%ID% for MockAdc%ID% {
    fn read(&mut self) -> Result<u16, &'static str> {
        let idx = self.calls;
        self.calls += 1;
        if idx == self.fail_at { Err("timeout") } else { Ok(self.next[idx % self.next.len()]) }
    }
}

fn main() {
    let mut adc = MockAdc%ID% { next: vec![%A%, %B%], fail_at: 2, calls: 0 };
    let mut values = Vec::new();
    let mut errors = 0;
    for _ in 0..3 {
        match adc.read() {
            Ok(v) => values.push(v),
            Err(_) => errors += 1,
        }
    }
    println!("tag=%TAG% values={:?} errors={}", values, errors);
}'''
    out = 'tag={} values=[{}, {}] errors=1'.format(v['TAG'], a, b)
    return code, out


HOST_GENERATORS = [
    g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13, g14,
    s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12,
    e01, e02, e03, e04, e05, e06, e07, e08, e09, e10, e11, e12, e13, e14, e15, e16, e17, e18,
    e19, e20, e21, e22, e23, e24, e25, e26, e27, e28, e29, e30, e31, e32, e33, e34, e35, e36,
    a01, a02, a03, a04, a05, a06, a07, a08,
]

GEN_NAMES = [fn.__name__ for fn in HOST_GENERATORS]
GEN_INDEX = {name: i for i, name in enumerate(GEN_NAMES)}


def generate(name, n, topic=''):
    v = vals(n)
    v['TOPIC'] = topic
    fn = HOST_GENERATORS[GEN_INDEX[name]]
    code, out = fn(v, n)
    code = render(code, v)
    code = '// 主题：{}（r04-{:03d} 示例 \u00b7 edition 2024 \u00b7 rustc 1.85）\n'.format(topic, n) + code.strip() + '\n'
    return {'code': code, 'output': out}


# ==================== 错误诊断块 ====================

ERR_ECODES = ['E0004', 'E0038', 'E0046', 'E0061', 'E0063', 'E0072', 'E0106', 'E0119', 'E0133', 'E0207',
              'E0277', 'E0282', 'E0308', 'E0312', 'E0373', 'E0382', 'E0425', 'E0432', 'E0433', 'E0463',
              'E0495', 'E0499', 'E0502', 'E0505', 'E0507', 'E0509', 'E0512', 'E0515', 'E0521', 'E0597',
              'E0599', 'E0603', 'E0621', 'E0658', 'E0716']


def parse_ecode(text):
    import re
    m = re.search(r'E\d{4}', text)
    return m.group(0) if m else None


def error_block(topic, n, code):
    """返回 (lang, text) 失败复现块；错误码来自标题或主题映射，全部经 rustc --explain 核验。"""
    tag = 'r04-{:03d}'.format(n)
    title = topic
    snippets = {
        'E0106': '''fn pick_left(left: &str, right: &str) -> &str { // E0106: missing lifetime specifier
    if left.len() >= right.len() { left } else { right }
}
fn main() { println!("{}", pick_left("%TAG%", "alt")); }''',
        'E0312': '''trait Borrowed%ID%<'a> { fn get(&self) -> &'a str; }
struct Holder%ID%<'a> { value: &'a str }
impl<'a> Borrowed%ID%<'static> for Holder%ID%<'a> {
    fn get(&self) -> &'static str { self.value } // E0312: lifetime may not live long enough
}
fn main() { let s = String::from("%TAG%"); let h = Holder%ID% { value: &s }; println!("{}", h.get()); }''',
        'E0515': '''fn make_ref() -> &'static str {
    let local = String::from("%TAG%");
    &local // E0515: cannot return reference to local variable `local`
}
fn main() { println!("{}", make_ref()); }''',
        'E0597': '''fn main() {
    let reference;
    {
        let local = String::from("%TAG%");
        reference = &local; // E0597: `local` does not live long enough
    }
    println!("{}", reference);
}''',
        'E0716': '''fn main() {
    let text = String::from("%TAG% ");
    let borrowed = text.trim(); // 正常写法：先绑定 text
    let bad = String::from("%TAG% ").trim(); // E0716: temporary value dropped while borrowed
    println!("{} {}", borrowed, bad);
}''',
        'E0373': '''fn main() {
    let local = String::from("%TAG%");
    let handle = std::thread::spawn(|| local); // E0373: closure may outlive current function
    let _ = handle.join();
}''',
        'E0495': '''fn choose<'a, 'b>(x: &'a str, y: &'b str) -> &'a str {
    if x.len() > y.len() { x } else { y } // E0495: cannot infer appropriate lifetime
}
fn main() { println!("{}", choose("%TAG%", "alt")); }''',
        'E0521': '''fn escape() -> impl Fn() -> &str {
    let local = String::from("%TAG%");
    move || &local // E0521: borrowed data escapes outside of closure
}
fn main() { let f = escape(); println!("{}", f()); }''',
        'E0621': '''fn with_cb<F: Fn(&str) -> &str>(f: F) -> String {
    let local = String::from("%TAG%");
    f(&local).to_string() // E0621: explicit lifetime required in the type of `f`
}
fn main() { println!("{}", with_cb(|s| s)); }''',
        'E0004': '''enum Event { Press, Release, Tick }
fn main() {
    let ev = Event::Tick;
    match ev {
        Event::Press => println!("%TAG% press"),
        Event::Release => println!("%TAG% release"),
    } // E0004: non-exhaustive patterns: `Event::Tick` not covered
}''',
        'E0063': '''struct Config { pin: u8, period_ms: u32 }
fn main() {
    let cfg = Config { pin: 5 }; // E0063: missing field `period_ms`
    println!("{}", cfg.pin);
}''',
        'E0061': '''struct Sample(u8, u32);
fn make_sample(pin: u8) -> Sample { Sample(pin, 100) }
fn main() {
    let s = Sample(5); // E0061: tuple struct takes 2 arguments
    println!("{}", s.0);
}''',
        'E0072': '''enum Node { Leaf(u32), Branch(Node) }
fn main() { let _ = Node::Leaf(1); } // E0072: recursive type `Node` has infinite size''',
        'E0038': '''trait Cloner { fn clone_me(&self) -> Self; }
fn store(items: Vec<Box<dyn Cloner>>) { let _ = items; }
fn main() { store(Vec::new()); } // E0038: trait `Cloner` is not dyn compatible''',
        'E0046': '''trait Bus { type Error; fn write(&mut self, reg: u8); }
struct Mock;
impl Bus for Mock {
    fn write(&mut self, _reg: u8) {} // E0046: missing associated type `Error`
}
fn main() { let mut m = Mock; m.write(1); println!("%TAG%"); }''',
        'E0119': '''trait Device { fn id(&self) -> u32; }
impl Device for String { fn id(&self) -> u32 { 1 } }
impl Device for String { fn id(&self) -> u32 { 2 } } // E0119: conflicting implementations
fn main() { println!("{}", String::from("%TAG%").id()); }''',
        'E0207': '''struct Holder<T> { value: u32 }
impl<T> Holder<T> {
    fn make<U>() -> Holder<U> { Holder { value: 1 } } // E0207: `U` unconstrained
}
fn main() { let h = Holder::<()>::make::<()>(); println!("{} %TAG%", h.value); }''',
        'E0277': '''fn require_send<T: Send>(value: T) -> T { value }
fn main() {
    let shared = std::rc::Rc::new(String::from("%TAG%"));
    let _ = require_send(shared); // E0277: `Rc<String>` cannot be sent between threads
}''',
        'E0282': '''fn main() {
    let values = ["%TAG%", "b"].iter().map(|s| s.parse()).collect();
    println!("{:?}", values); // E0282: type annotations needed
}''',
        'E0308': '''fn read_flag() -> u32 { "%TAG%" }
fn main() { let v: u32 = read_flag(); println!("{}", v); } // E0308: mismatched types''',
        'E0382': '''fn main() {
    let payload = String::from("%TAG%");
    let moved = payload;
    println!("{}", payload); // E0382: borrow of moved value: `payload`
    println!("{}", moved);
}''',
        'E0425': '''fn main() {
    println!("{}", missing_bus_config); // E0425: cannot find value `missing_bus_config` in this scope
}''',
        'E0432': '''use crate::bus::missing::Pin; // E0432: unresolved import `crate::bus::missing`
fn main() { println!("%TAG%"); }''',
        'E0433': '''fn main() {
    let item = bus_driver::Frame { id: 1 }; // E0433: use of undeclared crate or module `bus_driver`
    println!("{:?}", item.id);
}''',
        'E0463': '''#![no_std]
#![no_main]
#[panic_handler]
fn panic(_: &core::panic::PanicInfo) -> ! { loop {} }
// 交叉目标缺少 core crate 时：error[E0463]: can't find crate for `core`（%TAG%）''',
        'E0499': '''fn main() {
    let mut buffer = vec![1u8, 2, 3];
    let first = &mut buffer[0];
    let second = &mut buffer[0]; // E0499: cannot borrow `buffer` as mutable more than once
    *first += 1;
    *second += 1;
    println!("{:?} %TAG%", buffer);
}''',
        'E0502': '''fn main() {
    let mut log = vec![String::from("%TAG%")];
    let first = &log[0];
    log.push(String::from("next")); // E0502: cannot borrow `log` as mutable because it is also borrowed as immutable
    println!("{}", first);
}''',
        'E0505': '''fn main() {
    let payload = String::from("%TAG%");
    let first = &payload;
    let moved = payload; // E0505: cannot move out of `payload` because it is borrowed
    println!("{} {}", first, moved);
}''',
        'E0507': '''fn main() {
    let payload = String::from("%TAG%");
    let borrowed = &payload;
    let owned = *borrowed; // E0507: cannot move out of `*borrowed` which is behind a shared reference
    println!("{}", owned);
}''',
        'E0509': '''struct Guard { tag: String }
impl Drop for Guard { fn drop(&mut self) { println!("{}", self.tag); } }
fn main() {
    let guard = Guard { tag: String::from("%TAG%") };
    let tag = guard.tag; // E0509: cannot move out of type `Guard`, which implements the `Drop` trait
    println!("{}", tag);
}''',
        'E0512': '''#[repr(C)]
struct Packet { data: Vec<u8> }
extern "C" fn consume(p: Packet) { let _ = p.data.len(); }
fn main() { let p = Packet { data: vec![1] }; consume(p); } // E0512: cannot transmute between types of different sizes''',
        'E0599': '''struct Led;
fn main() {
    let led = Led;
    led.set_high(); // E0599: no method named `set_high` found for struct `Led`
    println!("%TAG% {}", led.0);
}''',
        'E0603': '''mod gpio { struct Pin(u8); }
fn main() {
    let p = gpio::Pin(1); // E0603: struct `Pin` is private
    println!("{} %TAG%", p.0);
}''',
        'E0658': '''fn main() {
    let frame = core::arch::asm!("nop"); // 裸机 asm 仅在支持目标可用；未稳定特性会报 E0658
    println!("{:?} %TAG%", frame);
}''',
        'E0133': '''fn main() {
    let reg = 0x4000_0000u32;
    let value = *(reg as *const u32); // E0133: dereference of raw pointer is unsafe
    println!("{} %TAG%", value);
}''',
    }
    if code is None:
        tag_id = tag.split('-')[1]
        av = vals(n)['A']
        def rt(t):
            return t.replace('%TAG%', tag).replace('%ID%', tag_id).replace('%A%', str(av))
        if any(k in title for k in ['链接脚本', 'FLASH', 'RAM', '链接', '链接器']):
            txt = rt('''// 场景：TITLE
error: linking with `rust-lld` failed: exit status: 1
  = note: rust-lld: error: section '.text' will not fit in region 'FLASH'
  = note: region 'FLASH' overflowed by %A% bytes
  = help: 核对 memory.x 中 FLASH/RAM 的 ORIGIN 与 LENGTH，并检查 release 优化后的符号表（%TAG%）''').replace('TITLE', title)
            return ('text', txt)
        if 'panic_handler' in title:
            txt = rt('''// 场景：TITLE
error: linking with `rust-lld` failed: exit status: 1
  = note: rust-lld: undefined symbol: rust_begin_unwind
  = note: 缺少 #[panic_handler]，或同时定义了多个 panic_handler（%TAG%）''').replace('TITLE', title)
            return ('text', txt)
        if 'HardFault' in title:
            txt = rt('''// 场景：TITLE
异常现场：进入 HardFault_Handler，栈帧 PC=0x0800_%ID%0，CFSR=0x0000_8200
  = note: 读取 SCB->CFSR / HFSR / BFAR 与向量表偏移，检查栈指针与访问对齐（%TAG%）''').replace('TITLE', title)
            return ('text', txt)
        if 'Exec format' in title or '架构' in title:
            txt = rt('''// 场景：TITLE
$ ./target/release/app-%ID%
bash: ./target/release/app-%ID%: cannot execute binary file: Exec format error
  = note: 用 file 与 uname -m 对照产物架构与运行主机，确认 target 三元组（%TAG%）''').replace('TITLE', title)
            return ('text', txt)
        if '任务池' in title or 'spawn' in title:
            txt = rt('''// 场景：TITLE
运行观察：spawn 返回 SpawnError::Full，新任务未进入就绪队列
  = note: 静态任务池容量小于同时存活任务数，核对 #[embassy_executor::task] 数量与任务退出条件（%TAG%）''').replace('TITLE', title)
            return ('text', txt)
        if '定时器精度' in title or '时钟' in title:
            txt = rt('''// 场景：TITLE
运行观察：设定 1000 ms 周期，实测平均 %A%03 ms 且唤醒后首个节拍偏移明显
  = note: 核对时钟源频率、tick rate 与低功耗唤醒延迟，记录长稳误差后决定补偿（%TAG%）''').replace('TITLE', title)
            return ('text', txt)
        txt = rt('''// 场景：TITLE
error: 构建或运行检查未通过：目标配置与当前代码假设不一致
  = help: 保留完整命令与输出，核对目标三元组、feature 开关与依赖版本（%TAG%）''').replace('TITLE', title)
        return ('text', txt)
    snip = snippets.get(code)
    if snip is None:
        snip = '''fn main() {
    let value = "%TAG%";
    println!("{}", value); // error[%CODE%]: 请结合本节主题构造最小失败样例
}'''.replace('%CODE%', code)
    snip = snip.replace('%TAG%', tag).replace('%ID%', tag.split('-')[1])
    return ('text', '// 场景（%s）：%s\n%s\n// 诊断：%s（%s）' % (tag, title, snip, code, tag))


# ==================== 目标板片段（text 块，不参与主机编译） ====================

def target_snippet(topic, n, chapter):
    tag = 'r04-{:03d}'.format(n)
    if chapter == 'C18':
        body = '''use embassy_executor::Spawner;
use embassy_time::{Duration, Timer};

#[embassy_executor::task]
async fn bus_task_%ID%() {
    loop {
        // 异步 I2C/SPI/UART 事务：等待期间让出 CPU；驱动程序需在目标工程中实现对应 trait
        Timer::after(Duration::from_millis(100)).await;
    }
}

#[embassy_executor::main]
async fn main(spawner: Spawner) {
    let _ = spawner.spawn(bus_task_%ID%());
}'''
        return 'text', '// 目标侧片段（需 embassy 依赖，主机不编译）：%s（%s）\n%s' % (topic, tag, body.replace('%ID%', tag.split('-')[1]))
    body = '''use embedded_hal::i2c::{I2c, Operation};
// 目标侧伪代码：需在目标工程中引入 embedded-hal 依赖并接入具体 HAL 类型
fn probe_%ID%<I: I2c>(bus: &mut I, addr: u8) -> Result<(), I::Error> {
    let mut buf = [0u8; 1];
    bus.write(addr, &[0x00])?;
    bus.write_read(addr, &[0x00], &mut buf)?;
    Ok(())
}'''
    return 'text', '// 目标侧片段（需 embedded-hal 依赖，主机不编译）：%s（%s）\n%s' % (topic, tag, body.replace('%ID%', tag.split('-')[1]))


# ==================== 工具链命令 ====================

def tool_commands(topic, n, kind, chapter):
    tag = 'r04-{:03d}'.format(n)
    cmd = ['rustc --version --verbose | head -n 3', 'cargo --version']
    if any(k in topic for k in ['probe-rs', 'probe_rs', '烧录', 'attach', 'RTT']) or chapter == 'C17':
        cmd += ['rustup target list --installed', 'cargo build --release --target thumbv7m-none-eabi', 'probe-rs info --chip STM32F103C8', 'probe-rs run --chip STM32F103C8 target/thumbv7m-none-eabi/release/app']
    elif any(k in topic for k in ['embedded-hal', 'embedded-can', 'embassy', 'defmt', 'heapless', 'cortex-m', 'embedded-io', 'embedded-hal-async']):
        cmd += ['cargo tree -e features | grep -E "embedded|embassy|defmt|heapless" | head -n 20', 'cargo check --target thumbv7m-none-eabi --no-default-features']
    elif any(k in topic for k in ['cargo nextest', 'nextest']):
        cmd += ['cargo nextest run --no-fail-fast', 'cargo nextest list']
    elif any(k in topic for k in ['llvm-cov', '覆盖率']):
        cmd += ['cargo llvm-cov --summary-only', 'cargo llvm-cov report --lcov --output-path lcov.info']
    elif any(k in topic for k in ['deny', '许可证', 'advisory', 'audit', 'semver']):
        cmd += ['cargo deny check licenses bans advisories', 'cargo audit']
    elif any(k in topic for k in ['expand', '宏展开']):
        cmd += ['cargo expand --lib | head -n 40']
    elif any(k in topic for k in ['metadata']):
        cmd += ['cargo metadata --format-version 1 > metadata-%s.json' % tag, 'cargo tree --duplicates']
    elif any(k in topic for k in ['tree', 'feature', 'feature 矩阵', '特性']):
        cmd += ['cargo tree -e features | head -n 20', 'cargo check --no-default-features', 'cargo check --all-features']
    elif any(k in topic for k in ['Docker', '容器', 'musl', '交叉', 'target', 'qemu', 'vendor', 'CI', 'Actions', 'GitLab']):
        cmd += ['rustup target add thumbv7m-none-eabi', 'cargo build --release --target thumbv7m-none-eabi', 'cargo metadata --format-version 1 --no-deps | head -c 200']
    elif any(k in topic for k in ['rust-toolchain', 'rustup', 'MSRV', 'edition', 'rustc', 'explain', 'lint', 'Cargo.lock', '镜像']):
        cmd += ['rustup show', 'rustup toolchain list', 'rustup component list --installed', 'rustc --print target-list | grep thumbv7m']
    elif any(k in topic for k in ['bench', '基准']):
        cmd += ['cargo bench -- --sample-size 50']
    elif any(k in topic for k in ['size', 'nm', 'objdump', '体积']):
        cmd += ['cargo size --release --target thumbv7m-none-eabi -- -A', 'nm -S --size-sort target/thumbv7m-none-eabi/release/app | tail -n 10']
    elif any(k in topic for k in ['doc', '文档']):
        cmd += ['cargo doc --no-deps', 'cargo test --doc']
    elif any(k in topic for k in ['clippy', 'fmt', 'lint']):
        cmd += ['cargo fmt --all -- --check', 'cargo clippy --all-targets -- -D warnings']
    else:
        cmd += ['cargo check --all-targets', 'cargo test --all-targets']
    head = '# 核验命令（%s · %s · edition 2024 / rustc 1.85）' % (tag, topic)
    return head + '\n' + '\n'.join(cmd)
