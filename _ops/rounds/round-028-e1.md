# 第 28 轮 E1 记录：L0 三课补成完整一课

分支 `kettu/session-c92b70-expand-existing-20`。只改 round-028.json 分给 E1 的 3 个文件，加本记录。未碰 `sidebars.ts`、未新增/删除页面（docs 仍 751）、未改 `round-028.json` 与台账。

## 交付页面（gate 口径：frontmatter 后非空行）

| 页面 | 原 | 现 | 目标 | mermaid | 表格 | 带语言代码块 | 参考资料 | description |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| c-lang-06-pointer.mdx | 192 | 413 | 280～340（硬上限 450） | 1 | 10 | 33 | 7 | 65 字 |
| c-lang-07-struct.mdx | 127 | 361 | 280～340 | 2 | 9 | 25 | 9 | 75 字 |
| c-lang-08-bit.mdx | 100 | 290 | 280～340 | 2 | 6 | 22 | 7 | 65 字 |

指针课 413 行超目标 340、在硬上限 450 内：round-028 的 focus 列了 11 项（字面量只读、结束符边界、string.h 三个陷阱、指针类型与算术、数组退化、const 四位置、三类坏指针、结构体指针与二级指针、返回指针、验证清单、常见坑），全部落页后压不到 340，未删既有小节。三页 frontmatter 保留原 id 与 sidebar_position，标题未改；正文无半角 ~、无 `<!-- -->`、无 TODO/占位，admonition 全为 `:::tip[标题]` / `:::warning[标题]` / `:::danger[标题]`，标题无跳级。

## 各页补了什么

### 06 字符串与指针（192 → 413）

- 新增 `:::tip[这一课的目标]` 六条；§7 开头的数组复制示例保留。
- 7.1 字符串字面量：类型 `char[N]`、放 `.rodata`、修改是未定义行为（cppreference 原文引用）；`char a[]` 与 `const char *p` 的对比表 + mermaid 内存图；`-Wwrite-strings` 的真实诊断原文。
- 7.2 结束符决定长度/比较/复制：`strlen` 与 `sizeof("abc")` 的 3/4 差异；指针大小随平台（本机 8、32 位目标 4）——**改正原页"sizeof(p) 是 4 字节"的绝对说法**。
- 7.3 三个边界陷阱：`strncpy` 截断不补 `\0`（原文引用 + 实跑输出 `hel#####`、`dst[3]=35`）；`snprintf` 返回"本应写入"长度（实跑 10 对 strlen 7）；`strncat` 最多写 count+1；四函数对照表。
- 7.4 安全复制函数 `copy_name()`（snprintf + 返回值判截断），实跑输出 0/1 两例。
- 7.5 比较/查找/解析：`strcmp`/`strncmp`/`strchr`/`strstr`/`strtol`；`%.*s` 切片与 `strtol` 的 `char **endptr`，实跑输出 key/value 与剩余串。
- 8.1～8.5 保留原有"五小步"教学，压缩解释、保留全部示例。
- 8.6 指针类型决定步长：四类型步长表；`(char*)(p+1)-(char*)p` 与 `&a+1` 的 4/20 实跑输出。
- 8.7 数组退化：`a`/`a+0`/`&a[0]`/`&a` 四行类型表；`sizeof` 20/8/8 实跑；三个不退化场合；函数参数 `int a[5]` 等价 `int *a`。
- 8.8 `const` 四个位置表（`*` 左锁值、右锁指针）；驱动签名约定。
- 8.9 空/野/悬空三行表；返回局部数组 vs 字面量/静态缓冲区；`free` 后置 NULL。
- 8.10 `->` 的来历（点号优先级高于星号）；二级指针输出参数；返回指针三种合法来源与 `-Wreturn-local-addr`。
- 8.11 七行表达式速查表；验证清单 6 条；常见坑 6 行；下一步三条站内链接。

### 07 结构体与四个关键字（127 → 361）

- 新增目标 tip；§9 开头保留原传感器例子。
- 9.1 逐块解剖：typedef、指定初始化器、点号/箭头、传指针；点明本例 16 字节。
- 9.2 对齐与填充：cppreference 原文（成员间/尾部可有填充、size 至少为成员和）+ GCC 文档（结构体对齐值是成员对齐值最小公倍数的整数倍）；两条布局规则；`s1_t/s2_t/s3_t` 的 offsetof/sizeof 实跑（0/4/8、12；0/1/4、8；0/2/4、6）；s1_t 的 mermaid 内存图；`offsetof` 对位域是未定义行为；六行类型大小/对齐表。
- 9.3 位域：`status_t`（1+1+3+3+8 位）实跑 size=4；cppreference 的实现定义属性五行表（int 符号性、允许类型、跨单元、排列顺序、原子类型）；**不用位域映射硬件寄存器**，改掩码 + `ctrl_get_mode`/`ctrl_set_mode`。
- 9.4 联合体：成员共享存储；端序检测实跑 `04 03 02 01`；`1.0f → 0x3F800000`；type punning 在 C 里允许（cppreference）；三种用途表。
- 9.5 柔性数组：`pkt_t` 实跑 `sizeof=2`、malloc 后 data 可写；三条硬限制；固定数组/指针+FAM 三种做法对照表。
- 9.6 传参与返回：`big_t` 1000 字节的拷贝代价；五种方式对照表。
- 9.7 packed 与 aligned：`__attribute__((packed))` 与 `#pragma pack(1)` 都从 12 压到 6、`offsetof(b)` 4→1（实跑）；非对齐三条代价；`-Waddress-of-packed-member` 真实警告；`memcpy` 到对齐结构体的正确姿势；`aligned(32)` DMA 缓冲；四行手段表。
- §10 四关键字：const（可写性、Flash 常量表、输入 `const T *`/输出 `T *`）；static（局部存储期 + 文件私有 + 线程安全警告）；extern（声明/定义、头文件只放声明、`extern "C"` 属 C++）；volatile（cppreference 原文两段、非原子/非屏障、MMIO 与 ISR 标志、`const volatile`）；组合示例 + Flash/RAM mermaid + 七行速查表；验证清单 7 条、常见坑 7 行、下一步三条站内链接。

### 08 位运算与函数指针（100 → 290）

- 新增目标 tip；保留二进制/十六进制热身。
- 11.1 六个运算符真值/例子表；置位/清位/翻转三行模板 + 位运算摊开演算。
- 11.2 优先级：cppreference 的等级表（移位 5、关系 6、相等 7、与 8、异或 9、或 10）；`x & 1 == 0` 实跑得 0、加括号得 1；clang `-Wparentheses` 原文；保命规则 tip。
- 11.3 五个宏（BIT/SET/CLR/TOG/GET）；实跑 `BIT(3)=0x08`、`CLR=0xA3`、`GET=1`；三条细节（`1u`、全括号、**清位不要提前截断掩码**）；多位字段 `FIELD_POS/FIELD_MSK` 与先清后或公式。
- 11.4 整数提升：`~v` 实跑 `0xFFFFFFF0` vs 截回 `0xF0`；移位三条硬规则；五行移位对照表；统一用无符号类型的结论。
- 11.5 位域 vs 掩码五行取舍表。
- 11.6 循环移位 `rotl8()`（n=0 单独返回）实跑 `0x03`/`0x5A`；CRC-32 逐位实现（RFC 1952 的 0xEDB88320、初值/末尾异或）实跑 `0xCBF43926`；CRC 流程图；"五个参数" warning。
- 12.1 函数指针声明与调用（cppreference 的 `int (*fp)(int)` 读法）。
- 12.2 typedef 回调注册/注销，实跑 `handler A: event=7`；控制反转 mermaid。
- 12.3 回调表 `cmd_t` 结构体数组 + `run_cmd()`。
- 12.4 `qsort` 比较函数，实跑 `adc led wifi`。
- 12.5 五个坑表格 + `ctx` 上下文签名的说明。
- 验证清单 7 条、常见坑 7 行、下一步三条站内链接。

## 有证据的改正/加固

1. 原 06 写「`sizeof(p)` 得到指针本身的大小（4 字节）」——改为随平台变化，并给出本机 8 / 32 位目标 4 的实测与 `_Static_assert` 核对。
2. 原 06 把字符串比较、`strncpy` 一带而过——补上 cppreference 原文与两个可复现的边界输出（不补 `\0`、返回值大于缓冲区）。
3. 本轮自审发现并修正自己写的宏 bug：`CLR_BIT` 若写成 `(uint8_t)~BIT(n)`，对 32 位寄存器会清掉高 24 位；改为 `((reg) &= ~BIT(n))`，并在正文说明"赋值截断安全、提前截断危险"。
4. 07 的"加一个 uint8_t 让 sizeof 变 20"经实跑为 16（原尾部填充被利用），改为"offsetof 13、sizeof 仍 16；加到 5 个 uint8_t 才变 20"，并写进验证清单。
5. 07 的 GCC 对齐规则原先写成"至少是最小公倍数"，按文档改为"必须是最小公倍数的整数倍"。
6. 08 原写「位运算符优先级比比较运算符低」过于笼统（移位的优先级其实更高），改为"`&`、`^`、`|` 比较低（移位反而更高）"。
7. 08 的验证清单原写"把 `1u` 改成 `1` 看 `-Wshift-count-overflow`"——该警告对应的是移位位数越界，改为用 `x << 32` 触发，并注明 `1 << 31` 多数编译器不报错但仍是 UB。

## 本机实测（全部 exit 0）

工具链：clang 23.1.1（x86_64-w64-windows-gnu）。

- `node _ops/pipeline.mjs gate --round %TEMP%\r28-e1.json --strict` → 3 页，错误 0，告警 0。
- `node _ops/pipeline.mjs sources --round %TEMP%\r28-e1.json` → 21 个 URL 全 200，失败 0/21。
- 六项固定检查：check_sidebar「sidebars.ts OK」；check_docid 751 文件一致；check_jsx_safe 指定 3 页 0 处；check_links 全部有效；check_mdx_all 751 文件 0 问题；check_frontmatter 751 文件 0 问题。
- `git diff --check` 通过；三个文件均无 BOM。
- MDX 编译校验：用本机 `@mdx-js/mdx` + `remark-gfm` 对三页 `compile()` 全部 OK（比 gate 多一层语法保险，未跑整站 build，留给复核步）。
- 正文代码实跑：
  - `ptr.c`：`sizeof(s)=4 strlen(s)=3 sizeof(p)=8 sizeof("abc")=4`；`sizeof(a)=20 sizeof(a+0)=8 sizeof(&a)=8`；指针差 4/20；`strncpy` 得 `hel#####`、`dst[3]=35`；`snprintf` 返回 10、内容 `0123456`、strlen 7；`~v` 得 `0xFFFFFFF0` / `0xF0`。
  - `parse.c`：`copy_name` 得 0/1；`key=[baud] value=[115200]`；`baud=115200 剩余="xyz"`。
  - `layout.c` / `structdemo.c`：s1 12（0/4/8）、s2 8（0/1/4）、s3 6（0/2/4）、packed 6（b 偏移 1）、bf1 1、pkt 2、端序 `04 03 02 01`、`1.0f` 位模式 `0x3F800000`、status_t 4。
  - `macro.c`：`BIT(3)=0x08`、`SET=0x08`、`CLR=0xA3`、`GET=1`。
  - `crc_exact.c`：`CRC-32("123456789")=0xCBF43926`。
  - `bits.c`：`x & 1 == 0` 得 0 / 加括号得 1；`rotl8` 得 `0x03`/`0x5A`；回调、命令表、qsort 输出符合正文。
  - 32 位 ARM 目标（`clang -target armv7m-none-eabi -ffreestanding`）用 `_Static_assert` 核对：`sizeof(void*)==4`、s1 12（0/4/8）、s2 8、s3 6、packed 6、bf1 1、status_t 4、`_Alignof(uint64_t)==8`、`_Alignof(double)==8`、加 5 个 uint8_t 后 sensor 结构 20——全部通过。
  - 编译器诊断原文：`-Wparentheses`（`&` 低于 `==`）、`-Wshift-count-overflow`（移 32 位）、`-Waddress-of-packed-member`、`-Wwrite-strings`（`char *` 接字面量丢弃 const）、`-Wsizeof-array-decay`。

## 来源（21 个去重 URL，全部 200）

cppreference：pointer、array、string_literal、strncpy、fprintf（snprintf）、behavior、object、struct、bit_field、union、offsetof、storage_duration、volatile、operator_precedence、operator_arithmetic、conversion、qsort；GCC：Warning-Options、Structure-Layout-Pragmas、Common-Variable-Attributes；IETF：RFC 1952。

## 给复核/发布

- 本步未跑 `npm run build`（按流程留给复核步）；docs 仍 751 页，不改路由与 sidebars.ts，构建页数基线维持 754（751 → 751 无新增页，本轮 E2 新增 3 页在另一分支）。
- 未改 `sidebars.ts`；未改 `round-028.json`；未改台账。
- 临时工具链文件都在 `%TEMP%\r28c`，未入库；`node_modules` 用 junction 借用主工作区，跑完已 `rmdir` 删除，主工作区 `node_modules\typescript` 完好。
- 发布抽检关键词建议：06「strncpy」「0xFFFFFFF0」或「[hel#####]」；07「offsetof」「-Waddress-of-packed-member」或「s1_t」；08「-Wparentheses」「0xCBF43926」或「rotl8」。
