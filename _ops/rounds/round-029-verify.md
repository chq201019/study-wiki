# 第 29 轮校验线 V：逐条结论

本步只改 round-029.json 分给校验线的 4 页；未动 sidebars.ts，未改 E1/E2/Q 页，未改 wiki_state.json。
行数口径与 gate 一致（frontmatter 之后非空行）。

## 0. 汇总

| 页面 | 改前行数 | 改后行数 | 断言数 | 正确 | 已改正 | 无法核实并降级 |
| --- | --- | --- | --- | --- | --- | --- |
| docs/course/l0-basics/c-lang-06-pointer.mdx | 413 | 415 | 48 | 43 | 5 | 0 |
| docs/course/l0-basics/c-lang-07-struct.mdx | 361 | 362 | 50 | 46 | 4 | 0 |
| docs/course/l0-basics/c-lang-08-bit.mdx | 290 | 290 | 50 | 47 | 3 | 0 |
| docs/hardware/stepper/01-driver-microstep.mdx | 328 | 328 | 53 | 48 | 5 | 0 |
| **合计** |  |  | **201** | **184** | **17** | **0** |

来源缩写（全部实测 200，见第 5 节）：

- **CPP-STRING / CPP-ARRAY / CPP-PTR / CPP-STRUCT / CPP-BIT / CPP-UNION / CPP-OFFSET / CPP-VOL / CPP-PREC / CPP-ARITH / CPP-CONV / CPP-QSORT / CPP-BEHAV / CPP-FPRINTF**：cppreference C 语言对应条目（URL 见第 5 节）
- **GCC-WARN / GCC-ATTR / GCC-PRAGMA**：GCC 15 手册 Warning Options、Common Attributes、Structure-Layout Pragmas
- **CLANG-DIAG**：Clang Diagnostics Reference
- **ESPWIFI**：ESP-IDF《Wi-Fi 编程指南》
- **RFC1952**：RFC 1952 GZIP file format specification
- **A4988**：Allegro 4988-DS Rev. 8；**DRV8825**：TI SLVSA73F；**TMC2209**：ADI/Trinamic Rev. 1.09

本机环境：clang 23.1.1（llvm-mingw，x86-64）；`clang -target armv7m-none-eabi -ffreestanding` 交叉核对 32 位布局；三份数据手册用 pdftotext 提取正文，TMC2209 13.1 时序表另渲染 PDF 第 63 页逐格核对。

## 1. c-lang-06-pointer.mdx（48 条）

| # | 断言（摘要） | 证据 | 结论 |
| --- | --- | --- | --- |
| 1 | `char a[] = "abc"` 把字面量复制进数组，可改 | CPP-STRING：`char a[] = "Hello"; a[1] = 'M'; // OK` | 正确 |
| 2 | 字符串字面量类型含结束符，通常放 `.rodata`，修改是 UB | CPP-STRING 原文（本页 7.1 引文逐字一致） | 正确 |
| 3 | `char *p = "abc"; p[0] = 'X';` 语法合法、运行 UB | CPP-STRING 示例 | 正确 |
| 4 | `-Wwrite-strings` 下 clang 报 `initializing 'char *' ... discards qualifiers` | 本机 clang 23.1.1 `-Wall -Wextra -Wwrite-strings` 实测原文 | 正确 |
| 5 | `strlen` 数到 `\0`、O(n)，结束符不计长度 | 标准语义；本机 `strlen("abc")=3` | 正确 |
| 6 | `strcmp` 返回 0 表示相等，正负只表示大小 | C 标准 `strcmp` 返回值约定 | 正确 |
| 7 | `strlen("abc")=3` 而 `sizeof("abc")=4` | 本机实测 3 / 4 | 正确 |
| 8 | 指针大小随地址宽度：x86-64 为 8，32 位 ARM 为 4 | 本机 8；`-target armv7m-none-eabi` 下 `sizeof(void*)=4` | 正确 |
| 9 | 32 位 ARM 上 `_Static_assert(sizeof(void*) == 4)` 通过，64 位 PC 上失败 | 本机交叉编译 exit 0；x86-64 为 8 | 正确 |
| 10 | `strncpy` 在 count 用尽且源更长时不补 `\0` | CPP-STRNCPY 原文逐字一致 | 正确 |
| 11 | `strncpy(dst,"hello",3)` 后 `dst[3]` 仍是 `'#'`（35） | 本机实测 `[hel#####] dst[3]=35` | 正确 |
| 12 | 用 `strncpy` 必须手动写 `dst[cap-1]='\0'` | CPP-STRNCPY 的未终止条件 | 正确 |
| 13 | `snprintf` 返回值是"忽略 bufsz 时本应写入"的长度 | CPP-FPRINTF 第 4 条原文 | 正确 |
| 14 | `snprintf(b,8,"%s","0123456789")` 返回 10、`strlen(b)=7` | 本机实测 10 / 7 | 正确 |
| 15 | `snprintf` 在 `bufsz>0` 时一定补 `\0`、不越界 | CPP-FPRINTF 返回值说明 | 正确 |
| 16 | `strncat` 最多写 `count+1` 字节且一定补 `\0` | CPP-STRNCAT 原文逐字一致 | 正确 |
| 17 | 四函数"最多写多少 / 是否补 0"对照表 | CPP-STRNCPY / STRNCAT / FPRINTF + 本机实测 | 正确 |
| 18 | `copy_name()` 以返回值判断截断，small=0、big=1 | 本机实测 `small: 0 [firmwar]` / `big: 1 [firmware]` | 正确 |
| 19 | `%.*s` 用"长度 + 指针"切片，不产生临时拷贝 | 本机实测 `key=[baud] value=[115200]` | 正确 |
| 20 | `strtol` 第二个参数是 `char **endptr` | 标准签名；本机实测剩余 `"xyz"` | 正确 |
| 21 | `&x` 取地址、`*p` 顺地址取值 | C 语言语义 | 正确 |
| 22 | `int* p, q;` 只有 p 是指针 | C 声明符规则 | 正确 |
| 23 | 通过 `*p` 改值改的是 x 本尊 | 本机实测 x=100、*p=50 | 正确 |
| 24 | 传指针让函数改调用方变量；传值只改副本 | 本机实测 10 / 11 | 正确 |
| 25 | 大结构体按值传参整包复制，传指针只递地址 | C 语言语义 | 正确 |
| 26 | swap 三步轨迹表（3/8 → 8/3） | 逐步推导，与代码一致 | 正确 |
| 27 | `NULL` 是实现定义的空指针常量（0、0L 或 `(void*)0`），C23 有 `nullptr` | CPP-PTR / C23 关键字说明 | 正确 |
| 28 | 解引用空指针是 UB，桌面通常段错误 | CPP-BEHAV 把 null pointer dereference 列为 UB | 正确 |
| 29 | 原文"`*NULL` 程序会当场崩溃"过于绝对；已改为"UB，桌面通常段错误，MCU 上地址 0 可能有效" | CPP-BEHAV；MCU 地址 0 常映射向量表/Flash | 已改正 |
| 30 | 坏指针表原写"空指针解引用立即崩溃（好事）"；已改为"桌面通常段错误；MCU 上不一定，属 UB" | 同上 | 已改正 |
| 31 | `p+1` 跨 `sizeof(*p)` 字节，类型决定步长 | CPP-PTR 指针算术；本机 4 / 20 | 正确 |
| 32 | 标准不允许对 `void*` 做算术；GCC 当 `char*` 是扩展 | CPP-PTR；GCC 文档对 `void*` 算术的扩展说明 | 正确 |
| 33 | 数组名在大多数表达式里退化成首元素地址 | CPP-ARRAY | 正确 |
| 34 | 不退化场合原写"只有三个"；已补 `_Alignof`（C11）与 `typeof`/`typeof_unqual`（C23） | CPP-ARRAY 的不转换场合列表 | 已改正 |
| 35 | `a`/`a+0`/`&a[0]`/`&a` 的类型、步长与 sizeof 表 | 本机实测 20 / 8 / 8，`&a` 步长 20 | 正确 |
| 36 | `void f(int a[5])` 与 `void f(int *a)` 同一签名 | CPP-ARRAY 函数参数调整规则 | 正确 |
| 37 | `const` 四个位置：左锁值、右锁指针 | CPP-PTR 限定符位置 | 正确 |
| 38 | 原文 `esp_wifi_get_config(if, &cfg)` 的 `if` 是 C 关键字，片段不可编译；已改为 `WIFI_IF_STA` | ESPWIFI 签名 `esp_wifi_get_config(wifi_interface_t, wifi_config_t*)`，参数应为 `WIFI_IF_STA` | 已改正 |
| 39 | 原文只写 GCC 的 `-Wreturn-local-addr`；已补 clang 的 `-Wreturn-stack-address` | 本机 clang 实测 `[-Wreturn-stack-address]`；GCC-WARN 的 `-Wno-return-local-addr` | 已改正 |
| 40 | 空/野/悬空指针的成因、症状、防法 | 通用 C 语义；本机空指针分支实测输出 | 正确 |
| 41 | 返回局部数组地址是 bug；字面量/静态缓冲/调用方缓冲才安全 | CPP-STORAGE 存储期 | 正确 |
| 42 | `free` 后继续用是悬空指针，释放后置 NULL | 通用 C 语义 | 正确 |
| 43 | `d->f` 等价 `(*d).f`，点号优先级高于 `*` | CPP-PTR 成员访问 | 正确 |
| 44 | `p->f`、`p+1`、同数组 `p-q`、`sizeof(p)` 速查表 | CPP-PTR / CPP-ARITH | 正确 |
| 45 | 不能对位域取地址 | CPP-BIT：address of a bit-field cannot be taken | 正确 |
| 46 | 对不同数组的指针相减是 UB | CPP-ARITH：仅同一数组（或尾后）有定义 | 正确 |
| 47 | `sizeof(a+0)` 在 clang `-Wall -Wextra` 下报 `-Wsizeof-array-decay` | 本机 clang 实测原文 | 正确 |
| 48 | `## 参考资料` 9 条 URL 全部可打开 | sources：9/9 返回 200 | 正确 |

## 2. c-lang-07-struct.mdx（50 条）

| # | 断言（摘要） | 证据 | 结论 |
| --- | --- | --- | --- |
| 1 | 结构体把相关字段捆成一个类型；`typedef` 给类型起名 | C 语言语义 | 正确 |
| 2 | 指定初始化器按名填空、顺序随意、漏填为 0 | C99 6.7.9 指定初始化器 | 正确 |
| 3 | 变量用点、指针用箭头；`d->f` 等价 `(*d).f` | C 语言语义 | 正确 |
| 4 | 传结构体指针避免整包复制 | C 语言语义 | 正确 |
| 5 | `sensor_data_t` 为 16 字节（13 字节内容 + 3 字节尾部填充） | 本机实测 `sizeof=16` | 正确 |
| 6 | 首个完整示例只 include `<stdio.h>`，却用 `uint32_t`/`uint8_t`，原样不可编译；已补 `<stdint.h>` | 本机 clang 编译原文报 `unknown type name 'uint32_t'` | 已改正 |
| 7 | 结构体可含无名填充、不得在首成员前填充；大小至少为成员大小之和 | CPP-STRUCT 原文逐字一致 | 正确 |
| 8 | GCC 要求结构体对齐值"至少是最小公倍数的整数倍"；原文漏"至少"、把"通常等于最大成员"写成"实际上就等于"；已补正 | GCC-ATTR 原文：at least a perfect multiple of the lowest common multiple | 已改正 |
| 9 | 两条布局规则：成员偏移按自身对齐、总大小按最大对齐 | 通用 ABI 规则；本机实测印证 | 正确 |
| 10 | `s1_t` 偏移 0/4/8、大小 12 | 本机实测 12 / 0 / 4 / 8 | 正确 |
| 11 | `s2_t` 偏移 0/1/4、大小 8 | 本机实测 8 / 0 / 1 / 4 | 正确 |
| 12 | `s3_t` 偏移 0/2/4、大小 6 | 本机实测 6 / 0 / 2 / 4 | 正确 |
| 13 | 同样字段换顺序，12 字节降到 8 字节 | 本机实测 s1=12、s2=8 | 正确 |
| 14 | 对位域用 `offsetof` 是 UB | CPP-OFFSET 原文 | 正确 |
| 15 | 类型大小/对齐表：uint8/16/32/64、double、指针 | 本机 x86-64 与 ARM `_Alignof` 核对（4/8、8、4 或 8） | 正确 |
| 16 | 表内数字随 ABI 变，应以 `_Alignof`/`sizeof` 为准 | CPP-OBJECT 对齐要求 | 正确 |
| 17 | `status_t`（1+1+3+3+8 位）为 4 字节，结果 1/5/200 | 本机实测 `size=4 ready=1 mode=5 count=200` | 正确 |
| 18 | 位域的五项实现定义属性（符号、类型、跨单元、顺序、原子） | CPP-BIT 的 implementation-defined 列表逐项对应 | 正确 |
| 19 | 不要用位域映射硬件寄存器，改用位置 + 掩码 | CPP-BIT 的布局不可移植；CMSIS/IDF 通行做法 | 正确 |
| 20 | `ctrl_get_mode`/`ctrl_set_mode` 先清后或、掩码不越界 | 逻辑推导；`~MASK` 与移位正确 | 正确 |
| 21 | union 成员共享存储，大小取最大成员 | CPP-UNION | 正确 |
| 22 | `u32=0x01020304` 在小端上字节为 04 03 02 01 | 本机实测 | 正确 |
| 23 | `1.0f` 的位模式是 `0x3F800000` | 本机实测；IEEE 754 单精度 | 正确 |
| 24 | x86-64、ESP32、Cortex-M 默认小端 | 各平台 ABI 默认配置 | 正确 |
| 25 | C 允许 union type punning；新类型更大时多余字节未指定 | CPP-UNION 原文 | 正确 |
| 26 | union 三种用途表（看位模式、协议多解、变体记录） | 通用 C 用法 | 正确 |
| 27 | 柔性数组不占 `sizeof`，但可能有尾部填充 | CPP-STRUCT 原文 | 正确 |
| 28 | `sizeof(pkt_t)=2`；`malloc(sizeof(pkt_t)+8)` 合法 | 本机实测 2 与可写 data[0..7] | 正确 |
| 29 | 原文"它不能出现在数组元素或别的结构体成员里"指代不清；已改为"含柔性数组的结构体本身不能…" | CPP-STRUCT：Structures with flexible array members cannot appear as array elements or as members of other structures | 已改正 |
| 30 | 用初始化器给柔性数组赋值会报错 | CPP-STRUCT 示例 `struct s t2 = {1, {4.2}}; // error` | 正确 |
| 31 | 原文"只 malloc(8) 写 pk->len 就越界"错误；`pkt_t` 占 2 字节，malloc(8) 有 6 字节 data，写 data[6..7] 才越界 | 结构算术 + 本机 ASan 复现 heap-buffer-overflow | 已改正 |
| 32 | 1000 字节结构体按值传参整包复制 | C 语言语义 | 正确 |
| 33 | 返回结构体语言层面是一次拷贝；ABI 可能用隐藏指针 | C 语言语义 | 正确 |
| 34 | 传值/const 指针/可写指针/返回结构体/返回指针代价表 | 通用 ABI 取舍 | 正确 |
| 35 | packed 把 12 字节压成 6 字节，`b` 偏移 4→1 | 本机实测 packed size=6、off_b=1 | 正确 |
| 36 | 取 packed 成员地址触发 `-Waddress-of-packed-member` | 本机 clang 实测原文 | 正确 |
| 37 | 非对齐访问可能异常或更慢 | 通用体系结构行为 | 正确 |
| 38 | 解析外部字节流应 memcpy 到对齐结构体再逐字段取 | 通用安全做法 | 正确 |
| 39 | `aligned(N)` 用于提高对齐，N 为 2 的幂 | GCC-ATTR | 正确 |
| 40 | `_Alignas(N)`（C11）影响对象放置 | CPP-OBJECT | 正确 |
| 41 | `const` 改可写性，写 const 对象编译报错 | C 语言语义 | 正确 |
| 42 | ESP32 的 const 全局数组通常留在 Flash，经缓存读取 | ESP32 存储映射的通行实现 | 正确 |
| 43 | static 局部变量只有一份、静态存储期、启动时零初始化 | CPP-STORAGE | 正确 |
| 44 | 文件作用域 static 降为内部链接 | CPP-STORAGE | 正确 |
| 45 | static 局部变量不是线程安全的 | 通用并发语义 | 正确 |
| 46 | extern 是声明；定义全工程只能一处 | C 语言链接规则 | 正确 |
| 47 | 头文件里放变量定义会重复定义 | C 语言链接规则 | 正确 |
| 48 | volatile 访问是可见副作用，不能被优化掉/跨序列点重排 | CPP-VOL 原文逐字一致 | 正确 |
| 49 | volatile 不提供原子性、同步或内存序，不适合线程间通信 | CPP-VOL 原文 | 正确 |
| 50 | `## 参考资料` 9 条 URL 全部可打开 | sources：9/9 返回 200 | 正确 |

## 3. c-lang-08-bit.mdx（50 条）

| # | 断言（摘要） | 证据 | 结论 |
| --- | --- | --- | --- |
| 1 | 十六进制是二进制的缩写，每 4 位折 1 位 | 数制定义；`0xAB = 1010 1011` | 正确 |
| 2 | 六个位运算符的真值规则与 8 位示例 | 本机实测 `0xA3&0x0F=0x03`、`0xAB^0xFF=0x54` 等 | 正确 |
| 3 | 置位/清位/翻转模板 `|=`、`&=~`、`^=` | 本机实测 SET=0x08、CLR=0xA3 | 正确 |
| 4 | `&`/`^`/`|` 的优先级低于关系/相等，移位高于比较 | CPP-PREC 等级：移位 5、关系 6、相等 7、与 8、异或 9、或 10 | 正确 |
| 5 | `x & 1 == 0` 解析为 `x & (1==0)`，恒为 0 | CPP-PREC；本机实测 0 | 正确 |
| 6 | clang 报 `& has lower precedence than ==; == will be evaluated first` | 本机 clang 23.1.1 实测原文 | 正确 |
| 7 | BIT/SET/CLR/TOG/GET 五宏 | 本机实测 BIT(3)=0x08、CLR=0xA3、GET=1 | 正确 |
| 8 | `1u` 避免 `1<<31` 移进符号位 | CPP-ARITH 的无符号移位规则 | 正确 |
| 9 | 宏参数全加括号，防止优先级拆散 | C 预处理器文本替换语义 | 正确 |
| 10 | 清位不要提前把掩码截成 `uint8_t`，否则清掉高 24 位 | 本机实测 `~(1u<<3)=0xFFFFFFF7`；窄化赋值安全 | 正确 |
| 11 | 多位字段 `FIELD_MSK=(0x1F<<8)`，读右移、写先清后或 | 逻辑推导；掩码 0x1F00 | 正确 |
| 12 | 写字段忘了 `& MASK` 会污染相邻字段 | 逻辑推导 | 正确 |
| 13 | 整数提升：`int` 装得下就转 `int`，否则 `unsigned int` | CPP-CONV 原文 | 正确 |
| 14 | 原文"`uint8_t` 一参与运算就变成 32 位 int"绝对化；已限定 32 位 int 平台，并注明 AVR 为 16 位 | CPP-CONV：提升目标只规定 `int`/`unsigned int`，宽度由实现定 | 已改正 |
| 15 | 32 位 int 上 `~v` 得 `0xFFFFFFF0`，截回 `uint8_t` 得 `0xF0` | 本机实测 | 正确 |
| 16 | 原文"`~v` 不是 0xF0 而是 0xFFFFFFF0"未限定位宽；已补"在 32 位 int 平台上" | 同上；16 位 int 上为 0xFFF0 | 已改正 |
| 17 | 右移位数为负或不小于提升后位宽是 UB | CPP-ARITH 移位规则 | 正确 |
| 18 | 有符号左移结果不可表示是 UB（`1<<31`） | CPP-ARITH | 正确 |
| 19 | 有符号负数右移是实现定义（常见算术右移） | CPP-ARITH 原文 | 正确 |
| 20 | 移位示例表（1u<<31、1<<31、x<<32、x>>-1、-8>>1） | CPP-ARITH；本机 `x<<32` 报 `-Wshift-count-overflow` | 正确 |
| 21 | 位域与掩码的五维取舍表 | CPP-BIT 的布局不可移植性 | 正确 |
| 22 | `rotl8` 用 `n &= 7`，n=0 单独返回 | 本机实测 rotl8(0x81,1)=0x03、rotl8(0xA5,4)=0x5A | 正确 |
| 23 | 原文"n=0 时右移 8 位是 UB"错误；`uint8_t` 提升为 int 后 `v>>8` 合法且为 0，单独返回是为 32 位模板防 UB | 本机实测 `v>>8=0`；本机 `uint32_t x>>32` 报 `-Wshift-count-overflow` | 已改正 |
| 24 | CRC-32 参数：反射多项式 0xEDB88320、初值/末尾异或 0xFFFFFFFF | RFC1952 第 8 节与附录示例代码 | 正确 |
| 25 | 逐位 CRC 先 `crc ^= byte`，再 8 次右移/条件异或 | RFC1952 参考实现；本机复算 | 正确 |
| 26 | CRC-32("123456789")=0xCBF43926 | 本机实测 | 正确 |
| 27 | CRC 本质是 GF(2) 多项式除法求余；查表版结果相同 | 算法语义 | 正确 |
| 28 | CRC 有五个参数（宽度、多项式、初值、反射、末尾异或） | CRC 参数化定义；RFC1952 | 正确 |
| 29 | `int (*fp)(int)` 是指向"收 int 返回 int"函数的指针 | CPP-PTR 原文 `fp is a pointer to function with type int(int)` | 正确 |
| 30 | `fp(41)` 与 `(*fp)(41)` 等价 | CPP-PTR | 正确 |
| 31 | `int *fp(int)` 是返回 `int*` 的函数，与函数指针不同 | CPP-PTR 声明符读法 | 正确 |
| 32 | `&f` 与 `f` 在初始化时等价 | CPP-PTR 函数到指针转换 | 正确 |
| 33 | typedef 回调类型、注册/注销、调用前判空 | 本机实测 handler A: event=7；注销后无输出 | 正确 |
| 34 | 回调是控制反转：系统在事件发生时调你 | 设计模式语义 | 正确 |
| 35 | 命令表 = 结构体数组 + 函数指针，const 表进 `.rodata` | 本机实测 `led/adc/reset` 三命令 | 正确 |
| 36 | `qsort` 比较函数返回负/0/正，签名 `int(const void*, const void*)` | CPP-QSORT 原文 | 正确 |
| 37 | qsort 把 `wifi/adc/led` 排成 `adc led wifi` | 本机实测 | 正确 |
| 38 | 比较函数内 `void*` 转回真实类型必须由调用者保证 | CPP-QSORT 约定 | 正确 |
| 39 | 函数指针五坑：空、签名不符、算术、与 void* 互转、已卸载模块 | CPP-PTR / ISO C 转换规则 | 正确 |
| 40 | 回调带 `void *ctx` 可避免全局变量 | 通用回调设计 | 正确 |
| 41 | 验证 1：`0x10 & 1 == 0` 得 0，加括号得 1 | 本机实测 | 正确 |
| 42 | 验证 2：BIT(3)=0x08、0xAB 清位得 0xA3、测位得 1 | 本机实测 | 正确 |
| 43 | 验证 3：`(unsigned)~(uint8_t)0x0F`=0xFFFFFFF0、截回 0xF0 | 本机实测 | 正确 |
| 44 | 验证 4：`1u<<31`=2147483648；`x<<32` 触发 `-Wshift-count-overflow` | 本机实测 | 正确 |
| 45 | 验证 5：rotl8 两例与 n=0 返回原值 | 本机实测 | 正确 |
| 46 | 验证 6：CRC 得 0xCBF43926 | 本机实测 | 正确 |
| 47 | 验证 7：回调注册/注销、qsort 排序 | 本机实测 | 正确 |
| 48 | `## 参考资料` 7 条 URL 全部可打开 | sources：7/7 返回 200 | 正确 |
| 49 | 位运算条件判断一律加括号的建议 | 由优先级规则直接推出 | 正确 |
| 50 | 用 `1u`/`UINT32_C(1)` 表示无符号位掩码 | CPP-ARITH；工程惯例 | 正确 |

## 4. 01-driver-microstep.mdx（53 条）

| # | 断言（摘要） | 证据 | 结论 |
| --- | --- | --- | --- |
| 1 | 两相步进两个 H 桥，两相电流差 90° 电角度 | 两相步进电机基本原理 | 正确 |
| 2 | H 桥四种开关组合产生正向、反向、续流三种状态 | 全桥工作原理 | 正确 |
| 3 | 单极 5/6 线、双极 4 线、6 线当双极、8 线串/并联 | 步进电机接线分类 | 正确 |
| 4 | 5 线单极电机不能直接接 H 桥驱动器 | 公共端内部短接，H 桥会直通 | 正确 |
| 5 | `di/dt=(VM-I·R-V_bemf)/L` | 电感电压方程 | 正确 |
| 6 | L=2 mH、R=1.2 Ω、VM=24 V：初始 12000 A/s、约 83 µs 到 1 A、稳态 20 A | 24/0.002=12000；1/12000≈83.3 µs；24/1.2=20 | 正确 |
| 7 | 恒流斩波三要素：采样电阻、比较器、关断定时器 | A4988/DRV8825 电流调节结构 | 正确 |
| 8 | A4988 固定关断时间 30 µs（典型），ROSC 接 VDD/GND | A4988 电气特性表 tOFF 20/30/40 µs | 正确 |
| 9 | DRV8825 内部 PWM 频率 30 kHz | DRV8825 7.5 电气特性表 | 正确 |
| 10 | TMC2209 StealthChop 默认 35.1 kHz（12 MHz、PWM_FREQ=00） | TMC2209 6.1 Table 6.1 | 正确 |
| 11 | 原文慢衰减电压公式漏了绕组电阻；已改为 `I×(R_winding+2×Rds(on)+RS)` | 慢衰减回路包含绕组、两个低边 FET、采样电阻 | 已改正 |
| 12 | 快衰减绕组加接近 -VM 的电压，电流迅速下降 | 全桥反向导通 | 正确 |
| 13 | 混合衰减先快后慢，兼顾跟踪与纹波 | A4988/DRV8825 的 mixed decay 定义 | 正确 |
| 14 | 原文 1.5 V 未给估算依据；已注明按 R_winding=1.2 Ω、FET+RS≈0.3 Ω 估算，22.5 mA 不变 | 1×(1.2+0.3)=1.5 V；1.5×30e-6/0.002=22.5 mA | 已改正 |
| 15 | 快衰减 30 µs 降约 360 mA（24×30e-6/0.002） | 算术 | 正确 |
| 16 | A4988 混合衰减先快 31.25% 关断时间 | A4988 数据手册 Mixed Decay 节 | 正确 |
| 17 | DRV8825 混合衰减先快 75% PWM 周期，且只在电流下降时 | DRV8825 8.3.3 原文 | 正确 |
| 18 | 原文 A4988 自动选择行漏了 ROSC 拉低时全程混合；已补 | A4988：ROSC 拉低时 mixed decay 100% 生效 | 已改正 |
| 19 | DRV8825 DECAY 内部约 130 kΩ 上拉、80 kΩ 下拉 | DRV8825 7.5 / 8.3.3 | 正确 |
| 20 | 细分把两相电流做成正弦/余弦，合成磁场连续旋转 | 微步进原理 | 正确 |
| 21 | A4988 Table 2 每步电流以 %ITripMAX 表示，最小 9.8%、最大 100% | A4988 Table 2 与第 16 页图 | 正确 |
| 22 | TMC2209 内部 1024 点正弦表；整步 70.7%/70.7%，半步 92.4%/38.3% | TMC2209 13.2 与 Step position table | 正确 |
| 23 | 细分每转脉冲表 200→51200，单步角度对应 | 200×2^n；1.8°/2^n | 正确 |
| 24 | 300 rpm、1/16 需 16000 脉冲/s；1/256 需 256000 脉冲/s | 300/60×3200=16000；×51200=256000 | 正确 |
| 25 | MicroPlyer 在 12 MHz 下最低约 12 Hz 输入步频，且要求步频无抖动 | TMC2209 13.3 原文 | 正确 |
| 26 | 细分改善平滑度/噪声，保持转矩基本不变，高速转矩可能下降 | 微步进工程结论 | 正确 |
| 27 | 细分提高电磁分辨率而非机械精度，受齿槽/摩擦/电流误差限制 | 微步进工程结论 | 正确 |
| 28 | 三驱动供电：A4988 8～35 V、DRV8825 8.2～45 V、TMC2209 4.75～29 V | 三份数据手册 | 正确 |
| 29 | 电流：A4988 ±2 A、DRV8825 2.5 A、TMC2209 2.8 A 峰值/2 A 有效值 | 三份数据手册 | 正确 |
| 30 | 最大细分：1/16、1/32、1/64 引脚 + 1/256 插值 | 三份数据手册 | 正确 |
| 31 | 控制接口：STEP/DIR+MSx、+MODE/DECAY、+MS1/MS2+UART | 三份数据手册 | 正确 |
| 32 | 衰减模式与保护功能对照表 | 三份数据手册 | 正确 |
| 33 | 封装：QFN28 5×5、HTSSOP28、QFN28 5×5 | 三份数据手册 | 正确 |
| 34 | A4988 四层 JEDEC 板 RθJA=32 °C/W | A4988 Thermal Characteristics | 正确 |
| 35 | A4988 `I_TripMAX=VREF/(8×RS)`，VREF 0～4 V | A4988 数据手册公式与电气特性表 | 正确 |
| 36 | DRV8825 `I_FS=VREF/(5×RS)`，VREF 0～3.5 V、低于 1 V 精度下降 | DRV8825 7.3 与 8.3.2 | 正确 |
| 37 | TMC2209 `I_RMS=(IRUN+1)/32×V_FS/(RS+0.02)/√2` | TMC2209 9 电流公式 | 正确 |
| 38 | TMC2209 V_FS 默认 0.325 V，模拟缩放按 VREF/2.5 比例 | TMC2209 9 原文 | 正确 |
| 39 | A4988 0.1 Ω、0.8 V → 1.0 A 峰值 / 约 0.71 A 有效值 | 0.8/(8×0.1)=1.0；/√2≈0.71 | 正确 |
| 40 | DRV8825 0.1 Ω、1.0 V → 2.0 A 满量程 / 约 1.4 A 有效值 | 1.0/(5×0.1)=2.0；×0.7=1.4 | 正确 |
| 41 | TMC2209 0.12 Ω、VREF 2.5 V、IRUN 31 → 1.64 A 有效值 | 32/32×0.325/0.14/1.414≈1.64 | 正确 |
| 42 | TMC2209 IRUN 16 → 0.87 A 有效值 | 17/32×0.325/0.14/1.414≈0.87 | 正确 |
| 43 | TMC2209 第 8 章 RSENSE 表：0.12 Ω→1.64 A、0.10 Ω→1.92 A | TMC2209 8 Table | 正确 |
| 44 | 峰值/有效值不可混用；DRV8825 IOUT(RMS)≈0.7×IFS | DRV8825 11.3.1 原文 | 正确 |
| 45 | 三个反算公式的 C 代码与边界（IRUN 0..31） | 公式推导；本机算法自测 | 正确 |
| 46 | 原文 TMC2209 STEP 最小 100 ns 实为 12 MHz 下的典型值；已改为 `≥max(tFILTSD,tCLK+20)` | TMC2209 13.1 时序表（PDF 第 63 页）：Min 列是公式、Typ 列 100 ns | 已改正 |
| 47 | DIR 建立/保持：A4988 200 ns、DRV8825 650 ns、TMC2209 20 ns | A4988 Figure 1、DRV8825 7.6、TMC2209 13.1 | 正确 |
| 48 | 唤醒到接受 STEP：A4988 1 ms、DRV8825 1.7 ms | A4988 Sleep 节、DRV8825 7.6 tWAKE | 正确 |
| 49 | 原文"DRV8825 悬空默认复位/关断/睡眠"错：nENBL 低有效，悬空=输出使能；已改 | DRV8825 8.3.6：nENBL low enables outputs，nRESET/nSLEEP 需拉高 | 已改正 |
| 50 | TMC2209 UART：8 字节写/4 字节读、CRC8-ATM 0x07 初值 0 LSB、自动波特率、节点 0～3 | TMC2209 4.1/4.2 | 正确 |
| 51 | TMC2209 寄存器地址与位域（GCONF/IHOLD_IRUN/TPWMTHRS/TCOOLTHRS/SGTHRS/SG_RESULT/COOLCONF/DRV_STATUS/CHOPCONF） | TMC2209 5.1～5.5；MRES=27..24、TOFF=3..0 | 正确 |
| 52 | 功耗估算：DRV8825 4×0.25×1.05²≈1.1 W；TMC2209 4×0.17×1.4²≈1.33 W | DRV8825 11.3.1 公式与 85 °C RDS(on)；TMC2209 20 电气特性 | 正确 |
| 53 | `## 参考资料` 5 条 URL 全部可打开 | sources：5/5 返回 200 | 正确 |

## 5. 来源实测

本步用 `node _ops/pipeline.mjs sources --round <仅 V 四页>` 对四页 `## 参考资料` 的 28 个去重 URL 逐条 GET：

```text
sources: 4 页，28 个 URL
sources: 失败 0 / 28
```

新增/变更的 3 个来源单独复测：

| URL | 状态 | 用途 |
| --- | --- | --- |
| https://clang.llvm.org/docs/DiagnosticsReference.html | 200 | `-Wreturn-stack-address`、`-Wsizeof-array-decay` |
| https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_wifi.html | 200 | `esp_wifi_get_config()` 签名与 `WIFI_IF_STA` |
| https://www.analog.com/media/en/technical-documentation/data-sheets/TMC2209_datasheet_rev1.09.pdf | 200 | TMC2209 13.1 时序表与 8 章 RSENSE 表 |

## 6. 本机实测与检查

- gate（仅 V 四页的临时 round）：`gate: 4 页，错误 0，告警 0`，exit 0。
- sources：28/28 返回 200，失败 0。
- 六项固定检查全部 exit 0：check_sidebar「sidebars.ts OK」（临时 junction 借主工作区 node_modules，跑完 `cmd /c rmdir` 删除）、check_docid 754 文件 id 一致、check_jsx_safe 指定 4 页 0 处、check_links 全部有效、check_mdx_all 754 文件 0 问题、check_frontmatter 754 文件 0 问题。
- 代码与布局复核（clang 23.1.1）：
  - 06：`sizeof(s)=4`、`strlen=3`、`sizeof(p)=8`、`strncpy` 后 `dst[3]=35`、`snprintf` 返回 10/`strlen=7`、`copy_name` 0/1、`p+1=4`/`&a+1=20` 全部与正文一致；`-Wwrite-strings`、`-Wsizeof-array-decay`、`-Wreturn-stack-address` 原文已核。
  - 07：s1/s2/s3=12/8/6、offset 0/4/8、0/1/4、0/2/4；`status_t` size=4；union 04 03 02 01、1.0f=0x3F800000；packed 6/off_b=1；`sensor_data_t` 16、加 1 个 uint8 后 offset 13/size 16、加 5 个后 20；ARM `_Static_assert` 全过。缺 `<stdint.h>` 的原始片段用 clang 复现 `unknown type name 'uint32_t'`；`malloc(8)` 写 8 字节 data 用 ASan 复现 heap-buffer-overflow。
  - 08：`~v=0xFFFFFFF0`、rotl8 0x03/0x5A、CRC 0xCBF43926、qsort `adc led wifi`、`x&1==0` 0/1；`v>>8=0`（无警告），`uint32_t x>>32` 触发 `-Wshift-count-overflow`。
  - step：TMC2209 PDF 第 63 页 13.1 表逐格核对（tSL/tSH 的 Min 列是 `max(tFILTSD,tCLK+20)`、Typ 100 ns；tDSU 20 ns、tDSH 20 ns），确认原页 100 ns 应标为典型值而非最小值。
- `git diff --check` 通过；四文件无 BOM；未新增/删除页面（docs 仍 754）。

## 7. 给复核/发布

- 本步未跑 `npm run build`（按流程留给复核步统一跑）。docs 仍 754，未改路由与 sidebars.ts；构建基线 756。
- 本 worktree 无 node_modules；check_sidebar 用临时 junction 借主工作区 `D:\项目\study_wiki\node_modules`，跑完已删除，主工作区 typescript 完好。
- 发布抽检关键词建议：06「WIFI_IF_STA」或「_Alignof」、07「malloc(sizeof(pkt_t) + 8)」或「at least」、08「v >> 8」或「0xCBF43926」、stepper「nENBL」或「R_winding」。
- 本线只改 4 个 V 页与本记录；round-029.json 末尾追加 verify 块；未碰 E1/E2/Q 页与 wiki_state.json。
