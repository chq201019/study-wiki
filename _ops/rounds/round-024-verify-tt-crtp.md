# 第 24 轮校验线 V 报告 — `type-traits-in-practice.mdx` / `templates-04.mdx`

只做查证与写本文件：未改动 `docs/` 下任何页面，未改 `_ops/rounds/round-024.json`，未跑 `npm run build`，未跑 git。
两页行数：`type-traits-in-practice.mdx` 427 行、`templates-04.mdx` 450 行。

**取源方式**：cppreference 的普通 URL 会被站点导航栏挤占正文并在中途截断，故一律改用 `?action=raw` 取 wikitext（内容即该页正文），表中给出 canonical URL。GCC 手册取 HTML 原文。全部英文原句均从本次抓取文本逐字抄录，未凭记忆。

**实测环境**：`clang++ 23.1.1`（LLVM-MinGW，target `x86_64-w64-windows-gnu`，标准库 libc++）。本机 `g++.exe` 实际也是 clang 驱动（`g++ --version` 同样输出 `clang version 23.1.1`），**没有真正的 GCC**，故 GCC 行为只引 GCC 手册原文、不做 GCC 实测。实测源码在 `_ops/tmp-verify-024/`。

## 资料来源图例（证据列 `S#` 对应此处）

| 键 | 页面 | URL |
| --- | --- | --- |
| S1 | cppreference: `std::decay` | https://en.cppreference.com/w/cpp/types/decay |
| S2 | cppreference: `std::remove_cvref` | https://en.cppreference.com/w/cpp/types/remove_cvref |
| S3 | cppreference: `std::void_t` | https://en.cppreference.com/w/cpp/types/void_t |
| S4 | cppreference: `std::declval` | https://en.cppreference.com/w/cpp/utility/declval |
| S5 | cppreference: `if` statement（`if constexpr`） | https://en.cppreference.com/w/cpp/language/if |
| S6 | cppreference: `requires` expression | https://en.cppreference.com/w/cpp/language/requires |
| S7 | cppreference: Constraints and concepts | https://en.cppreference.com/w/cpp/language/constraints |
| S8 | cppreference: Freestanding and hosted | https://en.cppreference.com/w/cpp/freestanding |
| S9 | cppreference: `std::conjunction` | https://en.cppreference.com/w/cpp/types/conjunction |
| S9b | cppreference: `std::disjunction` | https://en.cppreference.com/w/cpp/types/disjunction |
| S10 | cppreference: `std::is_same` | https://en.cppreference.com/w/cpp/types/is_same |
| S10b | cppreference: `std::enable_if` | https://en.cppreference.com/w/cpp/types/enable_if |
| S10c | cppreference: `std::conditional` | https://en.cppreference.com/w/cpp/types/conditional |
| S10d | cppreference: `std::integral_constant`（`bool_constant`） | https://en.cppreference.com/w/cpp/types/integral_constant |
| S11 | GCC 手册: Options Controlling C++ Dialect | https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html |
| S12 | cppreference: Curiously Recurring Template Pattern | https://en.cppreference.com/w/cpp/language/crtp |
| S13 | cppreference: Fold expressions | https://en.cppreference.com/w/cpp/language/fold |
| S14 | cppreference: `static_cast` conversion | https://en.cppreference.com/w/cpp/language/static_cast |
| S15 | cppreference: Dependent names | https://en.cppreference.com/w/cpp/language/dependent_name |
| S16 | cppreference: Unqualified name lookup | https://en.cppreference.com/w/cpp/language/unqualified_lookup |
| S17 | cppreference: Class template（显式实例化） | https://en.cppreference.com/w/cpp/language/class_template |
| S18 | cppreference: Function template | https://en.cppreference.com/w/cpp/language/function_template |
| S19 | cppreference: `decltype` specifier | https://en.cppreference.com/w/cpp/language/decltype |
| S20 | cppreference: Non-static member functions（ref-qualifier） | https://en.cppreference.com/w/cpp/language/member_functions |
| S21 | cppreference: `std::experimental::is_detected` | https://en.cppreference.com/w/cpp/experimental/is_detected |
| S22 | cppreference: `virtual` function specifier | https://en.cppreference.com/w/cpp/language/virtual |
| S23 | cppreference: `std::enable_shared_from_this` | https://en.cppreference.com/w/cpp/memory/enable_shared_from_this |
| S24 | cppreference: `std::ranges::view_interface` | https://en.cppreference.com/w/cpp/ranges/view_interface |
| S25 | cppreference: Default-initialization（indeterminate value） | https://en.cppreference.com/w/cpp/language/default_initialization |
| S26 | cppreference: SFINAE（immediate context） | https://en.cppreference.com/w/cpp/language/sfinae |

---

## 汇总

| 项 | type-traits-in-practice | templates-04 | 合计 |
| --- | --- | --- | --- |
| 核查断言数 | 33 | 25 | 58 |
| 正确 | 27 | 19 | 46 |
| 已改正（应改成什么） | 6 | 4 | 10 |
| 无法核实（建议降级） | 0 | 2 | 2 |

两页的「已改正」共 10 条，集中在三类：

1. **把实现细节说成语言规则**：`type-traits` 第 88 行（decay 的 cv）、第 130 行（declval 求值的失败形态）、第 284 行（freestanding 的兼容性）；`templates-04` 第 25 行（虚调用不可内联）。
2. **算法/规则描述说反**：`type-traits` 第 303 行（填充在 `len` 前还是后）、第 390 行（`decltype(x)` 不加引用）、第 380 行（enable_if 的真正坑不是返回类型）；`templates-04` 第 108 行（CRTP 在哪会编不过）、第 109 行（读未初始化成员的定性）。
3. **页面内部自相矛盾**：`templates-04` 第 108 与 109 行互相打架（前者说 Derived 定义内部实例化编不过，后者说构造函数里调用能编过）；第 109 行「逻辑错误」与第 413 行坑表「未定义行为」不一致；第 379–384 行重复定义 `Circle`。

另有 2 条**无法核实**：`templates-04` 第 24、26 行的 vptr 大小与 vtable 布局，标准与所列三份来源都没有条文，属 ABI 细节，建议加限定而不是当标准结论写。

**没有发现数值错误**：`sizeof(dma_frame)==34`、`uint16_t` 版 `sizeof==36`、`sizeof(Circle)==8`、`sizeof(Circle)==sizeof(double)`、`-ftemplate-depth` 的 900/17/1024、`-ftemplate-backtrace-limit` 的 10，全部与原文或本机实测一致；`decay`/`remove_cvref` 的五个结果与 `remove_cvref_t<int[3]>` 也全部实测通过。

---

## 一、`docs/software/cpp/type-traits-in-practice.mdx`（427 行）

| 序号 | 文件:行号 | claim 摘要 | 结论 | 证据原文与 URL |
| --- | --- | --- | --- | --- |
| T1 | type-traits:45–50 | `::value`/`::type` 自 C++11，`_v` 自 C++17，`_t` 自 C++14 | 正确 | S10：`is_same` 的 `ddcl` 为 `since=c++11`，helper 为 `is_same_v ... since=c++17`；S1：`decay` 为 `since=c++11`，`using decay_t = ... since=c++14`；S10b：`enable_if since=c++11` / `enable_if_t since=c++14`；S10c：`conditional since=c++11` / `conditional_t since=c++14`。四种形式的起始标准与表一致 |
| T2 | type-traits:64–69 | 六个常用 trait 的版本与作用 | 正确 | S2：`remove_cvref` `since=c++20`；S1：`decay` C++11；S10b：`enable_if` C++11；S10c：`conditional` C++11；S10：`is_same` C++11；S3：`void_t` `since=c++17`。「`int[3]` 变 `int*`」见 S1 规则与示例 `is_decay_equ<int[2], int*>` |
| T3 | type-traits:72 | `remove_cvref` C++20、`void_t` C++17、`decay`/`enable_if`/`conditional`/`is_same` C++11 | 正确 | 同 T1/T2：S2 的 `since=c++20`、S3 的 `header=type_traits since=c++17`、S10/S1/S10b/S10c 的 `since=c++11` |
| T4 | type-traits:78–79 | `remove_cvref_t<const int&>` 与 `decay_t<const int&>` 都是 `int` | 正确 | S2 示例：`static_assert(std::is_same_v<std::remove_cvref_t<const int&>, int>);`；S1 示例：`is_decay_equ<const int&, int>`；本机 `static_assert` 通过 |
| T5 | type-traits:81–82 | `remove_cvref_t<int[3]>` 是 `int[3]`；`decay_t<int[3]>` 是 `int*` | 正确 | S2 示例：`remove_cvref_t<const int[2]>` 为 `int[2]`（去顶层 cv、保留数组）；S1 规则：「If `T` is “array of `U`” or reference to it, the member typedef `type` is `U*`」+ 示例 `is_decay_equ<int[2], int*>`；本机 `static_assert(is_same_v<remove_cvref_t<int[3]>, int[3]>)` 通过 |
| T6 | type-traits:84–85 | `remove_cvref_t<int(int)>` 是 `int(int)`；`decay_t<int(int)>` 是 `int(*)(int)` | 正确 | S2 示例：`remove_cvref_t<int(int)>` 为 `int(int)`；S1 规则：「if `T` is a function type `F` or reference to one, the member typedef `type` is `std::add_pointer<F>::type`」+ 示例 `is_decay_equ<int(int), int(*)(int)>`；本机通过 |
| T7 | type-traits:88 | 「先去掉引用，再把数组变成指针、函数变成函数指针，最后去掉 cv 限定」 | **已改正** | S1 的三条规则：数组分支是 `U*`（元素 cv 保留，不去 cv）；函数分支是 `add_pointer<F>`；只有「其余」分支才 `remove_cv<remove_reference<T>::type>`。本机实测 `static_assert(is_same_v<decay_t<const int[3]>, const int*>)` **通过**，即 `const int[3]` 退化成 `const int*`，cv 没有被「最后去掉」。应把「最后去掉 cv」限定到非数组、非函数的分支。URL: https://en.cppreference.com/w/cpp/types/decay |
| T8 | type-traits:92–95 | 对比表：`remove_cvref` 保留数组/函数，`decay` 退化 | 正确 | S1/S2 的规则如上；本机五条 `static_assert`（T4–T6）全部通过。表里「想按值存一份参数 ✅ 得到可存储的类型」也符合 `decay` 的定位（S1 首句：等价于按值传参的转换） |
| T9 | type-traits:112 | `decay_t<const int*>` 是 `const int*`，`decay_t<int* const>` 是 `int*`；只去顶层 cv | 正确 | S1 第三条规则：`remove_cv<std::remove_reference<T>::type>::type`，`remove_cv` 只去顶层 cv。本机两条 `static_assert` 均通过；`const int*` 的顶层 cv 为空，故不变 |
| T10 | type-traits:117–121 | 用 `decltype(std::declval<T>().size())` 只求类型不求值，绕开「T 无默认构造」 | 正确 | S4：「In unevaluated context, this helper template converts any type `T` (which may be an incomplete type) to an expression of that type, making it possible to use member functions of T without the need to go through constructors.」 |
| T11 | type-traits:126–128 | `declval` 的声明是 `std::add_rvalue_reference_t<T> declval() noexcept;`，只有声明没有定义 | 正确 | S4 的 C++14 声明逐字为 `template<class T> std::add_rvalue_reference_t<T> declval() noexcept;`；同页：「is not required to be defined」 |
| T12 | type-traits:130 | 「真去调用它，链接期就会报未定义符号」 | **已改正** | S4：「`std::declval` can only be used in unevaluated contexts and is not required to be defined; it is an error to evaluate an expression that contains this function. Formally, the program is ill-formed if this function is odr-used.」标准只说 odr-use 即 ill-formed，不保证诊断形态。本机 libc++ 的 `__utility/declval.h` 直接 `static_assert(!__is_same(_Tp, _Tp), "std::declval can only be used in an unevaluated context...")`，是**编译期**报错；只有在实现只声明、不定义 `declval` 的情况下才会表现为链接期未定义符号（本机无 libstdc++，未实测该路径）。URL: https://en.cppreference.com/w/cpp/utility/declval |
| T13 | type-traits:132–134 | `declval<T>()` 返回 `T&&`；对 `&` 限定成员函数会失败，需 `declval<T&>()` | 正确 | S4：「The return type is `T&&` (reference collapsing rules apply) unless `T` is (possibly cv-qualified) `void`」。S20 的 ref-qualifier 规则：「lvalue ref-qualifier: the implicit object parameter has type lvalue reference to cv-qualified X」，且示例中 `S().f()` 走 `&&` 重载。本机 `struct S { int size() &; }; decltype(std::declval<S>().size())` 报错原文：「'this' argument to member function 'size' is an rvalue, but function has non-const lvalue ref-qualifier」 |
| T14 | type-traits:143–151 | `void_t` 检测成员的 `has_size` 写法 | 正确 | S3 的 Notes 给出同构写法（`has_type_member<T, std::void_t<typename T::type>>`）与表达式版（`std::void_t<decltype(++std::declval<T&>())>`）；本机把该段与 `has_size<std::vector<int>>`/`has_size<int>` 一起编译，`static_assert` 通过 |
| T15 | type-traits:154 | `void_t<...>` 恒为 `void`；参数表达式不合法时替换失败、偏特化被丢弃 | 正确 | S3：「Utility metafunction that maps a sequence of any types to the type `void`.」并说明用于 SFINAE；S26：「A substitution failure ... makes the corresponding partial specialization declaration ignored instead」 |
| T16 | type-traits:160–171 | detection idiom 的通用写法（自实现） | 正确（附命名提醒） | S21 的 TS 版本签名是 `template<template<class...> class Op, class... Args> using is_detected`，与本页 `is_detected<T, Op, void>` 的**参数顺序/形态不同**；本页自称「自己写一份」，实现本身可编译（本机实测通过）。建议把自定义名改成 `is_detected_impl` 或注明「与 TS 同名不同签名」，避免读者直接套 `std::experimental::is_detected` |
| T17 | type-traits:174 | `std::is_detected` 只在 Library Fundamentals TS 的 `std::experimental`，标准 `<type_traits>` 没有 | 正确 | S21：头文件为 `<experimental/type_traits>`，声明标注 `since=libfund_ts_2`；标准 `<type_traits>` 总览（T1 所引 header 页）中没有 `is_detected` |
| T18 | type-traits:183–186 | `concept HasSize = requires(T t) { t.size(); };` | 正确 | S7：concept 的定义形式为 `template<...> concept name = constraint-expression;`，「A concept is a named set of requirements」；S6 的 simple requirement：`expression;`「A simple requirement asserts that `expression` is valid.」；`requires(T t)` 的参数列表写法见 S6 Syntax 2 |
| T19 | type-traits:189–196 | `requires` 四种要求：简单/类型/复合/嵌套 | 正确 | S6 的 `requirement-seq` 原文逐项列出：simple requirement、type requirement、compound requirement、nested requirement；四节定义分别为「asserts that `expression` is valid」「asserts that the type named by `type-name` is valid ... verify that a certain named nested type exists」「asserts properties of `expression` ... `decltype((expression))` must satisfy the constraint」「can be used to specify additional constraints」。表里的四个例子与四种形式一一对应 |
| T20 | type-traits:235–245 | 模板之外，被丢弃的语句仍被完整检查（`int* p = i;` 照样报错） | 正确 | S5 原文：「Outside a template, a discarded statement is fully checked. `if constexpr` is not a substitute for the `#if` preprocessing directive」，其示例与本页第 239–244 行逐字同构。本机编译一个同构的非模板函数，报 `cannot initialize a variable of type 'int *' with an lvalue of type 'int'` |
| T21 | type-traits:260 | 被丢弃分支不能对所有特化都非法；`static_assert(false)` 在 CWG 2518 之前是坑 | 正确 | S5：「The discarded statement cannot be ill-formed for every possible specialization」，示例注释逐字为 `static_assert(false, "Must be arithmetic"); // ill-formed before CWG2518`，并给出 `dependent_false_v<T>` 的 workaround。本机 clang 23（C++23）对模板内 `else { static_assert(false); }` 编译通过，说明 CWG 2518 已生效；对非模板版本仍报错（见 T20） |
| T22 | type-traits:281 | GCC `-ftemplate-backtrace-limit` 默认 10 条 | 正确 | S11：「`-ftemplate-backtrace-limit=n` — Set the maximum number of template instantiation notes for a single warning or error to n. The default value is 10.」 |
| T23 | type-traits:284 | `<type_traits>` 在 freestanding 里「全量提供、自 C++11 起」，所以 MCU 上没有兼容性风险 | **已改正** | 前半有据、后半被原文反驳。S8 的表：`type_traits` 行标 `since=c++11`，Freestanding 列为 `All`（表前说明：部分 freestanding 头才只提供一部分实体），故「全量提供」成立。但 S8 的 Notes 明说：「Some compiler vendors may not fully support freestanding implementation. For example, GCC libstdc++ has had implementation and build issues before version 13, while LLVM libcxx and MSVC STL do not support freestanding.」→「没有兼容性风险」不成立，至少 libc++/MSVC STL 在 freestanding 下不可用。URL: https://en.cppreference.com/w/cpp/freestanding |
| T24 | type-traits:292–300 | `dma_frame` 三个 `uint8_t` 成员，`sizeof==34`、无填充 | 正确 | 本机实测：`static_assert(sizeof(dma_frame)==34)`、`offsetof(payload)==2` 通过；成员全是 1 字节对齐类型，结构与对齐均为 1，故确实没有填充 |
| T25 | type-traits:303 | 换成 `std::uint16_t len` 后「多数 ABI 会在**它后面**补 1 字节填充」，`sizeof` 变 36 | **已改正** | `sizeof==36` 的数值正确，但填充位置说反了。本机实测 `dma_frame16`：`sizeof==36`、`offsetof(len)==2`、`offsetof(payload)==4` → 填充字节在 `header` 与 `len` 之间（`len` 的**前面**），`len` 之后（`payload` 起点 4）没有额外填充。应改为「在 `len` 前面、`header` 之后补 1 字节」 |
| T26 | type-traits:315–318 | `conjunction` 里用 `std::bool_constant<(sizeof(T) <= 16)>` 能否编过、写全 `std::bool_constant` 是否正确 | 正确 | S9 的模板参数要求：「every template argument `Bi` for which `Bi::value` is instantiated must be usable as a base class and define member `value` that is convertible to `bool`」；`bool_constant` 是 `integral_constant<bool, B>` 的别名（S10d，`since=c++17`），可作基类且有 `value`。本机把该 `is_small_pod` 整段编译，`static_assert(is_small_pod<std::uint32_t>::value)` 与 `!is_small_pod<virtual_frame>` 均通过；写全 `std::bool_constant` 是正确的（`bool_constant` 在 C++17 起才存在，本段用 `conjunction` 本身就是 C++17 语境） |
| T27 | type-traits:329–333 | `conjunction` 从左到右短路；`disjunction` 短路；`A::value && B::value` 会实例化两边 | 正确 | S9：「Conjunction is short-circuiting: if there is a template type argument `Bi` with `bool(Bi::value) == false`, then instantiating `conjunction<B1, ..., BN>::value` does not require the instantiation of `Bj::value` for `j > i`.」S9b 对 `disjunction` 给出对称原文。S9 的 Notes 还明确把 `conjunction` 与折叠表达式对比：「a fold expression, like `(... && Bs::value)`, instantiates every `B` in `Bs`」→ 表里「`&&` 会实例化两边」成立 |
| T28 | type-traits:335 | 后面的 trait 若对某些类型是硬错误，短路是它能编过的原因 | 正确（附精确化） | S9 的 Notes：「This is particularly useful if the later type is expensive to instantiate or can cause a hard error when instantiated with the wrong type.」本机实测：`conjunction<is_integral<float>, get_value_type<int>>` 中 `get_value_type<int>`（体内取 `T::value_type`）**没有**被实例化，编译通过。精确化：硬错误必须发生在后一个 trait 的**实例化**里；若后面的实参是别名模板（如 `typename T::value_type` 直接写成 alias），在形成模板实参时就会替换，短路保护不到 |
| T29 | type-traits:341–366 | 验证段的各条 `static_assert` | 正确 | 本机把该段（含 `remove_cvref_t<const int&>`、`decay_t<int[3]>`、`remove_cvref_t<int[3]>`、`decay_t<int(int)>`、`decay_t<const int*>`、`decay_t<int* const>`、`conditional_t`、`word_t`、`only_int(42)`）整段编译，全部通过。S1/S2 的示例与规则逐条对应 |
| T30 | type-traits:380 | 坑表：「`enable_if` 写在返回类型上」→「两个重载只差返回类型不合法」 | **已改正** | S10b 的 Notes 指出真正的常见错误是「two function templates that differ only in their default template arguments ... treated as redeclarations of the same function template」；而返回类型是函数模板签名的一部分（S18：「The signature of a function template contains the name, parameter-type-list, return type...」），把 `enable_if` 放返回类型是 S10b 自己示例里的合法写法。本机实测：两个只在返回类型上用 `enable_if_t<...>` 的 `constexpr` 函数模板编译通过；只差默认模板实参的版本报 `template parameter redefines default argument`。应把「原因」改成默认模板实参不参与函数模板等价；「解决」保留「放到非类型模板参数/参数类型」 |
| T31 | type-traits:384–391 | 「`decltype(x)` 对具名变量给出的是带引用和 cv 的类型」 | **已改正** | S19 原文：「If the argument is an unparenthesized id-expression or an unparenthesized class member access expression, then `decltype` yields the type of the entity named by this expression.」以及「if the name of an object is parenthesized, it is treated as an ordinary lvalue expression, thus `decltype(x)` and `decltype((x))` are often different types.」→ 具名变量的 `decltype(x)` **不加引用**（声明是 `const int&` 时才是引用，因为声明类型本身就是引用）；只有 `decltype((x))` 才一定产生左值引用。本机 `int i; static_assert(is_same_v<decltype(i), int>)` 通过。应改为「`decltype(x)` 给声明类型（含声明时的 cv，不加引用）；`decltype((x))` 给左值引用」，示例改用 `decltype((x))` |
| T32 | type-traits:393–395 | SFINAE 只保护立即上下文；进入函数体/类定义内部就是硬错误 | 正确 | S26：「Only the failures in the types and expressions in the immediate context of the function type or its template parameter types ... are SFINAE errors. If the evaluation of a substituted type/expression causes a side-effect such as instantiation of some template specialization ... errors in those side-effects are treated as hard errors.」 |
| T33 | type-traits:410 | 自检：「知道 `<type_traits>` 在 freestanding 实现里是全量提供的」 | 正确 | S8 表中 `type_traits` 的 Freestanding 列为 `All`、标注 `since=c++11`，与「全量提供」一致。建议在措辞上加「标准要求」四字（实现支持程度另见 T23 的 Notes） |

---

## 二、`docs/software/cpp/templates-04.mdx`（450 行）

| 序号 | 文件:行号 | claim 摘要 | 结论 | 证据原文与 URL |
| --- | --- | --- | --- | --- |
| C1 | templates-04:24 | 每个对象多一个 vptr：32 位 4 字节、64 位 8 字节 | **无法核实（建议降级）** | S22 全页只讲 virtual 的语义与动态分派，**没有** vptr 的大小或布局规定；GCC 手册的 C++ 方言页也没有 vtable/vptr 布局条文。这是 ABI 细节（Itanium C++ ABI / MSVC ABI），本次抓取 Itanium ABI 页因 HTML 无法安全转文本而未取得原文。本机实测：`struct VCircle { virtual ~VCircle() = default; double r_; };` 在 x86_64 上 `sizeof(VCircle)==16`（8 字节 vptr + 8 字节 double），支持「64 位多 8 字节」的经验说法。建议口径：「在 Itanium/MSVC 等常见 ABI 上，32 位多 4 字节、64 位多 8 字节（标准不规定）」 |
| C2 | templates-04:25 | 「调用是间接跳转；编译器无法内联，也难做常量传播」 | **已改正** | S22 只说 virtual call 是动态分派（「a call to an overridden virtual function would invoke the behavior defined in the derived class」），没有「无法内联」的规范语句。本机 `clang++ -O2 -S` 对已知动态类型的 `D d; B& b = d; return b.f();` 直接输出 `movl $2, %eax; retq`（去虚化并常量折叠）。应改为「通常无法内联；但当动态类型可知或开启 LTO/去虚化时仍可内联、常量传播」 |
| C3 | templates-04:26 | 每个多态类一张 vtable；每个虚函数一个指针，外加 RTTI 指针 | **无法核实（建议降级）** | S22 未规定 vtable 的布局或「每类一张」；C++ 标准不规定。实际依据是 Itanium C++ ABI（vtable 含虚函数槽位，负索引处放 offset-to-top 与 typeinfo 指针）或 MSVC ABI，本次未取得 Itanium 页原文（HTML 转换失败）。本机 `sizeof(VCircle)==16` 只能证明存在 vptr 且占 8 字节，不能证明 vtable 的槽位结构。建议口径：「在 Itanium/MSVC 等常见 ABI 上，每个多态类一张 vtable，表内每个虚函数一个指针，并带 RTTI 指针」 |
| C4 | templates-04:27 | `-fno-rtti` 时部分能力不可用 | 正确 | S11：「`-fno-rtti` — Disable generation of information about every class with virtual functions for use by the C++ run-time type identification features (`dynamic_cast` and `typeid`). ... The `dynamic_cast` operator can still be used for casts that do not require run-time type information, i.e. casts to `void *` or to unambiguous base classes.」与「部分能力不可用」一致 |
| C5 | templates-04:29 | CRTP 零运行时开销：静态 `static_cast` 后直接调用，能内联、能常量折叠、不需要 vptr | 正确 | S12 的 CRTP 定义与示例即 `static_cast<Derived*>(this)->impl()`；本机把整页第一个程序编译运行，`sizeof(Circle)=8`、`sizeof(Square)=8`，输出与页面一致，说明没有 vptr。附注：空基类优化是各 ABI 的事实实现，标准并不强制「空基类一定 0 字节」，但 GCC/Clang/MSVC 都做 |
| C6 | templates-04:78–85 | 程序输出 `12.57`、`9.00`、`sizeof(Circle)=8`、`sizeof(Square)=8` | 正确 | 本机原样编译运行该段，输出逐字一致：`shape with area 12.57` / `shape with area 9.00` / `sizeof(Circle) = 8   (无 vptr！)` / `sizeof(Square) = 8` |
| C7 | templates-04:87 | `sizeof(Circle)==8`；若用虚函数，64 位上是 16 字节 | 正确 | 本机：`sizeof(Circle)==8`、`sizeof(Circle)==sizeof(double)` 均通过；对照 `struct VCircle { virtual ~VCircle()=default; double r_; }` 的 `sizeof==16`，与「vptr + double」相符（x86_64） |
| C8 | templates-04:103–104 | 派生类没实现 `area_impl` 时，报「没有名为 area_impl 的成员」 | 正确 | 本机 `struct D : B<D> {}` 调用 `B::f()`（体内 `static_cast<D*>(this)->impl()`）报错原文：「no member named 'impl' in 'D'」，与页面描述同型（页面用的是 `area_impl`） |
| C9 | templates-04:108 | `static_cast` 基类→派生类要求派生类完整；「在 Derived 的定义内部就实例化基类的成员函数会编不过」 | **已改正** | 第一句有据，第二句过宽且与下一行自相矛盾。S14：基类到派生类的引用/指针转换条件明确写「`Derived` is a complete class type」。但本机 `template<class D> struct B { void f(){ static_cast<D*>(this)->impl(); } }; struct D : B<D> { D(){ f(); } void impl(){} };` **编译通过**——构造函数体是 complete-class context，此时 `D` 已完整。会编不过的是类作用域里的实例化：`struct D : B<D> { static constexpr D* p = B<D>::make(nullptr); };` 报「static_cast from 'B<D> *' to 'D *' ... 'D' is incomplete」。应把「在 Derived 的定义内部」改成「在 Derived 仍不完整的上下文（基类列表、类作用域的静态数据成员初始化器、成员声明类型）里」 |
| C10 | templates-04:109 | 构造/析构里调用 CRTP 接口能编过，但读到未初始化/已释放的值，「这是逻辑错误」 | **已改正** | 行为描述对，定性偏轻且与第 413 行坑表「未定义行为」不一致。S25：「Every other use of an indeterminate value is undefined behavior.」（并注明 C++26 起自动存储期的未初始化读为 erroneous behavior，仍是错误）；析构期间读已销毁成员同样是 UB。应把「这是逻辑错误」改成「读未初始化成员是未定义行为，编译器不会拦你」，使第 109 与第 413 行一致 |
| C11 | templates-04:118–134 | C++23 deducing this 的 CRTP 对照写法，与 cppreference CRTP 页一致 | 正确 | S12 的 C++23 分支逐字为：`struct Base { void name(this auto&& self) { self.impl(); } protected: Base() = default; }; class D1 : public Base { friend class Base; void impl() { /* ... */ } };`——与页面第 121–132 行完全一致（页面的注释除外） |
| C12 | templates-04:158 | `std::enable_shared_from_this` 与 `std::ranges::view_interface` 是 CRTP 形状，cppreference CRTP 页列在 See also | 正确 | S12 的 See also 确实列出 `enable_shared_from_this` 与 `view_interface`；S24 正文直接写「`view_interface` is typically used with CRTP」并给 `class my_view : public std::ranges::view_interface<my_view>`；S23 的声明是 `template<class T> class enable_shared_from_this;`，示例为 `class Good : public std::enable_shared_from_this<Good>`，结构同 CRTP |
| C13 | templates-04:242 | 模板要在实例化点看到完整定义，所以几乎只能放头文件 | 正确 | S18：「When code refers to a function in context that requires the function definition to exist ... implicit instantiation occurs.」；S17：「If a class template has been declared, but not defined, at the point of instantiation, the instantiation yields an incomplete class type.」 |
| C14 | templates-04:250–256 | `template void foo<int>(int);` 显式实例化 + 其它 TU 的 `extern template void foo<int>(int);` | 正确 | S18 的显式实例化语法 1/3 即 `template return-type name<argument-list>(parameter-list);` 与 `extern template ...`；S17：「An explicit instantiation declaration (an extern template) skips implicit instantiation step: the code that would otherwise cause an implicit instantiation instead uses the explicit instantiation definition provided elsewhere」 |
| C15 | templates-04:265–267 | 写了 `extern template` 却没有显式实例化，链接期报未定义符号；要成对写 | 正确 | S17 同句括号内原文：「(resulting in link errors if no such instantiation exists)」；S18 亦：「An explicit instantiation declaration (an extern template) prevents implicit instantiations: the code that would otherwise cause an implicit instantiation has to use the explicit instantiation definition provided somewhere else in the program.」 |
| C16 | templates-04:271–278 | 依赖类型要加 `typename` | 正确 | S15：「a name that is not a member of the current instantiation and is dependent on a template parameter is not considered to be a type unless the keyword `typename` is used or unless it was already established as a type name」 |
| C17 | templates-04:285 | 调用依赖模板的成员模板要加 `template` | 正确 | S15：「a dependent name that is not a member of the current instantiation is not considered to be a template name unless the disambiguation keyword `template` is used」，示例 `s.foo<T>();` error、`s.template foo<T>();` OK |
| C18 | templates-04:291–303 | 派生类模板访问依赖基类成员要加 `this->` 或限定名，否则普通查找找不到 | 正确 | S16：「In any case, if a base class depends on a template parameter, its scope is not examined by unqualified name lookup (neither at the point of definition nor at the point of instantiation).」；S20 亦：「This does not occur in template definition context, so a name may have to be prefixed with `this->` explicitly to become dependent.」 |
| C19 | templates-04:312 | C++20 起部分场合可以省略 `typename` | 正确 | S15 的 `since=c++20` 段落：「In some contexts, only type names can validly appear. In these contexts, a dependent qualified name ... is assumed to name a type and no `typename` is required」，并列出 decl-specifier、new、alias、trailing return、`static_cast` 等场合 |
| C20 | templates-04:335 | GCC `-ftemplate-depth`：标准建议不超过 17（C++11 改 1024），默认 900，原因栈空间 | 正确 | S11 逐字：「`-ftemplate-depth=n` — Set the maximum instantiation depth for template classes to n. A limit on the template instantiation depth is needed to detect endless recursions during template class instantiation. ANSI/ISO C++ conforming programs must not rely on a maximum depth greater than 17 (changed to 1024 in C++11). The default value is 900, as the compiler can run out of stack space before hitting 1024 in some situations.」 |
| C21 | templates-04:349–353 | `(xs + ...)` 空包编不过；`(xs + ... + 0)` 空包得 0 | 正确（措辞可精确化） | S13：「When a unary fold is used with a pack expansion of length zero, only the following operators are allowed: Logical AND (`&&`). The value for the empty pack is `true`. Logical OR (`\|\|`). The value for the empty pack is `false`. The comma operator (`,`). The value for the empty pack is `void()`.」`+` 不在允许列表，故一元空包非法；二元折叠 `(E op ... op I)` 展开为 `I`（S13 Explanation 4），故 `(xs + ... + 0)` 空包得 0。页面「无法推导」不是准确机制（是标准不允许，而非推导失败），建议改为「空包一元折叠只允许 `&&`/`\|\|`/`,`」 |
| C22 | templates-04:379–384 | 注释「沿用上文的 Shape<Derived> 基类；这里只补一个不成员初始化的最小版本」；重复定义 `class Circle` | **已改正** | 两处问题都有实测：把第 375–395 行**单独**编译 → `error: no template named 'Shape'`（依赖上文）；把第一段的 `Shape`/`Circle`（第 31–52 行）与第 375–395 行**接在同一 TU** 编译 → `error: redefinition of 'Circle'`（第 47 行已定义）。另注释「不成员初始化」与代码 `double r_ = 1.0;`（默认成员初始化器）矛盾，属笔误。应改：注释写「不写构造函数、用默认成员初始化的最小版本」，类名改 `Circle2`（断言同步），并注明本段须接在上文 `Shape` 之后，或把断言并进第一个程序 |
| C23 | templates-04:387–394 | `!is_polymorphic_v<Circle>`、`!is_polymorphic_v<Shape<Circle>>`、`sizeof(Circle)==sizeof(double)`、`decltype(declval<Circle>().area())` 为 `double` | 正确 | 本机把这四条断言放在含 `Shape` 与 `Circle` 的 TU 里编译，全部通过。S14/S12 支持 `static_cast` 的静态多态用法；`Shape` 无虚函数故 `is_polymorphic` 为假 |
| C24 | templates-04:397 | 若给 `Shape` 加 `virtual`，第一条断言立刻失败 | 正确 | 逻辑与实测相符：`Shape<Circle>` 一旦有虚函数，`Circle` 即多态类型，`is_polymorphic_v<Circle>` 为真，`!...` 断言失败；对照 `VCircle` 的 `sizeof` 为 16 也说明 vptr 会进来 |
| C25 | templates-04:413 | 坑表：「在构造函数里调 CRTP 接口 → 未定义行为」 | 正确 | S25：「Every other use of an indeterminate value is undefined behavior.」；构造期间派生类成员尚未初始化，读它是 UB，与坑表一致。修好第 109 行后两处口径统一（若想覆盖 C++26，可写「未定义行为（C++26 起对自动存储期的未初始化读为 erroneous behavior）」） |

---

## 三、必须改的具体位置（行号 + 原文 → 建议改法）

### type-traits-in-practice.mdx

1. **第 88 行**（`decay` 算法描述）
   - 原文：「先去掉引用，再把数组变成指针、函数变成函数指针，最后去掉 cv 限定。」
   - 改为：「先去掉引用；若结果是数组 `U[N]`，变成 `U*`（元素类型的 cv 保留，例如 `decay_t<const int[3]>` 是 `const int*`）；若是函数类型 `F`，变成 `F*`；否则去掉顶层 cv。」
   - 理由：S1 的数组分支是 `U*`，本机实测 `decay_t<const int[3]>` 为 `const int*`；「最后去 cv」只适用于其余分支，照原文会与第 112 行的「只去顶层 cv」冲突。

2. **第 130 行**（`declval` 求值后果）
   - 原文：「真去调用它，链接期就会报未定义符号。」
   - 改为：「标准规定在求值上下文里 odr-use 它是 ill-formed（不要求诊断）：只声明不定义的实现（如 libstdc++）通常表现为链接期未定义符号，libc++ 则在编译期用 `static_assert` 直接拦下。」
   - 理由：S4 原文为「it is an error to evaluate ... Formally, the program is ill-formed if this function is odr-used」；本机 libc++ 是编译期报错，原文把实现表现写成了普遍规律。

3. **第 284 行**（freestanding 的结论）
   - 原文：「所以 MCU 上用它没有兼容性风险；反过来，`<typeinfo>`、`<exception>` 之类要慎用……」
   - 改为：「所以标准层面可以在 MCU 上用；但实现支持程度不一——cppreference 明说 LLVM libc++ 与 MSVC STL 不支持 freestanding、GCC libstdc++ 13 之前有实现与构建问题，用前先确认工具链。反过来，`<typeinfo>`、`<exception>` 之类要慎用……」
   - 理由：S8 的 Notes 直接反驳「没有兼容性风险」；「全量提供、自 C++11 起」本身有据（表中 `All`），保留即可。第 410 行自检可保持，或加「标准要求」四字。

4. **第 303 行**（`uint16_t` 版的填充位置）
   - 原文：「多数 ABI 会在它后面补 1 字节填充，`sizeof` 变成 36」
   - 改为：「多数 ABI 会在 `header` 与 `len` 之间补 1 字节填充（`len` 的偏移从 1 变 2），`sizeof` 变成 36」
   - 理由：本机 `offsetof(dma_frame16, len)==2`、`offsetof(payload)==4`、`sizeof==36`，填充在 `len` 之前；`sizeof==36` 的结论不用改。

5. **第 380 行**（常见坑表 enable_if 一行）
   - 原文：「`enable_if` 写在返回类型上 \| 两个重载只差返回类型不合法 \| 放到模板参数或参数类型里」
   - 改为：「两条重载只差默认模板实参 \| 默认模板实参不参与函数模板等价，两条声明是同一模板的重声明 \| 把条件放进返回类型/参数类型，或改用非类型模板参数 `enable_if_t<cond, bool> = true`」
   - 理由：S10b 的 Notes 指出真正坑是「differ only in their default template arguments ... treated as redeclarations」；S18 说明函数模板签名含返回类型，返回类型上的 `enable_if` 是 S10b 自己示例里的合法写法；本机两种写法实测（返回类型版通过、默认实参版报 `template parameter redefines default argument`）。

6. **第 384–391 行**（`decltype` 危险框）
   - 原文：「`decltype(x)` 对具名变量给出的是「带引用和 cv 的类型」。这是模板代码里最常见的假阴性……」
   - 改为：「`decltype(x)` 对具名变量给出的是**声明类型**（含声明时的 cv，但不额外加引用）；`decltype((x))` 才给出左值引用。所以比较类型时，若 `x` 可能是引用，先 `remove_cvref`，或改用 `decltype((x))`。」
   - 示例同步改为：`static_assert(std::is_same_v<decltype((x)), int&>);`（或保留 `remove_cvref_t<decltype(x)>` 但把解释改对）。
   - 理由：S19 原文「`decltype` yields the type of the entity named」+「`decltype(x)` and `decltype((x))` are often different types」；本机 `int i; decltype(i)` 为 `int`。

### templates-04.mdx

7. **第 25 行**（虚函数代价表「间接跳转」一行）
   - 原文：「编译器无法内联，也难做常量传播」
   - 改为：「通常无法内联，也难做常量传播；但在动态类型可知或开启 LTO/去虚化时仍可内联、常量折叠」
   - 理由：S22 只规定动态分派，没有「不可内联」的规范语句；本机 `-O2` 把已知动态类型的 `b.f()` 折叠成 `movl $2, %eax; retq`，绝对化的「无法」不成立。

8. **第 108 行**（static_cast 与完整类型）
   - 原文：「所以在 `Derived` 的定义内部就实例化基类的成员函数会编不过。」
   - 改为：「注意：`Derived` 的成员函数体（含构造/析构函数）与默认成员初始化器属于 complete-class context，在那里调用 CRTP 接口是合法的；会编不过的是在 `Derived` 仍不完整的上下文（基类列表、类作用域的静态数据成员初始化器、成员声明类型）里实例化基类成员函数。」
   - 理由：S14 只要求转换点 `Derived` 完整；本机构造函数体内调用**编译通过**，类作用域静态初始化器版本报 `'D' is incomplete`。原文还与第 109 行「构造函数里调用能编过」自相矛盾。

9. **第 109 行**（构造/析构里调用 CRTP 接口的定性）
   - 原文：「这是逻辑错误，编译器不会拦你。」
   - 改为：「读未初始化的成员是**未定义行为**，编译器不会拦你。」
   - 理由：S25「Every other use of an indeterminate value is undefined behavior」；第 413 行坑表已写「未定义行为」，改后两处一致。若要覆盖 C++26，可补「C++26 起自动存储期的未初始化读为 erroneous behavior」。

10. **第 379–384 行**（验证段的注释与重复定义）
    - 原文：「`/* 沿用上文的 Shape<Derived> 基类；这里只补一个不成员初始化的最小版本 */`」+ `class Circle : public Shape<Circle> { ... };`
    - 改为：「`/* 沿用上文的 Shape<Derived>；下面是不写构造函数、用默认成员初始化的最小版本。为避免与上文的 Circle 重名，这里叫 Circle2；本段需接在上文 Shape 定义之后编译。 */`」+ `class Circle2 : public Shape<Circle2> { double r_ = 1.0; ... };`，后面四条 `static_assert` 同步改用 `Circle2`。
    - 理由：本机单独编译该段报 `no template named 'Shape'`，接在第一段后报 `redefinition of 'Circle'`；「不成员初始化」与 `double r_ = 1.0;` 矛盾，是笔误。

### 无法核实、建议降级（不是硬错误，但不应写成标准保证）

11. **第 24 行**（vptr 4/8 字节）：建议加「在常见 ABI（Itanium/MSVC）上，标准不规定」。实测 64 位 `sizeof(VCircle)==16` 支持经验值，但 S22 与 GCC 手册都没有该规定。
12. **第 26 行**（每类一张 vtable、RTTI 指针）：同上，建议加「Itanium/MSVC ABI」限定；「每个虚函数一个指针、带 RTTI 指针」是 ABI 的 vtable 结构，不是 C++ 标准条文。

---

## 四、复现与实测记录

实测源码目录：`_ops/tmp-verify-024/`。关键命令与结果：

| 文件 | 命令 | 结果 |
| --- | --- | --- |
| `tt.cpp` | `clang++ -std=c++23 -fsyntax-only tt.cpp` | exit 0（decay/remove_cvref 五项、`bool_constant` conjunction、`sizeof(dma_frame)==34`、`offsetof(payload)==2`、`sizeof(dma_frame16)==36`、`offsetof(len)==2` 全过） |
| `crtp.cpp` | `clang++ -std=c++23 -fsyntax-only crtp.cpp` | exit 0（`sizeof(Circle)==8`、`is_polymorphic` 为假、`declval<Circle>().area()` 为 `double`、`sizeof(VCircle)==16`） |
| `page_crtp_full.cpp` | 编译并运行 | 输出与页面第 81–84 行逐字一致 |
| `declval_ref.cpp` | `clang++ -std=c++23 -fsyntax-only` | exit 1：`'this' argument ... is an rvalue, but function has non-const lvalue ref-qualifier` |
| `declval_eval.cpp` | 编译 | exit 1：libc++ `static_assert`「std::declval can only be used in an unevaluated context」 |
| `if_constexpr.cpp` | 编译 | exit 1，且只报非模板 `g()` 的 `int* p = i`（模板内 `static_assert(false)` 已因 CWG2518 放行） |
| `if_constexpr_cwg2518.cpp` | 编译 | exit 0 |
| `conj.cpp` | 编译 | exit 0（`conjunction<is_integral<float>, get_value_type<int>>` 短路，未实例化后者） |
| `enable_if_return2.cpp` | 编译 | exit 0（只在返回类型上用 enable_if 的两个函数模板合法） |
| `g_defaultarg.cpp` | 编译 | exit 1：「template parameter redefines default argument」 |
| `has_size.cpp` | 编译 | exit 0（`has_size` 与 detection idiom 两段均可编译） |
| `decay_const_array.cpp` | 编译 | exit 0（`decay_t<const int[3]>` 为 `const int*`） |
| `crtp_ctor.cpp` | 编译 | exit 0（构造函数体内调用 CRTP 接口合法） |
| `crtp_incomplete2.cpp` | 编译 | exit 1：「'D' is incomplete」（类作用域静态初始化器） |
| `page_block2_standalone.cpp` | 编译 | exit 1：`no template named 'Shape'` |
| `page_blocks_combined.cpp` | 编译 | exit 1：`redefinition of 'Circle'` |
| `devirt.cpp` | `clang++ -O2 -S` | `g()` 编译为 `movl $2, %eax; retq`（去虚化 + 常量折叠） |

---

## 五、结论

- 两页的**数值与版本结论基本可靠**：trait 起始标准、decay/remove_cvref 的五个结果、`remove_cvref_t<int[3]>`、`sizeof` 三处、GCC 两个选项的默认值、折叠空包规则、`extern template` 的链接后果，全部有原文或实测支撑。
- 需要动笔的集中在 **10 条表述性错误/自相矛盾 + 2 条无标准依据的降级**；其中对读者影响最大的是：第 390 行的 `decltype(x)`（经典误解）、第 284 行的 freestanding「无风险」（嵌入式选型会踩）、第 88 行的 decay 去 cv（与第 112 行冲突）、第 108/109 行的 CRTP 构造期定性（页内两处打架）、第 379–384 行的重复定义（代码块无法编译）。
- 以上均未改动任何 `docs/` 文件；建议由写作线按本文件的「必须改」逐条落地后，再跑一次第 375–395 行的代码块验证。
