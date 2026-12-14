# 第 24 轮校验线 V 核查：docs/software/cpp/chrono.mdx（395 行）

只做查证与记录，未改动 `docs/` 任何文件、未改动 round 文件、未跑 build / git。

**取证方式**

- cppreference 引文一律取自 `?action=raw` 的 wikitext 原文（2026-12-14 取），避免导航栏截断；GCC 手册状态页用原文 HTML 逐行复核；Google Benchmark 用 `docs/user_guide.md` 原文。
- 本机编译器实测：`clang++ 23.1.1`（target `x86_64-w64-mingw32`，llvm-mingw UCRT，标准库为 **libc++**，`_LIBCPP_VERSION=230101`）。PATH 上的 `g++`/`gcc` 也是 llvm-mingw 对 clang 的包装，**本机没有 GNU libstdc++**，所以 libstdc++ 侧结论用 gcc-mirror 的 `libstdc++-v3/include/bits/chrono.h`（master）与 cppreference 的引文对照，不凭记忆。
- 实测只运行 `clang++ -fsyntax-only` / 小段可执行程序，不触碰仓库。

## 逐条核对

| 序号 | 页面行号 | claim 摘要 | 结论 | 证据原文与 URL |
| --- | --- | --- | --- | --- |
| 1 | L18 | `duration_cast` 转毫秒会把亚毫秒耗时显示成 0 | 正确 | 本机实测 `duration_cast<milliseconds>(microseconds(500)).count() == 0`；截断规则见 #9 |
| 2 | L19 | 用 `system_clock` 测耗时，NTP 校时那一秒可能算出负数 | 正确 | cppreference `system_clock`: "It may not be monotonic: on most systems, the system time can be adjusted at any moment."；Notes 补充 "due to NTP synchronization or the user changing the system's clock"。https://en.cppreference.com/w/cpp/chrono/system_clock |
| 3 | L23 | 「`seconds` 和 `milliseconds` 是不同的类型，混用会在编译期被拦住」 | 已改正 | 不同单位**可以**混合运算：本机实测 `seconds(1) + milliseconds(500)` 合法，`decltype` 为 `milliseconds`；cppreference `duration_cast` Notes: "Casting between integer durations where the source period is exactly divisible by the target period (e.g. hours to minutes) … can be performed with ordinary casts or implicitly via duration constructors"。且本页 L323 自己的 `static_assert(seconds(1) == milliseconds(1000))` 就是混用比较。→ 应改为「**收窄方向**的隐式换算被拦住；变细或不同单位相加会按公共单位自动计算，不会退化成裸整数」。https://en.cppreference.com/w/cpp/chrono/duration/duration_cast |
| 4 | L39 | `duration` 签名 `template<class Rep, class Period = ratio<1>> class duration` | 正确 | cppreference `duration` 声明原文：`template<class Rep, class Period = std::ratio<1>> class duration;`。https://en.cppreference.com/w/cpp/chrono/duration |
| 5 | L43–L49 | 七个类型别名的 `Rep` 都是「至少 64 位有符号整数」 | 已改正 | 原文："A type `/* intXX */` used in the table below means a signed integer type of **at least XX bits**."；表逐行：`nanoseconds` = `duration</* int64 */, std::nano>`、`microseconds` = `/* int55 */`、`milliseconds` = `/* int45 */`、`seconds` = `/* int35 */`、`minutes` = `/* int29 */, std::ratio<60>`、`hours` = `/* int23 */, std::ratio<3600>`、`days`（C++20）= `/* int25 */, std::ratio<86400>`。本机 libc++ 23 实测更直接：`sizeof(minutes::rep)==4`、`sizeof(hours::rep)==4`（`long`）、`sizeof(days::rep)==4`（`int`）。→ 必须逐个别名写位数，「同上」的写法是错的。https://en.cppreference.com/w/cpp/chrono/duration |
| 6 | L43–L49 | Period 列 `nano`/`micro`/`milli`/`ratio<1>`/`ratio<60>`/`ratio<3600>`/`ratio<86400>` | 正确 | 同 #5 的表；`hours`、`minutes`、`days` 的 ratio 与原文一致。https://en.cppreference.com/w/cpp/chrono/duration |
| 7 | L49 | `days` 是 C++20 起 | 正确 | 表中 `{{mark since c++20}}` 标注在 `days`/`weeks`/`months`/`years` 行。https://en.cppreference.com/w/cpp/chrono/duration |
| 8 | L51 | `count()` 返回 `Rep`，不返回 `double` | 正确 | cppreference `duration::count`: `constexpr rep count() const;`，"Returns the number of ticks for this duration."。https://en.cppreference.com/w/cpp/chrono/duration/count |
| 9 | L63 | `duration_cast` 整数结果按 `static_cast` 截断、不四舍五入（Notes） | 正确 | Notes 原文："Otherwise, casting to an integer duration is subject to truncation as with any `static_cast` to an integer type."；本机 `dc(-1400ms)=-1`、`dc(-1500ms)=-1`、`dc(1500ms)=1`。https://en.cppreference.com/w/cpp/chrono/duration/duration_cast |
| 10 | L65–L70 | 要小数就换浮点 `duration`（`duration<double, milli>`） | 正确 | `duration_cast` Notes："or between floating-point durations can be performed with ordinary casts or implicitly via duration constructors, no `duration_cast` is needed."；本机 `duration<double, std::milli> ms = end - start;` 编译通过并输出小数。https://en.cppreference.com/w/cpp/chrono/duration/duration_cast |
| 11 | L74 | `floor`/`ceil`/`round` 是 C++17 起 | 正确 | 三页声明均为 `{{ddcl|since=c++17|header=chrono|…}}`。https://en.cppreference.com/w/cpp/chrono/duration/floor |
| 12 | L76–L81 | 四函数 ×(+1400/−1400 ms) 的取整表 | 正确 | 本机实测（clang++ 23.1.1/libc++）：`dc=(1,-1)`、`floor=(1,-2)`、`round=(1,-1)`、`ceil=(2,-1)`，与表四行完全一致。方向依据：floor "greatest duration t … less or equal to d"、ceil "smallest … greater or equal to d"、round "closest to d … 两个时取偶"。https://en.cppreference.com/w/cpp/chrono/duration/floor |
| 13 | L84 | 「`Rep` 是浮点时不受这条限制，可以自由换算」 | 已改正 | 参与条件看的是**目标** `rep`：构造函数 #4 要求「`treat_as_floating_point<Rep>::value` 为 true」或「`ratio_divide<Period2, Period>::den == 1` 且 `treat_as_floating_point<Rep2>::value` 为 false」；脚注："a duration with an integer tick count cannot be constructed from a floating-point value, but a duration with a floating-point tick count can be constructed from an integer value."。本机实测 `seconds s = duration<double>(1.5);` 报 "no viable conversion from 'duration<double>' to 'duration<long long>'"；而 `duration<double, std::milli> ms = seconds(1);` 通过。→ 必须限定方向：**目标是浮点 Rep** 才自由。https://en.cppreference.com/w/cpp/chrono/duration/duration |
| 14 | L84 | `seconds` 能隐式转 `milliseconds`（变细不丢精度） | 正确 | 同上构造函数的 `den == 1` 分支；`duration_cast` Notes 举的正是 "hours to minutes"。https://en.cppreference.com/w/cpp/chrono/duration/duration |
| 15 | L86 | cppreference 示例把三类换算写在注释里 | 正确 | duration 页示例注释原文三处："integer scale conversion with no precision loss: no cast"、"integer scale conversion with precision loss: requires a cast"、"floating-point scale conversion: no cast"。https://en.cppreference.com/w/cpp/chrono/duration |
| 16 | L91 | 「有些平台的 `duration` 用 32 位有符号整数存毫秒」 | 已改正 | 标准别名不可能 32 位：`milliseconds` 的 Rep 是「at least 45 bits」（cppreference 表 `/* int45 */`）。32 位只出现在**自定义** `duration<std::int32_t, std::milli>`。→ 应改为「标准只保证 `milliseconds` 的 Rep ≥45 位；自己写 `int32_t` rep 时上限才是 ±24.8 天」。https://en.cppreference.com/w/cpp/chrono/duration |
| 17 | L91、L95 | `2^31` 毫秒 ≈ 24.8 天 | 正确 | 本机打印 `2147483647 / 86400000 = 24.855135` 天（`duration<int32_t, milli>::max()` 略小于 2^31 ms，量级表述成立）。 |
| 18 | L98 | 用 `duration::max()` 与最长运行时间比较 | 正确 | `duration` 成员函数含 `zero()`/`min()`/`max()`（cppreference duration 成员表）。https://en.cppreference.com/w/cpp/chrono/duration |
| 19 | L102 | `time_point` 只存一个 `Duration`，用 `time_since_epoch()` 取出 | 正确 | "It is implemented as if it stores a value of type `Duration` indicating the time interval from the start of the `Clock`'s epoch."。https://en.cppreference.com/w/cpp/chrono/time_point |
| 20 | L105 | 不同 clock 的 `time_point` 不能直接相减 | 正确 | 本机实测 `system_clock::now() - steady_clock::now()` 报 "invalid operands to binary expression ('time_point<system_clock>' and 'time_point<steady_clock,…>')"；`time_point` 的 `operator-` 两侧要求同一个 `Clock`。https://en.cppreference.com/w/cpp/chrono/time_point |
| 21 | L105 | `clock_cast` 是 C++20 提供 | 正确 | `clock_cast` 声明 `{{ddcl|header = chrono|since=c++20|…}}`。https://en.cppreference.com/w/cpp/chrono/clock_cast |
| 22 | L110–L114 | 三个标准时钟的单调性与用途表 | 正确 | steady_clock "monotonic clock … cannot decrease"；system_clock "may not be monotonic"；high_resolution_clock "may be an alias of system_clock or steady_clock, or a third, independent clock"。https://en.cppreference.com/w/cpp/chrono/steady_clock |
| 23 | L116 | `steady_clock`：单调度恒定、与墙上时钟无关、「最适合测量间隔」、`is_steady` 恒 true | 正确 | 原句："Class std::chrono::steady_clock represents a monotonic clock. The time points of this clock cannot decrease as physical time moves forward and the time between ticks of this clock is constant. This clock is not related to wall clock time (for example, it can be time since last reboot), and is most suitable for measuring intervals."；`is_steady`："steady clock flag, always `true`"。https://en.cppreference.com/w/cpp/chrono/steady_clock |
| 24 | L118 | `system_clock` 可能不单调；C++20 起明确表示 Unix Time | 正确 | "It may not be monotonic: on most systems, the system time can be adjusted at any moment."；C++20 分支："system_clock measures Unix Time (i.e., time since 00:00:00 Coordinated Universal Time (UTC), Thursday, 1 January 1970, not counting leap seconds)."。https://en.cppreference.com/w/cpp/chrono/system_clock |
| 25 | L121 | 标准允许它是 system/steady/独立时钟；libstdc++ 别名到 `system_clock`（注释原话）；MSVC 用 steady；libc++ 视是否有单调时钟 | 正确 | cppreference 注："as of 2023, libstdc++ has it aliased to system_clock "until higher-than-nanosecond definitions become feasible", MSVC has it as steady_clock, and libc++ uses steady_clock when the C++ standard library implementation supports a monotonic clock and system_clock otherwise"。libstdc++ 源码 `bits/chrono.h` L1313–1315："This is the clock "with the shortest tick period." Alias to std::system_clock until higher-than-nanosecond definitions become feasible."，L1318 `using high_resolution_clock = system_clock;`。https://en.cppreference.com/w/cpp/chrono/high_resolution_clock ；https://raw.githubusercontent.com/gcc-mirror/gcc/master/libstdc%2B%2B-v3/include/bits/chrono.h |
| 26 | L123 | 在 libstdc++ 上用 `high_resolution_clock` 测耗时同样会被校时坑 | 正确 | 由 #25 推出（libstdc++ 的别名是 `system_clock`，而 system_clock 可被调整）。 |
| 27 | L136–L148 | `bench()` 模板（中位数、浮点 micro） | 正确 | 本机 `clang++ -std=c++20 -O2` 编译并运行通过（一次运行输出 0.400000 us）。 |
| 28 | L152 | Google Benchmark 文档对 `DoNotOptimize` 的说法 | 正确 | user_guide 原文："To prevent a value or expression from being optimized away by the compiler the `benchmark::DoNotOptimize(...)` and `benchmark::ClobberMemory()` functions can be used."。https://github.com/google/benchmark/blob/main/docs/user_guide.md |
| 29 | L157–L161 | GCC/Clang 内联汇编假使用 `asm volatile("" : : "r,m"(value) : "memory")` | 正确 | 本机 `clang++ -std=c++20 -O2` 编译通过；`r,m` 是 GCC 的备选约束（register 或 memory 二选一）。页面本身也限定「GCC/Clang」，MSVC 无 `asm`。 |
| 30 | L163 | 它只能保证值被「用过」，不能阻止逻辑整体移出计时区间 | 正确 | user_guide："Note that `DoNotOptimize(<expr>)` does not prevent optimizations on `<expr>` in any way."；另 "For GNU based compilers it acts as read/write barrier for global memory."。https://github.com/google/benchmark/blob/main/docs/user_guide.md |
| 31 | L167 | 中位数抗调度、最小值接近纯计算、别用平均值 | 无法核实 | 方法学取舍，规范与手册都没有规定该用哪个；Google Benchmark 只说明可报告 "the mean, median, standard deviation and coefficient of variation"。建议保留但标注「经验做法」，不要写成唯一正确。https://github.com/google/benchmark/blob/main/docs/user_guide.md |
| 32 | L190 | 先算 deadline 再比；`timeout_ms` 为 0 时一次都不进循环 | 正确 | 算术/逻辑：`deadline = now() + 0ms`，`while (now() < deadline)` 严格小于，后续 `now()` 不会小于它。 |
| 33 | L194 | `sleep_for` 实际可能更长，不保证精确 | 正确 | "Blocks the execution of the current thread for at least the specified sleep_duration. This function may block for longer than sleep_duration due to scheduling or resource contention delays."。https://en.cppreference.com/w/cpp/thread/sleep_for |
| 34 | L196 | 周期执行用 `deadline += period`，不要 `now() + period` | 正确 | 算术推理：绝对 deadline 累加不把每次循环体的耗时代入下一次，误差不累积；与本页 L172 的 deadline 模型一致。 |
| 35 | L197 | `wait_until(lock, deadline)` 会被虚假唤醒，要配合谓词 | 正确 | "It may also be unblocked spuriously."；"pred can be optionally provided to detect spurious wakeup."。https://en.cppreference.com/w/cpp/thread/condition_variable/wait_until |
| 36 | L200 | `<thread>` 是宿主环境（hosted）的头文件 | 正确 | freestanding 必备头表里没有 `<thread>`（"This set includes at least the headers in the following table."）。https://en.cppreference.com/w/cpp/freestanding |
| 37 | L205 | 标准对 clock 的要求（TrivialClock）是：提供 rep/period/duration/time_point/is_steady，且 `now()` 不抛异常 | 已改正 | 五个成员其实是 **Clock** 命名要求表的内容（rep、period、duration、time_point、is_steady、now()）；TrivialClock 在此之上要求："The types `TC::rep`, `TC::duration`, and `TC::time_point` satisfy the requirements of EqualityComparable, LessThanComparable, Swappable, and NumericType. The function `TC::now()` does not throw exceptions."。→ 建议补「满足 Clock 的成员要求；且 rep/duration/time_point 还要满足 NumericType、EqualityComparable、LessThanComparable、Swappable」。https://en.cppreference.com/w/cpp/named_req/TrivialClock ；https://en.cppreference.com/w/cpp/named_req/Clock |
| 38 | L221 | 「32 位读在 Cortex-M 上是单条指令，不会撕裂」 | 无法核实 | cppreference / GCC / Google Benchmark 都不涉及；这是硬件级断言。建议改成「对齐的 32 位访问在单核 Cortex-M 上是单次总线访问（见 ARMv7-M ARM 的单拷贝原子性），但 `volatile` 不保证跨核/编译器重排」，或直接引 ARM ARM 章节，否则删掉「不会撕裂」。 |
| 39 | L228 | `2^32` 毫秒 ≈ 49.7 天 | 正确 | 本机打印 `4294967296 / 86400000 = 49.710270` 天。 |
| 40 | L233–L240 | 六种时间源的精度/掉电行为表 | 无法核实 | 工程经验值（ppm、tick 粒度、PPS 精度），没有权威手册逐项对应。建议表头注明「经验值，具体看器件手册与网络条件」，保留内容但不当作规范结论。 |
| 41 | L243 | freestanding 头文件清单里没有 `<chrono>` | 正确 | 该表即 "Headers required for a freestanding implementation"，全表无 `<chrono>` 行。旁证：libstdc++ `bits/chrono.h` L1301–1306 `#if _GLIBCXX_HOSTED … static time_point now() noexcept; #else static time_point now() = delete;`——裸机上连 `steady_clock::now()` 都被 delete。https://en.cppreference.com/w/cpp/freestanding |
| 42 | L243 | `<ratio>` 是 C++23 起才进这张表 | 正确 | 表行原文：`ratio` `{{mark since c++23}}`，Freestanding 列 "All"。https://en.cppreference.com/w/cpp/freestanding |
| 43 | L243 | `<type_traits>` 自 C++11 起全量提供 | 正确 | 表行原文：`type_traits` `{{mark since c++11}}`，Freestanding 列 "All"。https://en.cppreference.com/w/cpp/freestanding |
| 44 | L259 | `ymd.ok()` 会检查日期是否真实存在 | 正确 | cppreference `year_month_day` 示例："ymd += std::chrono::months{1}; // bad date: June has only 30 days … assert(not ymd.ok()); assert(ymd == std::chrono::June/31/2021);"。https://en.cppreference.com/w/cpp/chrono/year_month_day/operator_arith |
| 45 | L264 | C++20 日历在 libstdc++ 上自 GCC 11.1 起（Note 2） | 正确 | GCC 手册状态页 Note 2 原文："The C++20 calendar types are supported since 11.1, time zones and UTC are supported since 13.1, and `chrono::parse` is supported since 14.1."。https://gcc.gnu.org/onlinedocs/libstdc++/manual/status.html |
| 46 | L264 | `std::mktime` 的入参是本地时间 | 正确 | man7 ctime(3)："The mktime() function converts a broken-down time structure, expressed as local time, to calendar time representation."。https://man7.org/linux/man-pages/man3/localtime.3.html |
| 47 | L268 | 「`std::format` 支持 chrono 类型，但支持得比 `std::format` 本身晚」 | 已改正 | GCC 状态表同一版本：`<format>` 本体（P0645R10）13.1，chrono 集成（P1361R2）13.1 → 至少对 libstdc++ 不成立。→ 删掉「但支持得比 `std::format` 本身晚」，改为「各实现到位时间不一，用之前查编译器状态表（libstdc++ 两者都在 13.1）」。https://gcc.gnu.org/onlinedocs/libstdc++/manual/status.html |
| 48 | L275–L278 | `std::format("{:%Y-%m-%d %H:%M:%S}", now)` 可用 | 正确 | 本机 clang++ 23.1.1/libc++ 编译运行，输出 `2026-12-14 02:20:46.220768`。 |
| 49 | L283–L286 | 四行版本表：日历 11.1、时区 13.1、chrono+format 13.1、`chrono::parse` 14.1 | 正确 | 状态表行："Time, dates, calendars, time zones | Extending chrono to Calendars and Time Zones | P0355R7 | 14.1 (see Note 2)"、"Integration of chrono with text formatting | P1361R2 | 13.1"；再配合 Note 2（见 #45）拆出 11.1/13.1/14.1。https://gcc.gnu.org/onlinedocs/libstdc++/manual/status.html |
| 50 | L293 | POSIX 用 `localtime_r`；Windows 用 `localtime_s(&tm_buf, &t)` | 正确 | man7 声明：`struct tm *localtime_r(const time_t *restrict timep, struct tm *restrict result);`（`#include <time.h>`），STANDARDS "POSIX.1-2024"；MSVC `localtime_s(errno_t, struct tm*, const time_t*)` 的参数顺序正是 (buffer, time)。https://man7.org/linux/man-pages/man3/localtime.3.html |
| 51 | L298 | `localtime` 返回指向静态缓冲区的指针，多线程会互相覆盖 | 正确 | man7 CAVEATS："The four functions asctime(), ctime(), gmtime(), and localtime() return a pointer to static data and hence are not thread-safe."。https://man7.org/linux/man-pages/man3/localtime.3.html |
| 52 | L298 | 「在某些实现上它还要额外链接 `libpthread` 之外的运行时支持」 | 无法核实 | man7 只给出 `#include <time.h>`、Library "Standard C library (libc, -lc)"、特性宏 `_POSIX_C_SOURCE`，没有任何额外链接要求；cppreference 也没有此说法。→ 无依据，建议**删掉**该半句，换成有原文支撑的注意点："According to POSIX.1, localtime() is required to behave as though tzset(3) was called, while localtime_r() does not have this requirement. For portable code, tzset(3) should be called before localtime_r()."（同页 VERSIONS）。https://man7.org/linux/man-pages/man3/localtime.3.html |
| 53 | L305–L306 | 秒是 10 位、毫秒是 13 位 | 正确 | 本机实测当前 epoch：`1797215021`（10 位）、`1797215021556`（13 位），算术上到 2286 年都成立。 |
| 54 | L312 | `year_month_day` 的 `+= months{1}` 会落在不存在的日期，再用 `ok()` 判断 | 正确 | cppreference 示例第 5 步："ymd += std::chrono::months{1}; // bad date: June has only 30 days"，输出 `2021-06-31 is not a valid date`；本机实测 `2023-01-31 + 1M = 2023-02-31 ok=0`、`2023-03-31 + 1M = 2023-04-31 ok=0`（不 clamp）。https://en.cppreference.com/w/cpp/chrono/year_month_day/operator_arith |
| 55 | L323–L328 | 六个 `static_assert` | 正确 | 本机 `clang++ -std=c++20` 全量编译通过：`seconds(1)==milliseconds(1000)`、`dc(1500ms)=1`、`dc(-1500ms)=-1`、`floor(-1500ms)=-2`、`ceil(1400ms)=2`、`ratio_divide<milli,micro>::num=1000`。 |
| 56 | L337–L338 | `assert(b > a)` 与 `b - a >= duration{9}`（留 1 ms 容差） | 正确 | 类型与算术成立（同 clock 的 time_point 可比；相减得 `tick_clock::duration`）。 |
| 57 | L363 | 「-1500 ms 转秒得 -1」 | 正确 | 本机 `duration_cast<seconds>(milliseconds(-1500)).count() == -1`。 |
| 58 | L363 | 「而「向上取整到秒」的语义通常想要 -2」 | 已改正 | 自相矛盾：向上取整 = `ceil`，其定义为 "Returns the smallest duration t representable in ToDuration that is **greater or equal** to d"，故 `ceil(-1.5s) = -1s`；cppreference 自己的示例就是 "ceil(-2.4min) = -2min"。想要 -2 的是 `floor`（本机 `floor(-1500ms) = -2`）。而且本页 L81 表里 `ceil(-1400 ms) = -1` 已经写对了。→ 改为「要 -2 得写 `floor`」。https://en.cppreference.com/w/cpp/chrono/duration/ceil |
| 59 | L363 | 「一律显式写 `ceil`」（不足一秒按一秒算） | 已改正 | 这条只对非负值成立：本机 `ceil<seconds>(milliseconds(-1500)) = -1`、`floor<seconds>(milliseconds(-1500)) = -2`。按绝对值「不足一秒算一秒」要写 `d >= 0s ? ceil<seconds>(d) : floor<seconds>(d)`，或统一 `floor` 并保证量非负。 |
| 60 | L375 | 自检项「知道 `<chrono>` 不在 freestanding 清单里」 | 正确 | 同 #41。https://en.cppreference.com/w/cpp/freestanding |
| 61 | L376 | 自检项「日历 11.1、chrono 格式化 13.1」 | 正确 | 同 #45、#49。https://gcc.gnu.org/onlinedocs/libstdc++/manual/status.html |
| 62 | L382–L391 | 10 条参考资料 URL 可访问且对应主题 | 正确 | 逐条打开均为所述页面（duration / duration_cast / floor / steady_clock / system_clock / high_resolution_clock / TrivialClock / freestanding / GCC status / benchmark user_guide）。唯一隐患：L382 的 duration 页并没有「至少 64 位」这个说法，错的是本页表格（见 #5）。 |

## 汇总

| 项目 | 数量 |
| --- | --- |
| 核对断言总数 | **62** |
| 正确 | **50** |
| 已改正 | **8**（#3、#5、#13、#16、#37、#47、#58、#59） |
| 无法核实（建议降级/删除） | **4**（#31、#38、#40、#52） |

## 必须改的具体位置（行号 + 原文 → 建议改法）

1. **L23**「`seconds` 和 `milliseconds` 是不同的类型，混用会在编译期被拦住」→「…是不同类型，**收窄方向**的隐式换算会被拦住；变细或不同单位相加会按公共单位自动计算」。理由：`seconds(1)+milliseconds(500)` 合法（实测），本页 L323 自己就在混用比较。
2. **L43–L49 表「Rep」列四行写「至少 64 位有符号整数」/「同上」** → 逐个写：`nanoseconds` 至少 64 位、`microseconds` 至少 55 位、`milliseconds` 至少 45 位、`seconds` 至少 35 位、`minutes` 至少 29 位、`hours` 至少 23 位、`days` 至少 25 位（C++20 起）。理由：cppreference「A type /* intXX */ … at least XX bits」＋表内 int64/55/45/35/29/23/25；本机 libc++ 23 实测 `minutes`/`hours`/`days` 的 rep 只有 4 字节，直接反证「都至少 64 位」。
3. **L84**「`Rep` 是浮点时不受这条限制，可以自由换算」→「**目标是**浮点 `Rep` 时不受这条限制（可自由换算）；反过来源是浮点、目标是整数时必须显式 `duration_cast`」。理由：构造函数参与条件看目标 `rep`；实测 `seconds s = duration<double>(1.5);` 编译失败。
4. **L91**「有些平台的 `duration` 用 32 位有符号整数存毫秒」→「标准只保证 `milliseconds` 的 Rep 至少 45 位；自己写 `duration<std::int32_t, std::milli>` 时上限才是 ±24.8 天」。理由：别名不可能是 32 位（int45）。
5. **L268**「但支持得比 `std::format` 本身晚」→ 删除，或改成「各实现到位时间不一，用前查编译器状态表（libstdc++ 的 `<format>` 与 chrono 格式化同在 13.1）」。理由：GCC 状态表 P0645R10 与 P1361R2 都是 13.1。
6. **L298**「在某些实现上它还要额外链接 `libpthread` 之外的运行时支持」→ 删除（无依据）。可替换为有原文的注意点：POSIX 不要求 `localtime_r` 自己调 `tzset`，可移植代码应先 `tzset()`；`localtime_r` 需 `_POSIX_C_SOURCE`。理由：man7 只要求 `<time.h>` 与 `-lc`，无额外链接。
7. **L363** 两处：「-1500 ms 转秒得 -1，而『向上取整到秒』的语义通常想要 -2」→「…得 -1；想要 -2 的是 `floor`（`ceil(-1.5s)` 仍是 -1）」；「一律显式写 `ceil`」→「非负量写 `ceil`；负数按绝对值向上取整要写 `d >= 0s ? ceil<seconds>(d) : floor<seconds>(d)`」。理由：ceil = 向正无穷（"smallest … greater or equal"），cppreference 示例 `ceil(-2.4min) = -2min`；本页 L81 表也写 `ceil(-1400ms) = -1`，原句与自身表格矛盾。

## 建议改（非硬错，但按核查标准该收紧）

- **L205**：把「TrivialClock 要求」改成「满足 Clock 的成员要求 + `rep`/`duration`/`time_point` 满足 NumericType、EqualityComparable、LessThanComparable、Swappable + `now()` 不抛异常」。
- **L221**：「不会撕裂」是无出处的硬件断言，建议引 ARMv7-M ARM 的单拷贝原子性，或降级为「对齐 32 位访问在单核 M 核上是单次总线访问；仍需 `volatile`，跨核/中断共享要么关中断要么用序列校验」。
- **L233–L240**：表头注明「经验值，具体看器件手册」。
- **L167**：中位数/最小值的取舍标注为「经验做法」。

## 快照漂移（核查期间工作副本被并发改写）

本报告核对的是 round-024 基线的 **395 行**版本，行号一律以该基线为准。核查过程中（10:23 起）`docs/software/cpp/chrono.mdx` 被其它通道并发改写，10:26 已是 **398 行**，因此上表行号与当前工作副本可能差 1–2 行。截至 10:26 抽查：

- 已按本报告修好：#5 别名 Rep 表（现 L41–L51，已逐行写 int64/55/45/35/29/23/25 并补了 Note）、#52 的 libpthread 半句（现 L300 改为 POSIX `[CX]` 扩展 + C11 Annex K 的 `localtime_s` 参数顺序不同）、#58/#59 负值截断块（现 L365 已写清 `ceil(-1500ms)=-1`、`floor(-1500ms)=-2`，正数用 ceil、负数用 floor）。
- **仍然存在（按当前工作副本行号）**：#3「混用会在编译期被拦住」L23、#13「`Rep` 是浮点时…可以自由换算」L86、#16「有些平台的 `duration` 用 32 位有符号整数存毫秒」L93、#47「支持得比 `std::format` 本身晚」L270。

本轮没有修改该页，以上漂移只是记录，不构成本轮的改动。

## 未改动声明

本轮只新增本文件；`docs/software/cpp/chrono.mdx`、`_ops/rounds/round-024.json` 及其它 round 文件均未修改，未运行 `npm run build`、未运行 git 命令。
