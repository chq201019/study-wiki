# 第 24 轮校验线 V：逐页事实核对报告

四页全部是第 23 轮新建/扩写、首次过 V 的页面。只改有证据的错误；每条 claim 的结论、原文与 URL 在三个明细文件里：

- `_ops/rounds/round-024-verify-chrono.md`（62 条，cppreference / GCC / Google Benchmark / POSIX）
- `_ops/rounds/round-024-verify-tt-crtp.md`（type-traits 33 条 + templates-04 25 条）
- `_ops/rounds/round-024-verify-emc.md`（72 条，TI/ST 六份原文 PDF）

## 汇总

| 页面 | 核对断言 | 正确 | 已改正 | 无法核实→降级 | 改后行数 |
| --- | --- | --- | --- | --- | --- |
| docs/software/cpp/chrono.mdx | 62 | 50 | 9 | 3 | 294 → 298 |
| docs/software/cpp/type-traits-in-practice.mdx | 33 | 27 | 6 | 0 | 317 → 321 |
| docs/software/cpp/templates-04.mdx | 25 | 19 | 4 | 2 | 336 → 337 |
| docs/hardware/emc-testing/01-precompliance.mdx | 72 | 66 | 6 | 0 | 315 → 315 |
| **合计** | **192** | **162** | **25** | **5** | — |

`## 参考资料` 四页均补齐可访问来源：本轮整轮 32 个去重 URL 全部 200，其中新增 3 条（POSIX.1-2024 `localtime`、man7 `localtime(3)`；chrono 页原有 cppreference/GCC 链接未动）。

## 一、已改正（25 条，都指到文档 + 章节/表号）

### chrono（9）

1. **L43–L49 类型别名的 `Rep` 全写成「至少 64 位」是错的**。cppreference `std::chrono::duration` 的 Helper types 表逐行是 `/* int64 */`、`/* int55 */`、`/* int45 */`、`/* int35 */`、`/* int29 */`、`/* int23 */`、days `/* int25 */`，并写明「at least XX bits」。改为逐行标位宽，并补两句：标准只给下限（libc++ 的 `minutes`/`hours`/`days` rep 只有 4 字节）；这些位宽保证 `hours` 及以下至少覆盖 ±292 年、`days` 以上至少 ±40000 年（同页 Note）。证据：https://en.cppreference.com/w/cpp/chrono/duration
2. **L23「混用会在编译期被拦住」不成立**。`seconds(1) + milliseconds(500)` 合法，结果按公共单位；被拦的是收窄方向的隐式换算。改为「收窄方向的隐式换算被拦」并说明相加/比较会自动换算。证据：cppreference `duration_cast` Notes（"Casting between integer durations where the source period is exactly divisible … can be performed with ordinary casts or implicitly"）。
3. **L84「`Rep` 是浮点时…可以自由换算」方向写反**。构造函数参与条件看**目标** rep：`duration<double, milli> ms = seconds(1);` 合法，`seconds s = duration<double>(1.5);` 编译不过（本机 clang++ 23.1.1 实测）。改为「目标是浮点 rep 才自由，源是浮点、目标是整数更严」。证据：https://en.cppreference.com/w/cpp/chrono/duration
4. **L91「有些平台的 duration 用 32 位存毫秒」无依据**。标准保证 `milliseconds` 的 rep 至少 45 位，32 位只出现在自定义 `duration<int32_t, milli>`。改为「标准别名不会翻车，会溢出的是自定义窄 rep 或从 int32 毫秒接口转来的值」。
5. **L205 把 Clock 与 TrivialClock 混成一句**。改为两层：`Clock` 要求 rep/period/duration/time_point/is_steady/now()；`TrivialClock` 另要求 rep/duration/time_point 满足 NumericType、EqualityComparable、LessThanComparable、Swappable 且 `now()` 不抛异常。证据：cppreference `Clock` / `TrivialClock` 命名要求。
6. **L298 localtime_r「要额外链接 libpthread 之外的运行时支持」无依据**。man7 只给 `<time.h>` 与 `-lc`。改为可查证的三点：`localtime_r` 是 POSIX 的 `[CX]` 扩展、ISO C 只有 C11 Annex K 的 `localtime_s`（签名不同）、Windows 的 `localtime_s` 参数顺序又不同；并补「POSIX 要求 `localtime()` 像调过 `tzset()`，`localtime_r()` 没有这个要求」。证据：POSIX.1-2024 `localtime` 页；man7 `localtime(3)` VERSIONS。
7. **L363「向上取整到秒的语义通常想要 -2」自相矛盾**。`ceil(-1.5s) = -1`（向正无穷），想要 -2 的是 `floor`；而且与同页 L81 表 `ceil(-1400 ms) = -1` 冲突。改为写清 ceil/floor 在负数上的方向。
8. **L363「一律显式写 ceil」只对非负值成立**。按绝对值进位要写 `d >= 0s ? ceil<seconds>(d) : floor<seconds>(d)`。证据：cppreference `duration/ceil`（"smallest duration … greater or equal"）与 `duration/floor`（"greatest … less or equal"）；本机实测 `floor(-1500ms) = -2`。
9. **L270「chrono 格式化支持得比 std::format 本身晚」对 libstdc++ 不成立**。GCC 状态表里 `<format>` 本体（P0645R10）与 chrono 集成（P1361R2）都是 13.1。改为「两件事独立，用前查状态表」。证据：https://gcc.gnu.org/onlinedocs/libstdc++/manual/status.html

### type-traits（6）

10. **L88 `decay` 的算法写成「最后去掉 cv」**。按 cppreference `std::decay` 的三条分支：数组 `U[N]` → `U*`（**元素 cv 保留**，`decay_t<const int[3]>` 是 `const int*`）、函数 → 函数指针、其余才 `remove_cv_t<remove_reference_t<T>>`。本机 clang++ 实测两条断言成立。
11. **L130「真去调用就链接错误」过于绝对**。标准口径是 odr-use 未定义函数即 ill-formed；libc++ 用静态断言在编译期就报。改为「常见是链接错误，也可能更早（libc++ 编译期断言）」。
12. **L284「MCU 上用它没有兼容性风险」被原文反驳**。cppreference Freestanding 页 Notes：libc++ 与 MSVC STL 不支持 freestanding、libstdc++ 13 之前有实现与构建问题。保留「`<type_traits>` 标 All、自 C++11」，把结论改为「先拿目标工具链编一遍」。
13. **L303 填充位置说反**。`struct { uint8_t header; uint16_t len; ... }` 的 1 字节填充在 `header` 与 `len` **之间**（`offsetof(len)==2`），不是 `len` 之后；`sizeof==36` 数值本身对。本机实测 `offsetof` 与 `sizeof` 两条断言。
14. **L380 坑表把「enable_if 写返回类型」当错误**。返回类型里的 enable_if 合法且常见，真正的问题是不依赖模板参数（条件为假即硬错误）。改为「条件不依赖模板参数 → 硬错误，不是 SFINAE」。
15. **L390 `decltype(x)` 的解释不准**。`decltype(名字)` 给变量**声明时的类型**（`int x` 就是 `int`，声明成引用才带引用）；加括号 `decltype((x))` 才无条件给左值引用。改为按 [dcl.type.decltype] 的两种情形解释，并说明真正来源是 `auto&&` / `auto` 推出来的引用形参。证据：cppreference `decltype`；本机实测 `decltype(g)=int`、`decltype(ref)=int&`、`decltype((g))=int&`。

### templates-04（4）

16. **L25「虚函数调用编译器无法内联」绝对化**。编译器能证明动态类型时会去虚化，之后仍可内联。改为「通常无法内联；去虚化时例外」。
17. **L108「在 Derived 定义内部实例化基类成员就编不过」错误**。构造函数体、默认实参、`noexcept` 说明符属于 complete-class context，那里 `Derived` 已完整、能编过；只有类作用域里（如拿 `Derived` 做静态成员初始化器）才报 incomplete。改为区分两种场合。
18. **L109「这是逻辑错误」定性不准**。构造/析构期间调用 CRTP 接口读到未初始化或已销毁的对象，是**未定义行为**；与同页坑表「未定义行为」统一。
19. **L379–L384 验证段无法编译**。原注释「只补一个不成员初始化的最小版本」是笔误（代码有 `double r_ = 1.0;`），且 `class Circle` 与上文 L47 重定义、单独编译又缺 `Shape`。改为新类 `Widget`，并注明「接在第一段示例后编」。

### EMC 预兼容（6）

20. **L408 坑表换算方向写反**。「3 m 读数加 10.5 dB 再比」应为「**减** 10.5 dB（或把 10 m 限值加 10.5 dB）」；方向反了差 21 dB（45.8 应折成 35.34 再比 30，余量 −5.34）。证据：TI SLYY208 只对**限值**加 10.5 dB（p.24 Note）。
21. **L75 表号指错章**。30 MHz～1 GHz 的 CISPR 22/32 限值表是 SLYY208 **第 4 章 Table 2**，不是第 1 章；同章 Table 1 是 FCC 15.109 表（30～88/88～216/216～960 MHz），数值不同。已在正文点明别抄错表。
22. **L53 同一张表又写「第 1 章、Table 2」**，与 L84 的「第 4 章 Table 4」自相矛盾，统一到第 4 章。
23. **L137 CM/DM 分离器图号指错章**。分离器是 SLYY208 **第 2 章图 5**（p.15）；第 1 章的图 5 是 CISPR 25 传导布置图（p.9）。
24. **L90 长电缆引错章**。「长电缆就是天线」在 TI SDAA168 **第 5 章**（p.7 Radiated Emissions Testing Guidelines），第 3 章讲的是 CM/DM 电流环。
25. **L216 IEC 61000-6-3 适用环境写窄**。6-3 是 residential, commercial and light-industrial 三类环境，只写「轻工业环境」会让住宅产品误判不适用（而住宅恰好是限值最严的一类）。另把 L218 的 UNECE R10 出处从「第 1 章」改为第 4 章（SLYY208 的「UNECE regulation 10 and CISPR 25」在 p.27），表述改为「UNECE 法规，欧盟停用汽车 EMC 指令后由它承担合规依据」。

## 二、无法核实 → 已降级表述（5 条）

1. chrono L167「中位数/最小值」：统计量选择是工程取舍，规范未规定。已标注「这是工程取舍而不是标准规定」，并要求把用的统计量写进结论。
2. chrono L221「32 位读在 Cortex-M 上是单条指令，不会撕裂」：硬件级断言，cppreference/GCC/Benchmark 都不涉及。已改为「**前提**：目标架构保证对齐的 32 位读是单次访问」。
3. chrono L233 六种时间源精度表：属经验值。表前已注明「工程经验值，不是规范数字」。
4. templates-04 L24 vptr 4/8 字节：标准不规定对象布局。已加「常见 ABI（Itanium C++ ABI、MSVC）上」。
5. templates-04 L26 「每类一张 vtable、每虚函数一个指针、外加 RTTI 指针」：同为 ABI 细节。已加「常见 ABI 上」。

## 三、核对后未改的关键值（抽查证据）

- chrono：`duration_cast` 截断、`-1400 ms` 四函数取整表（1/−1、1/−2、1/−1、2/−1）、`2^31 ms = 24.8 天`、`2^32 ms = 49.7 天`、`ceil<seconds>(1400ms)=2`、`ratio_divide<milli,micro>::num=1000`、steady/system/high_resolution 三段原文、libstdc++ 别名注释原话、freestanding 表（无 `<chrono>`、`<ratio>` C++23、`<type_traits>` C++11 All）、GCC Note 2（日历 11.1 / 时区 13.1 / parse 14.1）、P1361R2 13.1、`DoNotOptimize` 原文。
- type-traits / templates-04：`_v` C++17、`_t` C++14、`remove_cvref` C++20、`void_t` C++17、`declval` 返回 `add_rvalue_reference_t<T>`、`is_detected` 只在 LFTS、`requires` 四种要求、`if constexpr` 丢弃语句与 CWG 2518、`-ftemplate-backtrace-limit` 默认 10、`conjunction` 短路、`sizeof(dma_frame)==34`、`-ftemplate-depth` 默认 900 / C++03 17 / C++11 1024、一元折叠空包、`extern template` 成对。
- EMC：两张限值表逐格与 SLYY208 Table 2 / Table 4 一致（50.5/40.5/40/30、57.5/47.5/47/37；1–3 GHz 56/76/50/70、3–6 GHz 60/80/54/74）；10.5 dB = 20log10(10/3)=10.46；LISN 50 µH（CISPR 16-1-2 / ANSI C63.4，对应约 50 m 配电线路）、CISPR 25 的 5 µH、0.1 µF / 1 kΩ / 50 Ω；ESD 150 pF / 330 Ω / 50 MΩ / 0.7～1.0 ns / 30 ns 与 60 ns；EFT 5/50 ns、5 kHz、15 ms/300 ms、75 个、≥1 min、10 cm；浪涌 1.2/50 µs 与 8/20 µs、2 Ω、0/10/40/500 Ω → 2/12/42/502 Ω；抗扰五项等级与频段（SLAAET8A Table 2-1）、CISPR 25 的 1/3/10 m（Table 2-2）；AN3353 的接触优先、8 kV/15 kV、HCP 1.6×0.8 m、2×470 kΩ、每极性 10 次。
- **特意复核了「TI 原文把台面高度印成 0.8 cm」这句**：SLYY208 p.25 §4 原文逐字为 "on a nonconductive turntable **0.8 cm** above the reference ground plane"，全文无第二处 0.8，页面那条括号注是**对的**，属「页面纠正原始资料」且纠对了，保留不动。
- 两个 Python 脚本按原文逐字复跑：10.46 dB、四行余量（−5.3/−2.7/−0.5/+7.3 与 need 11.3/8.7/6.5/0）、CM/DM（58.9/51.6、54.5/49.8）全部一致。

## 四、本机实测（全部 exit 0）

- `node _ops/pipeline.mjs gate --round <本轮 4 个 V 任务的临时 round> --strict` → **4 页，错误 0，告警 0**（临时 round 在 `%TEMP%`，未入库；整轮 round-024 里 E1/E2 的任务由各自分支负责）。
- `sources --round` → 4 页 **32 个 URL 全部 200，失败 0/32**。
- 六项固定检查：`check_sidebar.js`「sidebars.ts OK」；`check_docid.py` 739 文件 id 一致；`check_jsx_safe.py` 20 文件 0 处；`check_links.py` 全部有效；`check_mdx_all.py` 739 文件 0 问题；`check_frontmatter.py` 739 文件 0 问题。
- `npm run build` → 见提交说明（本 worktree 借用主工作区 `node_modules` 的 junction，构建后已删除）。
- 编译期验证（clang++ 23.1.1 / libc++）：`decay_t<const int[3]> == const int*`、`sizeof(dma_frame)==36`、`offsetof(len)==2`、`decltype(g)==int`、`decltype(ref)==int&`、`decltype((g))==int&`、`floor<seconds>(-1500ms)==-2` 等断言全部通过；据此改掉 type-traits L88 与 L303 两处描述。

## 五、给复核与发布步骤

1. 只改 4 个 docs 页 + 新增 3 个明细证据文件 + 本文件；**未碰 `sidebars.ts`**、未新增/删除页面（docs 仍 739）、未改 E1/E2/Q 的页面与任务。
2. 行数 298 / 321 / 337 / 315，均不低于改动前（294 / 317 / 336 / 315）。
3. 本轮新增外链 3 条：POSIX.1-2024 `localtime`、man7 `localtime(3)`（chrono 页）；其余为原有链接。整轮去重 32 个 URL 全部 200。
4. EMC 页只改文字与出处，未动任何限值数字与脚本；脚本输出与正文一致，发布抽检可直接用 96 MHz 那组余量做关键词。
5. 构建页数基线：本分支 docs 739（E2 三页尚未合入），整轮合并后为 742。
