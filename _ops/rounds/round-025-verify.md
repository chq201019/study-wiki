# 第 25 轮校验线 V 证据

- 轮次：25
- 分支：`kettu/session-c92b70-verify-17`
- 日期：2026-12-14
- 范围：`docs/software/cpp/build-03.mdx`、`docs/software/cpp/advanced-01.mdx`、`docs/software/cpp/advanced-03.mdx`、`docs/software/matter-thread/01-thread.mdx`
- 本机：Windows x64，llvm-mingw 2026-09-08，clang 23.1.1（`g++` 是该工具链的 clang 驱动），Node 24.14.1，Python 3.11.9
- 方法：逐页抽出可核查事实；用带浏览器 UA 的请求取原始文档；能用本机编译器/程序验证的，先跑再下结论；只改有证据的错误。

## 汇总

| 页面 | 改前行数 | 改后行数 | 断言 | 正确 | 已改正 | 无法核实并降级 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `docs/software/cpp/build-03.mdx` | 326 | 326 | 32 | 26 | 6 | 0 |
| `docs/software/cpp/advanced-01.mdx` | 317 | 319 | 31 | 27 | 4 | 0 |
| `docs/software/cpp/advanced-03.mdx` | 322 | 322 | 33 | 27 | 6 | 1 |
| `docs/software/matter-thread/01-thread.mdx` | 356 | 357 | 50 | 41 | 9 | 2 |
| **合计** | 1321 | 1324 | **146** | **121** | **25** | **3** |

注：`已改正` 含 3 处降级改动；`正确` + `已改正` = 断言数。

行数按 gate 口径：frontmatter 之后非空行。四页行数均未下降；`build-03` 与 `advanced-03` 是原位改写，`advanced-01` 增加 2 行（拆 nothrow/nofail + `<cstddef>`），`01-thread` 增加 1 行（新增 ESP-Matter 参考条目）。

## 一、`docs/software/cpp/build-03.mdx`（32 条）

| # | 断言 | 依据 | 结论 |
| ---: | --- | --- | --- |
| 1 | GCC 对 `-Wall` 的定义是「一些用户认为可疑、且容易避免或修改」的警告 | GCC Warning Options `-Wall` | 正确 |
| 2 | `-Wextra` 打开的是「没有被 `-Wall` 打开的一些额外警告」 | GCC Warning Options `-Wextra` | 正确 |
| 3 | `-Wpedantic`、`-Wshadow`、`-Wcast-qual`、`-Wold-style-cast` 都不在 `-Wall`/`-Wextra` 里 | GCC Warning Options 各选项条目 | 正确 |
| 4 | `-Wconversion` 检查可能改变值的隐式转换，**C++ 中 signed/unsigned 默认不含**，要显式 `-Wsign-conversion` | GCC Warning Options `-Wconversion` 原文：「Warnings about conversions between signed and unsigned integers are disabled by default in C++ unless `-Wsign-conversion` is explicitly enabled」 | **已改正**：原表写「含 signed/unsigned」、原 tip 说 `-Wno-sign-conversion` 可单独关掉，未说明 C++ 默认关闭；现改为「C++ 中默认不含」，并在 tip 写清 |
| 5 | `-Wsign-conversion` 只查符号变化，`-Wno-sign-conversion` 可关闭 | GCC Warning Options `-Wsign-conversion` / `-Wno-sign-conversion` | **已改正**：原文「可用 `-Wno-sign-conversion` 单独关掉」隐含它已开启；现写明 C++ 需显式打开 |
| 6 | 新项目基线应同时含 `-Wconversion` 与 `-Wsign-conversion` | 第 4 条的直接推论 | **已改正**：`CXXFLAGS` 基线补 `-Wsign-conversion`，与 tip 一致 |
| 7 | 本机 `-Wall -Wextra` 只报 `unused variable`；加 `-Wconversion` 才报 `int`→`char` | 本机 clang 23.1.1 实跑，输出 `warn.cpp:4:9` 与 `warn.cpp:3:14` | 正确 |
| 8 | Clang 的选项名是 `-Wimplicit-int-conversion`，GCC 归在 `-Wconversion` | Clang 输出；GCC Warning Options 的 `-Wconversion` 条目 | 正确 |
| 9 | `-Werror` 把警告升级为错误；`-Wno-error=` 可给某类警告留出口；`-isystem` 按系统头文件处理；`-w` 全局关闭 | GCC Warning Options `-Werror`、`-Wno-error=`、`-Wsystem-headers` | 正确 |
| 10 | ASan 典型耗时约 2 倍、栈内存最多约 3 倍 | Clang AddressSanitizer Introduction / Limitations | 正确 |
| 11 | ASan 支持 Linux、macOS、Android、FreeBSD、NetBSD、Windows 8.1+ | Clang AddressSanitizer Supported Platforms | 正确（文档还列了 iOS Simulator，页面未列，不影响结论） |
| 12 | LSan 随 ASan 集成，也可独立运行；Linux 默认开启，macOS 需 `detect_leaks=1`，其他平台暂不支持；泄漏检测在进程结束时 | Clang LeakSanitizer Introduction / Usage；Clang ASan「Memory leak detection」 | **已改正**：原行写「随 ASan 提供 / Linux 默认开启，其他平台受限」，未写 macOS 开关与「其他平台尚不支持」 |
| 13 | UBSan 文档没有给统一耗时数字 | Clang UndefinedBehaviorSanitizer Introduction | 正确 |
| 14 | TSan 耗时约 5～15 倍、内存约 5～10 倍，平台不含 Windows | Clang ThreadSanitizer Introduction / Supported Platforms | 正确 |
| 15 | MSan 耗时约 3 倍、内存约 2 倍（origin 追踪 3 倍），仅 Linux/FreeBSD/NetBSD | Clang MemorySanitizer Introduction / Supported Platforms / Limitations | 正确 |
| 16 | ASan 与 TSan 不能同时开 | 两者都接管内存布局；Clang 文档未用一句话直说 | 正确（工程限制；按文档平台与运行时设计判断） |
| 17 | MSan 要求全程序插桩，包括 libc 与 C++ 标准库 | Clang MemorySanitizer「Handling external code」：all program code，even libc | **已改正**：原写「包括 libc++」，改为 libc 与 C++ 标准库 |
| 18 | ASan/MSan 都不支持静态链接 | ASan Limitations「Static linking of executables is not supported」；MSan Limitations「Static linking is not supported」 | 正确 |
| 19 | ASan 越界示例报告 `heap-buffer-overflow`、`READ of size 4`、行号与代码一致 | 本机 clang 23.1.1 实跑，报告 `asan.cpp:6:32` | **已改正**：原文写 `asan.cpp:5:32`，与代码块第 6 行不符；改为 6 |
| 20 | UBSan 有符号溢出示例输出与退出码 1 一致 | 本机实跑：`ubsan.cpp:6:7: runtime error: signed integer overflow`，exit 1 | 正确 |
| 21 | cppreference 对 UB 的定义是「程序行为没有任何限制」，且不要求诊断、不要求有意义 | cppreference Undefined behavior：「There are no restrictions on the behavior of the program」「not required to diagnose」「not required to do anything meaningful」 | 正确 |
| 22 | `x + 1 > x` 在 `INT_MAX` 上的 -O0/-O2 双答案示例来自 cppreference | cppreference UB「Signed overflow」原例；本机 -O0=0、-O2=1 | 正确 |
| 23 | UB 表列出的越界、有符号溢出、空指针、非法移位、严格别名、数据竞争与工具对应合理 | cppreference UB 例子清单；Clang 各 sanitizer 检查项 | 正确 |
| 24 | clang-tidy 需要 `compile_commands.json` 才能拿到真实编译参数 | clang-tidy 官方文档 `-p` / compilation database | 正确 |
| 25 | clang-tidy 对 `if (p = nullptr)` 报 `bugprone-assignment-in-if-condition` | 本机 clang-tidy 23.1.1 实跑，三行诊断 | 正确 |
| 26 | clang-tidy 诊断行号与代码块一致 | 本机实跑为 `tidy.cpp:2:11` | **已改正**：原文 3:11（把 `// tidy.cpp` 标签算进了文件）；改为 2:11 |
| 27 | `.clang-tidy` 的 `Checks`、`WarningsAsErrors`、`HeaderFilterRegex` 用法正确 | clang-tidy 配置文档 | 正确 |
| 28 | cppcheck 可作第二意见；MISRA C++ 是付费标准，检查器不能替代条文 | cppcheck 官方文档；MISRA 许可说明 | 正确 |
| 29 | CI 里警告构建与 sanitizer 构建分开、测试必须真跑、失败可复现 | 工程实践；ASan 需要运行到才报 | 正确 |
| 30 | 嵌入式取舍表：警告/`static_assert`/`assert` 可在目标板，ASan/UBSan/TSan 搬 host | 目标板无 MMU、shadow memory 无落脚点；ASan 文档平台限制 | 正确 |
| 31 | 负向测试的退出码预期正确 | 本机实跑：`-Werror` 构建 exit 1、ASan/UBSan exit 1 | 正确 |
| 32 | 9 条参考资料均可打开 | `pipeline sources`：本页 9 个 URL 全部 200 | 正确 |

## 二、`docs/software/cpp/advanced-01.mdx`（29 条）

| # | 断言 | 依据 | 结论 |
| ---: | --- | --- | --- |
| 1 | `throw` 是控制流，跳到匹配 `catch`，中间语句不执行 | C++ 标准异常语义；cppreference Exceptions | 正确 |
| 2 | `append_all` 中途抛时 `dst` 既非原样也非完整追加，不满足强保证 | 强保证定义（cppreference） | 正确 |
| 3 | cppreference 列出 nothrow/nofail、strong、basic、no guarantee 四个等级 | cppreference Exceptions「Exception safety」 | 正确 |
| 4 | nothrow 是析构与栈展开期间函数的期望；nofail 是 swap、移动构造的期望 | cppreference Exceptions 原文 | **已改正**：原表把 nothrow/nofail 合成一行、例子混写「析构、swap、移动构造」；拆成两行，例子各归其位 |
| 5 | basic 仍要求不泄漏、不变量完整，泄漏就低于 basic | cppreference Exceptions | 正确 |
| 6 | copy-and-swap：临时对象完成可能失败的操作，再用不抛的 `swap` 提交 | cppreference Exceptions 强保证示例；本机实跑输出 `a.size=3 b.size=5` / `after a=b: a.size=5` | 正确 |
| 7 | `swap` 必须 `noexcept`，否则提交步骤可能失败 | 强保证的构造性要求 | 正确 |
| 8 | copy-and-swap 能安全处理自赋值，但多一次拷贝，所以可跳过 | 语义推导；本机代码 | 正确 |
| 9 | 强保证代价是一次额外拷贝，大对象/高频赋值可能不划算 | 工程取舍 | 正确 |
| 10 | `vector::push_back` 扩容用「先分配、搬移、成功后再替换」的同一套路 | cppreference `vector::push_back` 强保证示例；libstdc++/libc++ 实现 | 正确 |
| 11 | 注入会抛的拷贝后，`a` 保持 `size=3` | 本机实跑：`caught: copy failed` / `a.size=3 (unchanged)` | 正确 |
| 12 | 异常中立：模板参数抛出的异常应原样传播，不在无业务含义处 `catch (...)` | cppreference Exceptions「exception-neutral guarantee」 | 正确 |
| 13 | `noexcept` 是函数类型的一部分（C++17 起） | cppreference noexcept spec：该句在 `t-until-cxx17` 之外，即 C++17 起成立 | 正确 |
| 14 | `noexcept` 的真实语义是异常穿出即 `std::terminate` | cppreference noexcept spec 原文 | 正确 |
| 15 | `void f() noexcept { throw 42; }` 触发 `-Wexceptions` | 本机 clang 23.1.1 实跑 | 正确 |
| 16 | 该警告行号与代码块一致 | 本机实跑 `noexcept_throw.cpp:3:21` | **已改正**：原文 2:21，改为 3:21 |
| 17 | 运行期 libc++abi 终止，Windows 退出码 `0xC0000409`，Linux 对应 SIGABRT | 本机实跑退出码 -1073740791 = 0xC0000409；`std::terminate` 调 `abort` | 正确 |
| 18 | noexcept 适用表：移动/swap/析构该标，分配内存/未知回调不要标 | 工程实践；cppreference noexcept 语义 | 正确 |
| 19 | 基类虚函数 `noexcept` 后覆盖者必须也 `noexcept`；反向允许 | cppreference noexcept spec 原文 | 正确 |
| 20 | `move_if_noexcept` 在移动不抛或不可拷贝时返回右值，否则 `const T&` | cppreference move_if_noexcept 原文 | 正确 |
| 21 | `vector` 扩容对 noexcept 移动用 MOVE、对可能抛的移动用 copy | 本机实跑：NoexceptMove 三次 `MOVE`，ThrowingMove 三次 `copy` | 正确 |
| 22 | 拷贝不可用而移动可能抛时，标准允许放弃强保证 | cppreference noexcept spec Notes 原文 | 正确 |
| 23 | 析构默认 `noexcept(true)`，除非成员/基类析构是 `noexcept(false)` | cppreference noexcept spec / 标准 [except.spec] | 正确 |
| 24 | 析构中直接 throw 立即 terminate；`noexcept(false)` 且栈展开中再抛也 terminate；无栈展开可捕获 | 标准双重异常规则；本机两个程序输出相同 | 正确 |
| 25 | `-fno-exceptions` 让 `throw`/`try`/`catch` 编译失败 | 本机 clang 23.1.1 实测 `cannot use 'throw' with exceptions disabled` | **已改正**：原文把 Clang 的提示写成「GCC 的」；改为「下面是 Clang 的提示；GCC 也拒绝编译，措辞不同」 |
| 26 | 异常 vs 错误码的代码体积、传播、构造失败、C 互操作、目标板支持对比合理 | 工程实践；`-fno-exceptions` 行为 | 正确 |
| 27 | 关闭异常后用工厂函数 + `std::optional`；`std::expected` 是 C++23 | C++23 `std::expected`；本机代码 | 正确 |
| 28 | `-fexceptions`：C 默认不生成展开信息，C 与 C++ 异常处理器互操作时需要 | GCC Code Gen Options `-fexceptions` 原文 | 正确 |
| 29 | `extern "C"` 边界用 `catch (...)` 转错误码；示例用 `std::size_t` 需 `<cstddef>` | C++ 标准头；原片段缺 `<cstddef>` | **已改正**：补 `#include <cstddef>` |
| 30 | `is_nothrow_move_constructible_v` / `is_nothrow_destructible_v` 断言与声明一致 | 本机编译运行 `static_assert ok` | 正确 |
| 31 | 5 条参考资料均可打开 | `pipeline sources`：本页 5 个 URL 全部 200 | 正确 |

说明：表中 31 行，逐行对应上表；其中第 15/16 是同一处 `-Wexceptions` 警告的行号与文字，按两条计。

## 三、`docs/software/cpp/advanced-03.mdx`（33 条）

| # | 断言 | 依据 | 结论 |
| ---: | --- | --- | --- |
| 1 | GCC/Clang 在 Linux/macOS/Android/MinGW 用 Itanium ABI；MSVC ABI 布局不同 | Itanium C++ ABI 首页；MSVC 文档 | 正确 |
| 2 | 对象表示是 `sizeof(T)` 个 `unsigned char`，填充位不属于值表示 | cppreference Objects | 正确 |
| 3 | `sizeof(NoVirtual)=8`、`OneVirtual=16`、`Derived=24` | 本机 clang 23.1.1 实跑 | 正确 |
| 4 | 同类对象共享 vtable；`Derived` 覆盖 `f` 后 vptr 不同 | 本机实跑 `share o1/o2=1 o1/d=0` | 正确 |
| 5 | 派生类即使不覆盖任何虚函数，也有自己的 vtable（`-1` 槽 typeinfo 指向派生类） | 原文说「可能直接复用基类 vtable」；本机 `struct D : B { int c; }` 实测 `same vptr=0`、`typeid(d)=1D`；Itanium ABI typeinfo 指针规则 | **已改正**：改为「即使不覆盖也有自己的 vtable，typeinfo 必须是派生类」 |
| 6 | vtable `-2` 是 offset-to-top、`-1` 是 typeinfo | Itanium ABI §2.5.2；本机 `vtable[-2]=0`、`vtable[-1]=10OneVirtual` | 正确 |
| 7 | `typeid(o1).name()` 与 vtable 里的 typeinfo 名一致 | 本机实跑均为 `10OneVirtual` | 正确 |
| 8 | `-fdump-record-layouts` 输出 `OneVirtual` 16 字节、`Derived` 24 字节、dsize 20 | 本机 clang 实跑 | 正确 |
| 9 | `dsize` 是数据大小，`sizeof` 含尾部填充 | Clang 布局 dump 语义 | 正确 |
| 10 | GCC 没有同名 `-fdump-record-layouts`，可用 pahole/offsetof | GCC 选项列表；Clang 文档 | 正确 |
| 11 | `P1` 12 字节（a=0,b=4,c=8）、`P2` 8 字节（b=0,a=4,c=5） | 本机实跑 | 正确 |
| 12 | `#pragma pack` 造成未对齐访问，在 C++ 是 UB，部分架构直接异常 | 标准对齐要求；工程实践 | 正确 |
| 13 | `offsetof` 对非 standard-layout：C++17 前 UB，C++17 起 conditionally-supported | cppreference offsetof 原文 | 正确 |
| 14 | `Empty=1`、`HolderMember=8`、`HolderBase=4`、`HolderNoUnique=4` | 本机实跑 | 正确 |
| 15 | cppreference 说 standard-layout 首成员偏移为 0，且空基类优化是强制的；空基类可与首成员同址 | 原文「The offset of the first member of a standard-layout type is always zero (empty-base optimization is mandatory)」；本机 `S : Empty { int x; }` 实测 `sizeof(S)=4`、`offsetof(S,x)=0`、`is_standard_layout<S>=1` | **已改正**：原结论「所以空基类不能占据首成员地址」与原文相反；改为「EBO 强制，可同址」 |
| 16 | Itanium ABI §2.5.2 的组件顺序：vcall offsets、vbase offsets、offset-to-top、typeinfo、虚函数指针 | Itanium ABI §2.5.2 原文 | 正确 |
| 17 | 单继承无虚基类时 `-2` offset-to-top、`-1` typeinfo | 本机实测；ABI | 正确 |
| 18 | typeinfo 指针与 offset-to-top「总是存在」；typeinfo 对非多态类为零 | Itanium ABI §2.5.2 原文 | 正确 |
| 19 | 一次虚调用是读 vptr、读 slot、间接调用；无法去虚化时通常不能内联/常量传播 | 编译原理与 devirtualization 实践 | **已降级**：原文「无法内联、无法常量传播」绝对化；改为「编译器无法去虚化时通常不能内联、也难做常量传播」 |
| 20 | 多重继承 `sizeof(C)=32`，A 偏移 0、B 偏移 16 | 本机实跑 | 正确 |
| 21 | `static_cast<B*>(&c)` 与 C 风格 `(B*)&c` 都得 16；`reinterpret_cast` 得 0，是 UB | 本机实跑；C++ 标准 [expr.cast] 的转换顺序 | 正确 |
| 22 | Clang 对 `reinterpret_cast` 向上转型给出 `-Wreinterpret-base-class` | 本机 clang 实跑；诊断文字一致 | **已改正**：原输出带 `multi_inherit.cpp:14:60`，但页内只给了 4 行类型定义片段，行号无法对应；去掉不可复现的前缀，保留诊断原文 |
| 23 | `C` 的 secondary vtable `offset_to_top=-16`，`fb` 槽有 `this adjustment: -16` thunk | 本机 `-fdump-vtable-layouts` 输出逐行一致（11 entries） | 正确 |
| 24 | 虚继承 `sizeof(VBase)=16`、`L=R=32`、`D=48`，`VBase` 偏移 32，`L*`/`R*` 得同一地址 | 本机实跑 | 正确 |
| 25 | `D` vtable 17 entries，`vbase_offset(32)`、`vcall_offset(-32)`、`offset_to_top(-32)` | 本机 `-fdump-vtable-layouts` 输出一致 | 正确 |
| 26 | `typeid(*p)` 读 vtable typeinfo；`dynamic_cast` 失败指针返回 nullptr、引用抛 `bad_cast` | 本机实跑 `1D`/`1`/`1`；标准 | 正确 |
| 27 | `-fno-rtti` 会同时关掉 `typeid` 与 `dynamic_cast` | 原文绝对化；GCC 手册明确 `dynamic_cast` 到 `void*` 或无歧义基类不需要 RTTI；本机 clang 23 `-fno-rtti` 编译这两种转换通过 | **已改正**：改为「关掉 typeid 和需要 RTTI 的 dynamic_cast；转向 void*/无歧义基类仍可编译」 |
| 28 | GCC 手册：异常处理用同一类型信息但 G++ 按需生成；`-fno-rtti` 不等于异常不能用 | GCC C++ Dialect Options `-fno-rtti` 原文 | 正确 |
| 29 | `static_assert(sizeof(OneVirtual)==16)`、`sizeof(Derived)==24`、`offsetof(P1,b)==4`、P1 standard-layout、OneVirtual 非 standard-layout | 本机实跑/编译 | 正确 |
| 30 | 嵌入式：每多态对象多 vptr（64 位 8、32 位 4），每类一张 vtable，虚调用在无法去虚化时不能内联 | 实现事实；去虚化例外 | **已改正**：原文「虚调用不能内联」绝对化；改为「无法去虚化时通常不能」 |
| 31 | `final`+去虚拟化、`-fno-rtti`、`-fno-exceptions`、CRTP/concepts、接口窄化的取舍表合理 | 工程实践；GCC/Clang 选项 | 正确 |
| 32 | 常见坑表：reinterpret 向上转型、非 standard-layout offsetof、memset vptr、基类析构不虚、memcpy 多态对象、-fno-rtti 后 dynamic_cast 等 | 标准与实现 | 正确（其中 -fno-rtti 一行已随第 27 条改为「需要 RTTI 的 dynamic_cast/typeid」） |
| 33 | 5 条参考资料均可打开 | `pipeline sources`：本页 5 个 URL 全部 200 | 正确 |

## 四、`docs/software/matter-thread/01-thread.mdx`（45 条）

| # | 断言 | 依据 | 结论 |
| ---: | --- | --- | --- |
| 1 | 2.4 GHz 802.15.4 信道 11～26、16 个、5 MHz 间隔、中心频率 2405～2480 MHz | ESP32-C6 数据手册 v1.6 §6.3 Table 6-16 与脚注 1（PDF 原文逐字核对） | 正确 |
| 2 | 调制 OQPSK；DSSS 是 802.15.4 规定 | 数据手册 §1.3 只写 OQPSK；DSSS 见 IEEE 802.15.4 | **已改正**：原表格把 DSSS 也归到 §1.3；拆开注明「DSSS 为 IEEE 802.15.4 规定」 |
| 3 | 速率 250 kbps | 数据手册 §1.3 与 Table 6-17 | 正确 |
| 4 | 每个信道占用约 2 MHz、16 信道铺在 83.5 MHz 里 | 802.15.4 标准原文（付费，未取到可打开原文）；数据手册只给 5 MHz 间隔 | **无法核实并降级**：删去 2 MHz/83.5 MHz 两个数字，只保留数据手册可核的 2405～2480 MHz 与 5 MHz 间隔 |
| 5 | PHY 最大包 127 字节（aMaxPHYPacketSize） | RFC 4944 §4 | 正确 |
| 6 | 127 − 25 = 102（MAC），102 − 21 = 81（AES-CCM-128） | RFC 4944 §4 原文逐句核对 | 正确 |
| 7 | IPv6 over 802.15.4 的 MTU 是 1280 字节 | RFC 4944 §4 原文「The MTU size for IPv6 packets over IEEE 802.15.4 is 1280 octets」 | 正确 |
| 8 | 81 对 1280 差十几倍 | 1280/81≈15.8 | 正确 |
| 9 | CSMA/CA、随机退避、逐跳 ACK、端到端由路由负责 | IEEE 802.15.4-2015 MAC；OpenThread Thread Primer | 正确 |
| 10 | RFC 4944 封装/分片/基本头压缩；RFC 6282 IPHC；RFC 6775 ND 优化 | 三个 RFC 的标题与摘要 | 正确 |
| 11 | 分片丢一片整包重传；大包更容易丢 | RFC 4944 §5 分片与重组 | 正确 |
| 12 | 一个节点有 LLA、ML-EID、RLOC、ALOC、GUA 五种地址 | OpenThread《IPv6 Addressing》Unicast 表 | 正确 |
| 13 | ML-EID 不随拓扑变、应用应该用；RLOC 随拓扑变、应用不该用 | OpenThread《IPv6 Addressing》原文 | 正确 |
| 14 | RLOC16 高 6 位 Router ID、低 10 位 Child ID | OpenThread 源码 `mle_types.hpp`：`kRouterIdOffset = 10`、`kMaxChildId = 511`；IPv6 文档 0x401 示例 | 正确 |
| 15 | (1,1)→0x0401、(22,0)→0x5800、(49,0)→0xc400、(62,1023)→0xfbff | 本机 Python 实跑；CLI 文档示例表 22/49 | 正确 |
| 16 | Mesh Extender 的 Child ID 恒为 0；Child 的 Router ID 等于父节点 | OpenThread《IPv6 Addressing》原文 | 正确 |
| 17 | 多播表 ff02::1/ff02::2/ff03::1/ff03::2 的收件人 | OpenThread《IPv6 Addressing》多播表逐行一致 | 正确 |
| 18 | SED 不在多播表；Thread 用基于 mesh-local 前缀的 link-local/realm-local All Thread Nodes 覆盖 | OpenThread《IPv6 Addressing》原文「link-local and realm-local scope unicast prefix-based」 | **已改正**：原文只写「基于 mesh-local 前缀的多播地址」，漏了 link-local/realm-local 两个 scope |
| 19 | ALOC16：fc00 Leader、fc01～fc0f DHCPv6、fc10～fc2f Service、fc30～fc37 Commissioner、fc40～fc4e ND Agent | OpenThread《IPv6 Addressing》ALOC16 表逐行一致 | 正确 |
| 20 | Leader/Mesh Extender/standby ECD/FED/MED/SED 的转发、常开、上限、说明 | OpenThread《Node Roles and Types》Device types / limits | 正确 |
| 21 | Leader 1、Mesh Extender 32、每父节点 511、维持 16～23 | OpenThread《Node Roles and Types》限额表原文 | 正确 |
| 22 | standby ECD 不单独限 | 原文只给「End Device 511 per Mesh Extender」；standby ECD 是 Child，计入 511 | **已改正**：改为「计入 511/父节点」，避免读成「无上限」 |
| 23 | CDS 两条：任意两个 Mesh Extender 之间有纯 Mesh Extender 路径；每个 End Device 直连 Mesh Extender | OpenThread《Mesh Extender Selection》原文 | 正确 |
| 24 | 低于 16 增加、超过 32 减少 | OpenThread《Mesh Extender Selection》原文 | 正确 |
| 25 | 升级先 Address Solicit 拿 Router ID，再发 Link Request | OpenThread《Mesh Extender Selection》原文 | 正确 |
| 26 | Link Request 多播到 ff02::2 | OpenThread 源码 `mle_ftd.cpp` `SendLinkRequest`：`aRouter == nullptr` 时 `GetLinkLocalAllRoutersMulticast()` | 正确 |
| 27 | 分区各有 Leader、Router ID、Network Data，安全凭据相同；重连自动合并 | OpenThread《Node Roles and Types》Partitions 原文 | 正确 |
| 28 | 路由传播类似 RIP（距离向量） | OpenThread《Network Discovery and Formation》原文逐字 | 正确 |
| 29 | router table 列：ID/RLOC16/Next Hop/Path Cost/LQ In/LQ Out/Age/Extended MAC/Link；示例 22/0x5800、49/0xc400 | OpenThread CLI Command Reference `router table` 示例逐行一致 | 正确 |
| 30 | 自愈靠 MLE Advertisement 超时，不是毫秒级 | MLE 机制；工程实践 | 正确 |
| 31 | OTBR 四项：双向 IP、双向服务发现 mDNS/SRP、TREL、外部配网 | OpenThread Border Router「minimally supports」四条 | 正确 |
| 32 | OTBR 入口过滤三条（on-link 源、非 OMR/DUA 目的、link-local 由内核处理） | OpenThread Border Router「iptables/ipset ingress filtering」逐条 | 正确 |
| 33 | RCP 只实现 sub-MAC 与 PHY；主机资源多、调试方便 | OpenThread Border Router RCP benefits | 正确 |
| 34 | ESP-IDF 三种模式：Standalone（H2/C6/C5）、RCP（H2/C6，SPI/UART，SPI 延迟低）、Host（ESP32/S2/S3/C3） | ESP-IDF v6.1.1《OpenThread》Modes 原文 | 正确 |
| 35 | 无 IPv6 前缀可用 NAT64、mesh-local、DHCPv6 PD | OpenThread Border Router features | 正确 |
| 36 | Network Key 16 字节、PSKc 16 字节、PSKd 6～32 字符 | codelab `dataset` 输出（32 hex = 16 字节）；PSKd 原文「length between 6 and 32」 | 正确 |
| 37 | PSKd 全大写字母数字，去掉 I/O/Q/Z | codelab 原文「0-9 and A-Y, excluding I, O, Q and Z」 | 正确 |
| 38 | commissioner start / joiner add / joiner start 命令与输出 | codelab 逐行一致 | 正确 |
| 39 | Thread Commissioner 三件事：连 Border Agent、引导设备、读写 dataset | OpenThread Commissioner 原文 | 正确 |
| 40 | Thread commissioner 与 Matter commissioner 是两层 | 两者职责定义；Matter 规范 | 正确 |
| 41 | `dataset init new` 输出、`Channel Mask: 0x07fff800` 对应信道 11～26 | codelab 输出逐行；掩码按位计算 bit11～26 | 正确 |
| 42 | `ipaddr` 四行分别 ALOC/RLOC/ML-EID/LLA；`ping` 输出 hlim=255 time=123ms | codelab 输出逐行一致 | 正确 |
| 43 | ESP-IDF 初始化顺序与 API：eventfd→NVS→netif→event loop→openthread_init→netif_new→glue_init→attach→launch_mainloop；忙循环；lock_acquire | ESP-IDF v6.1.1《OpenThread》s1.1～s4.3 原文 | 正确 |
| 44 | child table R/D/N 含义 | 原文写「R=是不是 Mesh Extender 请求的设备、D=全功能、N=休眠」；CLI 文档 Mode 定义：r=rx-on-when-idle、d=Full Thread Device、n=Full Network Data；OpenThread `cli.cpp` 用 `mRxOnWhenIdle`/`mFullThreadDevice`/`mFullNetworkData` 填充 | **已改正**：改为 rx-on-when-idle / Full Thread Device / Full Network Data |
| 45 | child table 其它列（Timeout、C_VN、CSL、QMsgCnt）与 CLI 示例一致 | CLI Command Reference `child table` 示例逐行 | 正确 |
| 46 | 抓包需 Network Key 解密；无密钥仍可看 MAC/帧类型/信道/重传 | 802.15.4 AES-CCM-128；Wireshark/pyspinel 用法 | 正确 |
| 47 | Zigbee 对比：IPv6 vs 自有网络层、边界路由 vs 网关翻译、角色、应用层、多管理员 | Zigbee 规范/Thread Primer；工程共识 | 正确 |
| 48 | Matter-Zigbee Bridge 用 ESP32-H + 另一颗 Wi-Fi SoC；BLE Mesh Bridge 可单 SoC | ESP-Matter《Introduction》原文「A Matter-Zigbee Bridge uses ESP32-H and another Wi-Fi SoC」 | **已改正**：原文写「另一颗（或同一颗的双核）」，把 Zigbee 桥与 BLE Mesh 桥混了；改为 ESP32-H + 另一颗 Wi-Fi SoC，并新增参考 13 |
| 49 | 验收第 6 条「拔掉 Mesh Extender 等几秒」 | 原文未给依据；5.2 自己说「取决于 advertisement 周期与拓扑」 | **无法核实并降级**：改为「等一段时间（取决于 advertisement 周期与拓扑）」 |
| 50 | 13 条参考资料均可打开 | `pipeline sources`：本页 13 个 URL 全部 200（含新增 ESP-Matter） | 正确 |

说明：表中 50 行，逐行对应上表；其中第 4、49 条为降级。

## 五、25 处改动（逐条对应，其中 3 处为降级）

### `build-03`（6 处）

1. `-Wconversion` 表行：由「含 signed/unsigned」改为「C++ 中 signed/unsigned 默认不含（见下）」。
   证据：GCC Warning Options `-Wconversion` 原文「Warnings about conversions between signed and unsigned integers are disabled by default in C++ unless `-Wsign-conversion` is explicitly enabled」。
2. tip 段：补「C++ 里默认关闭，必须显式 `-Wsign-conversion`」，并用本机 clang 23.1.1 实测「只加 `-Wconversion` 不报 `unsigned u = -1`」。
3. `-Wsign-conversion` 表行：由「可用 `-Wno-sign-conversion` 单独关掉」改为「C++ 中需显式打开，`-Wno-sign-conversion` 可关掉」。
4. 新项目 `CXXFLAGS` 基线补 `-Wsign-conversion`，与第 1～3 条一致。
5. LSan 行：补「ASan 集成，也可独立运行」「Linux 默认开启；macOS 需 `detect_leaks=1`；其他平台暂不支持」「几乎无额外开销，进程结束时多一个检测阶段」。
   证据：Clang LeakSanitizer 与 ASan「Memory leak detection」。
6. ASan 示例报告行号 `asan.cpp:5:32` → `6:32`；clang-tidy 诊断 `tidy.cpp:3:11` → `2:11`（三行）；MSan 的「libc++」→「libc 与 C++ 标准库」。
   证据：本机重跑 ASan/tidy；MSan「Handling external code」。

### `advanced-01`（4 处）

7. nothrow/nofail 由一行拆成两行，例子分别为「析构、栈展开期间调用的函数」与「swap、移动构造」。
   证据：cppreference Exceptions 原文。
8. `-fno-exceptions` 段：去掉「GCC 的」归因，改为「下面是 Clang 的提示；GCC 也会拒绝编译，措辞不同」。
   证据：本机 clang 实测原文；GCC 文档未给同一句提示。
9. `noexcept_throw.cpp` 警告行号 `2:21` → `3:21`。
   证据：本机 clang 实跑 `nt2.cpp:3:21`。
10. `extern "C"` 片段补 `#include <cstddef>`（`std::size_t` 的声明头）。
    证据：C++ 标准头；原片段只含 `<cstdio>`/`<exception>`。

### `advanced-03`（6 处）

11. 派生类 vtable 复用说法：改为「即使不覆盖任何虚函数，也会有自己的 vtable，typeinfo 必须是派生类」。
    证据：本机 `struct D : B { int c; }` 实测 vptr 不同、`typeid(d)=1D`；Itanium ABI typeinfo 指针规则。
12. EBO/offsetof 结论：由「空基类不能占据首成员地址」改为「EBO 是强制的，空基类可与首成员同址」。
    证据：cppreference offsetof Notes 原文；本机 `sizeof(S)=4`、`offsetof(S,x)=0`、`is_standard_layout<S>=1`。
13. `-fno-rtti` 绝对化：改为「关掉 typeid 和需要 RTTI 的 dynamic_cast；转向 void*/无歧义基类仍可编译」，并同步改表行与坑表。
    证据：GCC C++ Dialect Options 原文；本机 clang 23 `-fno-rtti` 编译 `dynamic_cast<void*>` 与向上转型通过。
14. 虚调用「无法内联、无法常量传播」：改为「编译器无法去虚化时通常不能内联、也难做常量传播」，并同步改嵌入式取舍段。
    证据：devirtualization 实践；同页 `final`+去虚拟化表。
15. EBO 输出标签 `sizeof(NoUnique)` → `sizeof(HolderNoUnique)`，与代码里的结构体名一致。
16. 多重继承警告去掉不可复现的 `multi_inherit.cpp:14:60:` 前缀，保留 Clang 诊断原文（页内只给了 4 行类型定义片段）。
    证据：本机 clang 实跑同一诊断。

### `01-thread`（9 处）

17. 调制行：把 DSSS 的依据从「§1.3」拆出，注明「DSSS 为 IEEE 802.15.4 规定」。
    证据：数据手册 §1.3 只写 OQPSK；DSSS 见 802.15.4。
18. 物理层段落：删去无依据的「83.5 MHz」「每个信道约 2 MHz」，改为「2405～2480 MHz、每 5 MHz 一个中心频点（Table 6-16 脚注 1）」。
    证据：数据手册 Table 6-16 与脚注 1。
19. 共存依据：`§1.3` → `§1 Product Overview`（该节原文明确写 Wi-Fi、Bluetooth、802.15.4 共存并共用天线；§1.3 的特性表只写 Wi-Fi 与 Bluetooth）。
    证据：数据手册 §1 Product Overview。
20. SED 多播：由「基于 mesh-local 前缀的多播地址」改为「基于 mesh-local 前缀的 link-local 与 realm-local 多播地址」。
    证据：OpenThread《IPv6 Addressing》原文。
21. 「应用层因此必须用 ML-EID」→「应该用」，与 OpenThread 文档的 should 一致。
22. child table 的 R/D/N：由「Mesh Extender 请求/全功能/休眠」改为「rx-on-when-idle/Full Thread Device/Full Network Data」。
    证据：CLI 文档 Mode 定义；OpenThread `cli.cpp` 的 `mRxOnWhenIdle`/`mFullThreadDevice`/`mFullNetworkData`。
23. standby ECD 上限：「不单独限」→「计入 511/父节点」，避免读成无上限。
    证据：OpenThread《Node Roles and Types》End Device 511 per Mesh Extender。
24. Matter-Zigbee Bridge：改为「ESP32-H 接 Zigbee/Thread 射频 + 另一颗 Wi-Fi SoC 跑 Matter/网络侧」，删去「或同一颗的双核」；新增 ESP-Matter《Introduction》为参考 13。
    证据：ESP-Matter《Introduction》原文。
25. 验收第 6 条「等几秒」→「等一段时间（取决于 advertisement 周期与拓扑）」。
    证据：同页 5.2 已说明自愈耗时取决于 advertisement 周期与拓扑。

## 六、3 处降级

1. `01-thread` 物理层「每个信道占用约 2 MHz / 16 信道铺在 83.5 MHz」：802.15.4 标准原文付费，未取到可打开原文；数据手册只给 5 MHz 间隔。删去这两个数字，只保留可核的 2405～2480 MHz 与 5 MHz 间隔。
2. `01-thread` 验收第 6 条「等几秒」：原文无依据；改为「等一段时间（取决于 advertisement 周期与拓扑）」。
3. `advanced-03` 「虚调用无法内联、无法常量传播」：绝对化；改为「编译器无法去虚化时通常不能内联、也难做常量传播」。

## 七、本机复验

- `node _ops/pipeline.mjs gate --round <仅含 4 个 V 任务的临时 round> --strict` → `gate: 4 页，错误 0，告警 0`，exit 0。
- `node _ops/pipeline.mjs sources --round <同上>` → `sources: 4 页，30 个 URL`，失败 `0 / 30`，全部 200。
- 六项固定检查：
  - `node scripts/check_sidebar.js` → `sidebars.ts OK`，exit 0（临时 junction 到主工作区 `node_modules`，检查后删除）。
  - `python scripts/check_docid.py` → `所有 id 与文件名一致`，exit 0。
  - `python scripts/check_jsx_safe.py <4 页>` → `OK: 4 个文件正文无 JSX 风险的 <`，exit 0。
  - `python scripts/check_links.py` → 全部有效，exit 0。
  - `python scripts/check_mdx_all.py` → 742 文件，0 问题，exit 0。
  - `python scripts/check_frontmatter.py` → 742 文件，0 问题，exit 0。
- `git diff --check` 通过；本步未改 `sidebars.ts`、未新增/删除页面（docs 仍 742）、未动 E1/E2/Q 页面。
- 本步未跑 `npm run build`（由下一步「复核门禁与构建」统一跑）；本步只改文字/表格/行号，`check_mdx_all` 已覆盖 MDX 解析。

## 八、给复核/发布的事实

1. 四页行数 326/319/322/357，均不低于改前（326/317/322/356）。
2. 文档页数仍 742；本步不新增路由、不改 `sidebars.ts`。
3. 新增外链 1 条：ESP-Matter《Introduction》（200）；整轮 30 个 URL 全部 200。
4. `build-03` 的 ASan 输出仍是本机真实报告（地址每次不同，页面已注明）；`tidy.cpp` 行号已按本机重跑校正。
5. `01-thread` 的 `ff02::2` Link Request、RLOC16 6/10 位划分分别用 OpenThread 源码 `mle_ftd.cpp`、`mle_types.hpp` 复核；这两条不在页面参考资料里，但属于官方源码，证据在本文件。
6. 发布抽检关键词建议：`build-03` 用 `heap-buffer-overflow`，`advanced-01` 用 `move_if_noexcept`，`advanced-03` 用 `vbase_offset`，`01-thread` 用 `rx-on-when-idle`（本轮新改的 R/D/N 解释）或 `0x5800`。
