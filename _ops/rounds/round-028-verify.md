# 第 28 轮校验线 V：逐条结论

本步只改 round-028.json 分给校验线的 4 页；未动 sidebars.ts，未改 E1/E2/Q 页，未改 wiki_state.json。
行数口径与 gate 一致（frontmatter 之后非空行）。

## 0. 汇总

| 页面 | 改前行数 | 改后行数 | 断言数 | 正确 | 已改正 | 无法核实并降级 |
| --- | --- | --- | --- | --- | --- | --- |
| docs/course/l2-programming-model/state-machine.mdx | 408 | 408 | 45 | 42 | 3 | 0 |
| docs/course/l3-arduino/02-library.mdx | 306 | 311 | 48 | 44 | 4 | 0 |
| docs/course/l6-system/storage.mdx | 289 | 290 | 52 | 46 | 6 | 0 |
| docs/hardware/bldc-esc/01-six-step.mdx | 333 | 335 | 50 | 45 | 5 | 0 |
| **合计** |  |  | **195** | **177** | **18** | **0** |

来源缩写（全部实测 200，见第 5 节）：

- **SMF**：Zephyr《State Machine Framework》https://docs.zephyrproject.org/latest/services/smf/index.html
- **QPC**：Quantum Leaps《QP/C 8.1.7 Reference Manual》https://www.state-machine.com/qpc/
- **ESPWDT**：ESP-IDF《Watchdogs》https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/wdts.html
- **LIBSPEC**：Arduino《Library specification 1.5（rev. 2.2）》https://arduino.github.io/arduino-cli/1.6/library-specification/
- **BUILD**：Arduino《Sketch build process（arduino-cli 1.6）》https://arduino.github.io/arduino-cli/1.6/sketch-build-process/
- **IDFCOMP**：Espressif《Arduino as an ESP-IDF component》https://docs.espressif.com/projects/arduino-esp32/en/latest/esp-idf_component.html
- **IDFBUILD**：ESP-IDF《Build System》https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/build-system.html
- **NVS / FAT / WL / PART / SPIFFS**：ESP-IDF v6.1.1 对应 storage 文档（URL 见第 5 节）
- **LFS**：littlefs《DESIGN.md》https://github.com/littlefs-project/littlefs/blob/master/DESIGN.md
- **JOLT**：joltwallet/esp_littlefs 的 README 与 `include/esp_littlefs.h`（master，2026-12 拉取）
- **AN885**：Microchip DS00885A；**AN1160**：Microchip DS01160B；**SPRABQ7A**：TI SPRABQ7A
- **DRV8308**：TI SLVSCF7B；**DRV8353**：TI SLVSDY6A；**DS33AK**：Microchip dsPIC33AK 数据手册 20.7.1

## 1. state-machine.mdx（45 条）

| # | 断言（摘要） | 证据 | 结论 |
| --- | --- | --- | --- |
| 1 | 状态 / 事件 / 转移 / 动作四概念与建模三步 | 通用建模方法，非数值断言 | 正确 |
| 2 | `delay()` 阻塞、`while` 死等的反例 | 代码行为直接可见（阻塞采样、看门狗） | 正确 |
| 3 | 「两个以上标志位组合判断就该拆状态机」 | 工程判断，非数据手册断言 | 正确 |
| 4 | 事件源分轮询 / 中断 / 队列三类 | 通用实时设计分类 | 正确 |
| 5 | 状态机本体不要放进 ISR | 通用实时设计红线 | 正确 |
| 6 | 充电流程图的六状态与 `goTo()` 代码一致 | 页内自洽（枚举、`onEnter`/`onExit` 与图逐项对应） | 正确 |
| 7 | `goTo()` 统一 exit/enter 与进入时刻 | 页内自洽（唯一入口刷新 `tState`） | 正确 |
| 8 | `now - tState` 对 `uint32_t` 回绕安全 | C 无符号减法按模 2³²；与 SMF/FreeRTOS 常用写法一致 | 正确 |
| 9 | 表驱动转移表与 `TABLE[]` 逐行一致 | 页内自洽（6 行转移逐条核对） | 正确 |
| 10 | 线性查表 O(n)，一两百条以内够用 | 算法复杂度；工程取舍 | 正确 |
| 11 | 二维索引 O(1) 但空单元占 Flash | 数据结构取舍 | 正确 |
| 12 | C++ 状态模式一次虚函数间接调用 | C++ 多态语义 | 正确 |
| 13 | 嵌入式用静态实例、不 `new/delete` | 工程约定，非文档数字 | 正确 |
| 14 | HSM 子状态未处理事件冒泡给父状态 | SMF §Overview：`SMF_EVENT_PROPAGATE` / `SMF_EVENT_HANDLED` | 正确 |
| 15 | 进入子状态：先父 `entry` 再子 `entry` | SMF §UML State Machines（entry/exit 顺序） | 正确 |
| 16 | 兄弟切换：共同祖先 `entry`/`exit` 不执行 | 原文「只在第一次进入时执行一次」不准确；SMF 原文为 least common ancestor 的 entry/exit **不在转移时执行**（自转移除外） | 已改正 |
| 17 | 退出子状态：先子 `exit` 再父 `exit` | SMF §UML State Machines | 正确 |
| 18 | 父 `run` 只在子状态未处理时执行 | SMF：未 handled 才 propagate 给父状态 | 正确 |
| 19 | `SMF_CREATE_STATE(entry, run, exit, parent, initial)` 参数顺序 | SMF §SMF_CREATE_STATE 示例 | 正确 |
| 20 | `SMF_EVENT_HANDLED` / `SMF_EVENT_PROPAGATE` 语义 | SMF §Overview 原文 | 正确 |
| 21 | `smf_set_state(SMF_CTX(obj), ...)` 用法 | SMF 示例与 `SMF_CTX` 宏 | 正确 |
| 22 | SMF 代码段可独立编译 | 代码是节选（`conn_obj`、状态枚举未给），原文未注明；已补「下面是节选」 | 已改正 |
| 23 | SMF 对 UML 规则有 3 处偏离 | SMF §UML State Machines 列出 3 条 | 正确 |
| 24 | `smf_set_hooks()` 是测试挂钩 | SMF §Instrumentation hooks | 正确 |
| 25 | QP/C 参考手册版本 8.1.7 | QPC 页面标题「Reference Manual For QP/C 8.1.7」 | 正确 |
| 26 | QP/C 是活动对象 + 层次状态机框架 | QPC §Overview | 正确 |
| 27 | QP/C 内置 QV / QK 内核 | QPC 原文（另列 QXK 为 Extras） | 正确 |
| 28 | QP/C 为 GPLv3 与商业双许可 | QPC §Licensing | 正确 |
| 29 | ESP-IDF Task WDT 默认只打印警告和回溯、不复位 | ESPWDT：default behaviour is to simply print a warning and a backtrace before continuing | 正确 |
| 30 | 要复位需打开 `CONFIG_ESP_TASK_WDT_PANIC` | ESPWDT 同段原文 | 正确 |
| 31 | `esp_task_wdt_reset()` 是「要它复位」的手段 | 语义写反：该 API 是喂狗/重置计时，防止超时；调用前任务须订阅 TWDT | 已改正 |
| 32 | 2³¹ ms 约 24.8 天 | 2147483648 ms ÷ 86400000 ≈ 24.855 天 | 正确 |
| 33 | `expired()` 用有符号差值判断截止 | 跨度为 2³¹ 以内时在 GCC/Clang 二进制补码上成立（标准层面 `uint32_t`→`int32_t` 越界属实现定义） | 正确 |
| 34 | 30 分钟预充超时用无符号差值 | 页内代码自洽（`now - tState`） | 正确 |
| 35 | 20 ms 消抖 + 10 ms 采样「刚好两个点」 | 算术：20/10 = 2 | 正确 |
| 36 | 12 行按键断言与 `btn_feed()` 行为一致 | 本步用 clang 23.1.1 `-std=c11 -Wall -Wextra` 重编重跑，12 条 assert 全过（exit 0） | 正确 |
| 37 | 「这两段代码在本机编译运行通过」 | 本步复跑通过（同上） | 正确 |
| 38 | 长按只报一次，`LONG_HELD` 只等松手 | 页内代码自洽 | 正确 |
| 39 | `state=0` 是合法状态（`BS_IDLE=0`） | 页内枚举自洽 | 正确 |
| 40 | 提供 `reset()` 把字段拉回初值 | 工程建议 | 正确 |
| 41 | 坑表 8 条与正文一致 | 逐条与第 4～8 节对照 | 正确 |
| 42 | 看门狗行为要实测确认（告警还是复位） | 工程建议，与 ESPWDT 的两种行为对应 | 正确 |
| 43 | 4 条参考资料可打开 | sources：4/4 返回 200 | 正确 |
| 44 | 状态机把等待变成轮询，避免 `while` 卡死 | 逻辑推导（每轮返回） | 正确 |
| 45 | 长动作可拆小步或显式喂狗 | 工程建议，与 ESPWDT 喂狗接口一致 | 正确 |

## 2. 02-library.mdx（48 条）

| # | 断言（摘要） | 证据 | 结论 |
| --- | --- | --- | --- |
| 1 | 1.5 库格式 rev.2.2 自 IDE 1.8.10 起 | LIBSPEC：rev.2.2 implemented starting from Arduino IDE 1.8.10 | 正确 |
| 2 | `src/` 及所有子目录递归编译 | LIBSPEC §Source code | 正确 |
| 3 | 只有 `src/` 加入头文件搜索路径 | LIBSPEC §Source code | 正确 |
| 4 | 放根目录退回 1.0 格式，只扫根与 `utility/` | LIBSPEC §Source code（1.0 格式说明） | 正确 |
| 5 | `examples` 必须正好小写 | LIBSPEC §Library Examples | 正确 |
| 6 | 根目录名规则与 63 字符上限 | LIBSPEC §Library Root folder | 正确 |
| 7 | `extras/` 被工具链完全忽略 | LIBSPEC §Extra documentation | 正确 |
| 8 | `src/` 根头文件是事实上的公开接口 | LIBSPEC §Source code（"de facto interface"） | 正确 |
| 9 | `includes` 字段可改「包含库」行为 | LIBSPEC §includes | 正确 |
| 10 | 除注明可选外，`library.properties` 字段都必填 | LIBSPEC §library.properties file format | 正确 |
| 11 | `name` 字符集、至少一个字母、`Arduino` 前缀限制 | LIBSPEC §name | 正确 |
| 12 | `version` 须 semver；`1.2` 可接受，`r5`/`003`/`1.1c` 无效 | LIBSPEC §version 原文举例 | 正确 |
| 13 | `author` 为作者名与邮箱，邮箱非必填 | LIBSPEC §author（"email addresses (not mandatory)"） | 正确 |
| 14 | `maintainer` 为维护者名与邮箱 | LIBSPEC §maintainer | 正确 |
| 15 | `sentence`/`paragraph`，`sentence` 会前置 | LIBSPEC §sentence / §paragraph | 正确 |
| 16 | `category` 默认 `Uncategorized`，9 个允许值 | LIBSPEC §category 列表 | 正确 |
| 17 | `url` 用于 Library Manager 的 More info | LIBSPEC §url | 正确 |
| 18 | `architectures` 默认 `*`，架构不匹配影响选库 | LIBSPEC §architectures；BUILD 架构兼容优先规则 | 正确 |
| 19 | `depends` 可带版本约束 | LIBSPEC §depends（含 `(>=1.0.0)` 示例） | 正确 |
| 20 | `includes` 缺省时加入 `src/` 根下所有 `.h` | LIBSPEC §includes | 正确 |
| 21 | `dot_a_linkage` 需要 1.5 目录结构 | LIBSPEC §dot_a_linkage | 正确 |
| 22 | `precompiled` 的 `true`/`full`、`src/{build.mcu}`、`lib` 前缀 | LIBSPEC §Precompiled binaries | 正确 |
| 23 | `ldflags` 追加链接参数 | LIBSPEC §ldflags | 正确 |
| 24 | 「最小可用」`library.properties` 只写 4 个字段 | 与 LIBSPEC「所有字段必填」矛盾；已补 `maintainer`/`sentence`/`paragraph`/`category`/`url` | 已改正 |
| 25 | include 搜索顺序：sketch → 库 → 核心 → 工具链 | BUILD §Dependency Resolution：预定义路径为核心库、variant、标准系统目录；都没有才搜已安装库 | 已改正 |
| 26 | 多个库同名头文件「按字母序取第一个」 | BUILD：按 `--library`、架构兼容、库名/文件夹名匹配、架构优化、位置、closest-match 依次裁决，字母序是最后一条 | 已改正 |
| 27 | 两个库都提供 `config.h` 会撞车 | BUILD：只有一个库被选中，另一个对该 include 不可见 | 正确 |
| 28 | `.ino` 自动生成函数原型 | BUILD §Pre-Processing | 正确 |
| 29 | 所有 `.ino` 合并成一个编译单元 | BUILD：所有 .ino 拼接后加 .cpp 扩展名 | 正确 |
| 30 | 每个库单独编译成 `.o` | BUILD 的按库编译模型 | 正确 |
| 31 | 只用到的 `.cpp` 才被链接 | 静态库按需链接（链接器只取被引用的目标文件） | 正确 |
| 32 | 两个 `.ino` 定义同名全局变量会重复定义 | 合并为同一编译单元的直接后果 | 正确 |
| 33 | `.cpp` 用 `.ino` 的变量必须 `extern` | 不同编译单元，C++ 链接规则 | 正确 |
| 34 | 构造函数不碰硬件、初始化放 `begin()` | 全局对象在 `main()` 前构造；工程约定 | 正确 |
| 35 | C/C++ 混编要 `extern "C"` | C++ 名称修饰规则；BUILD 亦提醒 .c 声明要包 `extern "C"` | 正确 |
| 36 | DHT 示例按 DHT22 的 16 位格式解码（含符号位） | 常见 DHT22 库的 16 位格式；原文 goal 写「读 DHT11」、类默认 `type=11`，与实际解码不一致，已统一为 DHT22/16 位并注明换型号要对照手册 | 已改正 |
| 37 | `keywords.txt` 四字段、单个真 tab 分隔 | LIBSPEC §keywords.txt format | 正确 |
| 38 | `KEYWORD1/2/3`、`LITERAL1/2` 的类别含义 | LIBSPEC §KEYWORD_TOKENTYPE 表 | 正确 |
| 39 | `RSYNTAXTEXTAREA_TOKENTYPE` 覆盖上一列（IDE 1.6.5+） | LIBSPEC §RSYNTAXTEXTAREA_TOKENTYPE | 正确 |
| 40 | 例程是最便宜的文档与门禁 | 工程判断 | 正确 |
| 41 | semver 定版本、打 tag、索引器按 tag 抓版本 | LIBSPEC / library-registry 的收录流程 | 正确 |
| 42 | 根目录有 `.development` 时索引器不收录该版本 | LIBSPEC §Development flag file 原文 | 正确 |
| 43 | 向 `arduino/library-registry` 提 PR 收录 | library-registry README | 正确 |
| 44 | `architectures` 只是声称，兼容性靠编译矩阵 | 工程建议；与 BUILD 的架构匹配规则一致 | 正确 |
| 45 | `ARDUINO_ARCH_ESP32` / `ARDUINO_ARCH_AVR` 宏与 `#error` 隔离 | Arduino core 的架构宏约定 | 正确 |
| 46 | `idf_component_register()` 的 SRCS/INCLUDE_DIRS/PRIV_INCLUDE_DIRS/REQUIRES/PRIV_REQUIRES/LDFRAGMENTS/EMBED_TXTFILES | IDFBUILD §Component CMakeLists | 正确 |
| 47 | `COMPONENT_LIB` 是组件内部库目标、组件名默认取目录名 | IDFBUILD 原文 | 正确 |
| 48 | `idf.py add-dependency "espressif/arduino-esp32^4.0.0"`、`CONFIG_FREERTOS_HZ=1000`、Autostart/`initArduino()`、`main.c`→`main.cpp`、参考资料 6 条可访问 | IDFCOMP 原文逐条；sources 6/6 返回 200 | 正确 |

## 3. storage.mdx（52 条）

| # | 断言（摘要） | 证据 | 结论 |
| --- | --- | --- | --- |
| 1 | NVS 是键值库，掉电安全、写坏一半可恢复 | NVS §Overview（页/条目日志式结构） | 正确 |
| 2 | NVS 追加写、旧值作废，不做原地修改 | NVS §Flash Wear Levelling：Set operations append new data | 正确 |
| 3 | LittleFS 元数据成对写 + CRC32 | LFS §Metadata pairs | 正确 |
| 4 | SPIFFS 掉电「容易整卷损坏」 | 过度：SPIFFS 文档为 power loss **could** result in corruption，且可用 `esp_spiffs_check` 恢复 | 已改正 |
| 5 | FAT「无事务，写到一半就会损坏」 | 过度：FAT 文档只说明 `f_sync` 与一致性选项，没有「必损坏」的断言；已改为「没有日志式事务，可能留下不一致」 | 已改正 |
| 6 | subtype：nvs 0x02、nvs_keys 0x04、fat 0x81、spiffs 0x82、littlefs 0x83 | PART §SubType 列表 | 正确 |
| 7 | LittleFS 需额外组件（joltwallet/littlefs） | ESP-IDF littlefs 示例 README：component managed via IDF component manager | 正确 |
| 8 | 页 4096 B、页头 32 B、状态位图 32 B、126×32 B | NVS §Structure of a Page 图 | 正确 |
| 9 | 页头 = 状态 4 + 序号 4 + 版本 1 + 未用 19 + CRC32 4 | NVS 页结构图逐字段 | 正确 |
| 10 | 条目 = NS 1 + Type 1 + Span 1 + ChunkIndex 1 + CRC32 4 + Key 16 + Data 8 | NVS §Structure of Entry | 正确 |
| 11 | 126 倍擦写降低 | NVS §Flash Wear Levelling："factor of 126"（限单条目类型） | 正确 |
| 12 | 键名 15 字符（不含 `\0`） | NVS §Keys | 正确 |
| 13 | 命名空间 15 字符、单分区最多 254 个 | NVS §Namespaces | 正确 |
| 14 | 字符串 4000 B（含 `\0`） | NVS §Values | 正确 |
| 15 | blob 508000 B 或 97.6%−4000 B | NVS §Values | 正确 |
| 16 | 默认分区 `0x6000`，「两个内置表都是这个值」 | PART §Built-in Partition Tables：单工厂 0x6000，双 OTA 0x4000 | 已改正 |
| 17 | 最小 12 KB（3 页，至少 1 页空） | NVS §Partition Size | 正确 |
| 18 | 只读 NVS 可小到 4 KB | NVS §Partition Size；PART `readonly` | 正确 |
| 19 | RAM 22 KB/MB、5.5 KB/1000 键 | NVS §RAM Footprint 原文 | 正确 |
| 20 | 初始化约 0.5 s/1000 键 | NVS §Initialization 原文 | 正确 |
| 21 | PSRAM 模式整数操作慢约 2.5 倍 | NVS §RAM Footprint 原文 | 正确 |
| 22 | 不 `nvs_commit()` 不保证落盘 | NVS API：`nvs_commit` 说明；`nvs_set_*` 注释 | 正确 |
| 23 | 首次启动走 `ESP_ERR_NVS_NOT_FOUND` 默认值 | NVS API 返回码 | 正确 |
| 24 | `NO_FREE_PAGES`/`NEW_VERSION_FOUND` 的 erase 处置 | NVS API 返回码与初始化示例 | 正确 |
| 25 | 写读类型必须一致 | NVS API（类型不匹配报错） | 正确 |
| 26 | 支持 float/double，且与 FPU 无关 | NVS §Values 原文 | 正确 |
| 27 | `nvs_get_str/blob` 的 length 是输入输出参数，可两段式读 | NVS API：out_value 可为 NULL，length 返回所需长度（WinAPI-style） | 正确 |
| 28 | 键名/命名空间长度是常见坑 | 与 12/13 条同源 | 正确 |
| 29 | 单条 >4 KB 或每秒写一次就该换文件系统 | 工程判断；NVS 文档「many small values」建议 | 正确 |
| 30 | 多分区 `nvs_flash_init_partition()` / `nvs_open_from_partition()` | NVS API 函数签名 | 正确 |
| 31 | 分区 label 最长 16 字节（含 `\0`） | PART §Name field | 正确 |
| 32 | `nvs_create_partition_image(cfg partitions_cfg.csv FLASH_IN_PROJECT)`，CSV 列 key,type,encoding,value | NVS §NVS Partition Generator Utility | 正确 |
| 33 | 只读分区用 `NVS_READWRITE` 打开返回 `ESP_ERR_NOT_ALLOWED` | PART §Flags（readonly）原文 | 正确 |
| 34 | LittleFS 不在 ESP-IDF 核心，需组件；subtype 仍是 0x83 | ESP-IDF littlefs 示例 README；PART 0x83 | 正确 |
| 35 | `base_path`/`partition_label`/`format_if_mount_failed` 字段 | JOLT `esp_vfs_littlefs_conf_t` | 正确 |
| 36 | 挂载参数含 `max_files` | 当前 `esp_littlefs.h` 已无 `max_files`（README：removed the file limit），改为 `grow_on_mount` | 已改正 |
| 37 | `format_if_mount_failed` 生产环境一律 false | 语义：挂载失败即格式化整块介质 | 正确 |
| 38 | `fclose()` 时 LittleFS 提交文件改动 | JOLT `esp_littlefs.c`：close 路径调用 `vfs_littlefs_fsync` | 正确 |
| 39 | 三机制：metadata pair、CObW、global state | LFS §Metadata pairs / §CObW / §Global state | 正确 |
| 40 | 孤儿扫描 O(n²) 两两比较 | LFS："Finding orphans and half-orphans ... O(n²) comparison" | 正确 |
| 41 | 小日志最坏 4 倍元数据开销 | LFS："in the worst case a small log costs 4x the size of the original data" | 正确 |
| 42 | SPIFFS 目录是平铺的 | SPIFFS §Notes：does not support directories | 正确 |
| 43 | LittleFS 速度「快」、SPIFFS「慢」 | 绝对化且无来源；已改为「通常更快 / 通常更慢」，并注明 SPIFFS 写入耗时不确定、不是实时栈 | 已改正 |
| 44 | `fflush()` 只交给 VFS，`fsync(fileno(f))` 才落盘 | POSIX/VFS 语义；JOLT 实现 `fsync_p` | 正确 |
| 45 | 临时文件 + fsync + rename 原子替换 | LFS 的原子 rename 保证 | 正确 |
| 46 | 追加日志每条 `fsync` 最多丢最后一条 | 工程建议；与 44 条同源 | 正确 |
| 47 | 寿命 ≈ E × 分区容量 ÷ 每天写入量 | 磨损均衡算术定义 | 正确 |
| 48 | 10 万 × 24 KB = 2.4 GB；100×32 B = 3.2 KB/天；≈75 万天 | 算术复算（2.4e9/3.2e3 = 750000） | 正确 |
| 49 | 每秒 1 KB = 84 MB/天；10 万 ×1 MB ÷84 MB ≈1200 天 ≈3 年；8 MB →24 年 | 算术复算（MiB 口径：86400 KB/1024 = 84.4 MiB；100000/84.4 ≈1185 天） | 正确 |
| 50 | WL 扇区默认 512 B | 错：Kconfig `WL_SECTOR_SIZE` 默认 4096；512 B 是省 RAM 模式（默认安全模式） | 已改正 |
| 51 | WL 512 B 性能模式断电丢 4096 B、安全模式可恢复 | WL §Performance/Safety mode 原文 | 正确 |
| 52 | FAT `link()` 复制、`unlink()` 打开文件 `EBUSY`、`.`/`..` 不支持、`IMMEDIATE_FSYNC`、最小分区 32/20/28 KB、长名 255、7 条参考资料可访问 | FAT 文档逐条；PART/WL 最小尺寸表；sources 7/7 返回 200 | 正确 |

## 4. 01-six-step.mdx（50 条）

| # | 断言（摘要） | 证据 | 结论 |
| --- | --- | --- | --- |
| 1 | BLDC 定子三相集中绕组、转子永磁、无电刷 | AN885 §BLDC Motor Structure | 正确 |
| 2 | 定子磁场领先转子约 90 电角度时转矩最大 | AN1160 原文：90 electrical degrees ahead | 正确 |
| 3 | 每 60 电角度换一次相，一周期六步 | AN885/AN1160 六步定义 | 正确 |
| 4 | E = N·l·r·B·ω 及变量含义 | AN885 Eq.1（第 12 页） | 正确 |
| 5 | 反电势与转速成正比 | AN885 同节 | 正确 |
| 6 | 高速反电势顶住母线，转速有上限 | AN885 同节（drooping torque curve） | 正确 |
| 7 | 低速反电势太小，无感必须开环启动 | AN885 §Sensorless Control 原文 | 正确 |
| 8 | 梯形反电势（BLDC）与正弦反电势（PMSM） | AN885 Figure 1/2 | 正确 |
| 9 | 正弦驱动转矩更平稳但成本更高 | AN885 原文（extra cost） | 正确 |
| 10 | 六步每相导通 120°、悬空 60° | AN885/AN1160 换相序列 | 正确 |
| 11 | 电角度 = 机械角度 × 极对数 | 电机学定义 | 正确 |
| 12 | 常见电机 2～8 对极「AN885 第 3 页」 | AN885 该句在 PDF/印刷第 4 页 | 已改正 |
| 13 | 4 对极 3000 rpm → 50 Hz 机械、200 Hz 电、5 ms、0.83 ms/扇区 | 算术：3000/60=50；×4=200；1/200=5 ms；/6=0.833 ms | 正确 |
| 14 | 7 对极 10000 rpm → 约 1167 Hz、0.14 ms/扇区 | 算术：10000/60×7=1166.7；1/1166.7/6=0.143 ms | 正确 |
| 15 | 1 对极 50000 rpm → 60° 约 0.2 ms | 算术：50000/60=833 Hz；1/833/6=0.2 ms | 正确 |
| 16 | 每扇区两相励磁、一相不励磁，悬空相是观测窗口 | AN1160 原文（two energized, one not） | 正确 |
| 17 | 120° 导通的两个理由（悬空窗口、电流路径明确） | AN1160 原文 + 电路推理 | 正确 |
| 18 | 180° 导通不属于六步，过零法失效 | 定义与 AN885/AN1160 的 120° 方案 | 正确 |
| 19 | 换相表六步的上/下桥与悬空相 | DRV8308 Table 2（DIR=1）逐行核对 U/V/W→A/B/C | 正确 |
| 20 | 霍尔序列 001→011→010→110→100→101 | DRV8308 Table 2 DIR=1 的 states 1～6 | 正确 |
| 21 | 悬空相过零方向（A↑、B↓、C↑、A↓、B↑、C↓） | 由 Table 2 的导通顺序推导；每相在「低→悬空→高」窗口上升，反之下落 | 正确 |
| 22 | 过零在换相后 30°、也在下次换相前 30° | AN1160 §Zero-Crossing Detection 原文 | 正确 |
| 23 | 霍尔可 60° 或 120° 安装，顺序由电机厂定 | AN885 §Hall Sensors 原文 | 正确 |
| 24 | AN885 Table 3 是 60° 例子，含 000/111 | AN885 Table 3（序列 001,000,100,110,111,011） | 正确 |
| 25 | 120° 安装不会出现 000/111 | DRV8308 Table 2：1X/2X 为 illegal input combinations | 正确 |
| 26 | 120° 安装状态顺序写作 001、101、100、110、010、011 | 该顺序是反转序列；与 Table 2/校准节的正向序列不一致 | 已改正 |
| 27 | dsPIC33AK 有 Hall State Error 中断，000/111 置位 | DS33AK §20.7.1：HSERRIRQ 在 QEIxSTAT[19] 置位 | 正确 |
| 28 | 霍尔电源 4～24 V、电流 5～15 mA、开集电极需上拉 | AN885 §Hall Sensors 原文 | 正确 |
| 29 | `k_high`/`k_low` 与换相表逐行一致 | 页内数组逐行核对（B/C、A/C、A/B、C/B、C/A、B/A） | 正确 |
| 30 | `k_hall_to_step` 映射与表一致 | 1→1、3→2、2→3、6→4、4→5、5→6；0/7 非法 | 正确 |
| 31 | 霍尔中断要同一时刻读三路，避免拼接假状态 | 工程推理（异步读的竞态） | 正确 |
| 32 | 非法状态应关断输出并报故障，不要猜 | DRV8308 将 1X/2X 判为非法；安全设计 | 正确 |
| 33 | 中断预算：4 对极 3000 rpm 的 60° 为 0.83 ms | 与第 13 条同源 | 正确 |
| 34 | SPRABQ7A 用电阻分压 + 虚拟中性点 / 软件算中性点 | SPRABQ7A §4.3 原文 | 正确 |
| 35 | 过零点处三相反电势之和为零，Va+Vb+Vc=3Vn | SPRABQ7A §4.3 公式与说明 | 正确 |
| 36 | 分压滤波电容 nF 级 | SPRABQ7A §4.3 原文 | 正确 |
| 37 | 24 V/3.3 V 分压比约 7.3，取 10:1 | 算术：24/3.3=7.27 | 正确 |
| 38 | 30° 延迟 `v_timer/12`，「v_timer 是上一次电周期采样计数」 | SPRABQ7A：v_timer 统计的是 previous **revolution**（整圈）的采样数；已改 | 已改正 |
| 39 | 过零间隔是 60°，取一半为 30° | 推理：相邻过零相差一个扇区 60°；与 AN1160 的 30° 一致 | 正确 |
| 40 | NOISE_WIN：换相后丢弃最初几次扫描 | SPRABQ7A §4.3 原文 | 正确 |
| 41 | 超前角「30° 减去滤波时间，再减超前角」 | 符号错：AN1160 为 30° **加上**滤波器延迟，**减去** phase advancing degrees | 已改正 |
| 42 | 四种过零实现（VBUS/2、虚拟中性点、ADC 软件、专用比较器） | AN1160 §Detecting BEMF Zero-Crossing + SPRABQ7A | 正确 |
| 43 | 硬斩波上下管同开同关、只需三路脉冲 | SPRABQ7A 原文 | 正确 |
| 44 | 软斩波下桥常通、只斩上桥、需六路 PWM | SPRABQ7A 原文 | 正确 |
| 45 | PWM 频率至少为最高电频率 10 倍 | AN885 原文 rule of thumb | 正确 |
| 46 | 16～25 kHz 避开人耳、兼顾开关损耗 | 工程经验，非数据手册数字 | 正确 |
| 47 | ΔI ≈ V×D/(L×f) | 电感电流纹波公式 | 正确 |
| 48 | DRV8353 死区 50/100/200/400 ns，H/W 固定 100 ns；VSENSE 0.25/0.5/0.75/1 V；VDS 0.06～2 V；OCP_DEG 1/2/4/8 µs；倍压电荷泵支持 100% 占空比 | DRV8353 电气特性表（tDEAD）、SEN_LVL、VDS_LVL/OCP_DEG 寄存器表、§8.3.1.3 | 正确 |
| 49 | AN1160 示例对齐正好 200 ms；维持时间做 PI 训练 | AN1160 第 15 页图 13 与 §Start-up Sequence | 正确 |
| 50 | 启动代码的 2 s 超时有效 | 原代码每步都刷新 `g_t0`，超时判断永远不成立；已新增 `g_ramp_t0` 作为整体超时基准。故障表、验证 8 步、参考资料 5 条可访问（sources 5/5 返回 200） | 已改正 |

## 5. 来源实测

`sources --round`（只含本线 4 个 V 任务的临时 round）：23 个 URL，失败 0 / 23，全部 200。

| URL | 状态 |
| --- | --- |
| https://docs.zephyrproject.org/latest/services/smf/index.html | 200 |
| https://www.state-machine.com/qpc/ | 200 |
| https://www.freertos.org/Documentation/02-Kernel/02-Kernel-features/01-Tasks-and-co-routines/00-Tasks-and-co-routines | 200 |
| https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/wdts.html | 200 |
| https://arduino.github.io/arduino-cli/1.6/library-specification/ | 200 |
| https://arduino.github.io/arduino-cli/1.6/sketch-build-process/ | 200 |
| https://docs.espressif.com/projects/arduino-esp32/en/latest/esp-idf_component.html | 200 |
| https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/build-system.html | 200 |
| https://semver.org/ | 200 |
| https://github.com/arduino/library-registry | 200 |
| https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/nvs_flash.html | 200 |
| https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/fatfs.html | 200 |
| https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/wear-levelling.html | 200 |
| https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/storage/spiffs.html | 200 |
| https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/partition-tables.html | 200 |
| https://github.com/littlefs-project/littlefs/blob/master/DESIGN.md | 200 |
| https://components.espressif.com/components/joltwallet/littlefs | 200 |
| https://ww1.microchip.com/downloads/en/Appnotes/00885a.pdf | 200 |
| https://ww1.microchip.com/downloads/en/AppNotes/01160b.pdf | 200 |
| https://www.ti.com/lit/an/sprabq7a/sprabq7a.pdf | 200 |
| https://www.ti.com/lit/ds/symlink/drv8308.pdf | 200 |
| https://www.ti.com/lit/ds/symlink/drv8353.pdf | 200 |
| https://onlinedocs.microchip.com/oxy/GUID-D6315DA4-4399-4D39-80F4-F1F66A173640-en-US-4/GUID-D2200056-E6D2-42A7-9368-AD030724D356.html | 200 |

另外实测（本机，全部 exit 0）：

- `gate --round`（仅 4 个 V 任务，`--strict`）：4 页，错误 0，告警 0。
- `check_docid.py`：所有 id 与文件名一致。
- `check_jsx_safe.py`（4 页）：0 处 JSX 风险 `<`。
- `check_links.py`：全部有效。
- `check_mdx_all.py`：751 文件，0 问题。
- `check_frontmatter.py`：751 文件，0 问题。
- `check_sidebar.js`：sidebars.ts OK（借主工作区 node_modules junction，跑完已删除，主工作区 typescript 仍在）。
- 按键断言用 clang 23.1.1 `-std=c11 -Wall -Wextra` 重编重跑，输出为空、退出码 0（12 条 assert 全过）。

本步按流程未跑 `npm run build`，留给复核步骤统一构建。

## 6. 20 处改动清单

| 页面 | 位置 | 改动 |
| --- | --- | --- |
| state-machine | §7 规则表 | 兄弟切换条目改为「最浅共同祖先 entry/exit 不执行（自转移除外）」 |
| state-machine | §8 看门狗段 | 明确 `esp_task_wdt_reset()` 是喂狗而非复位；复位开关是 `CONFIG_ESP_TASK_WDT_PANIC` |
| state-machine | §7 SMF 代码前 | 补「下面是节选，省略了状态枚举与 conn_obj 的定义」 |
| 02-library | §1 最小 `library.properties` | 补齐 maintainer/sentence/paragraph/category/url；url 用 example.com 占位；删掉不成立的 `depends=Wire`（DHT 是单总线器件，不依赖 I2C） |
| 02-library | §3 include 搜索顺序表 | 改为 sketch → 核心/variant → 工具链标准头 → 已安装库 |
| 02-library | §3 同名头文件段 | 改为 arduino-cli 优先级链，字母序是最后一条 |
| 02-library | §5 目标与类声明 | 目标由「DHT11」改为「DHT」并注明示例按 DHT22 16 位格式；构造函数默认 `type=22`，与实际解码一致 |
| storage | §1 选型表 | SPIFFS 改为「掉电可能损坏，需 esp_spiffs_check 修复」；FAT 改为「没有日志式事务，可能留下不一致」 |
| storage | §2.1 分区行 | 改为「内置示例 0x6000；最小 0x3000」 |
| storage | §2.2 默认分区行 | 单工厂 0x6000、双 OTA 0x4000 |
| storage | §4 挂载代码/参数表 | 删除已不存在的 max_files，改用 grow_on_mount |
| storage | §4 对比表 | SPIFFS 掉电与速度两行改为有来源的表述 |
| storage | §6 磨损均衡段 | 默认扇区 4096 B，512 B 为省 RAM 模式，安全模式为默认 |
| storage | §6 算例 | 「一条 32 B 条目」限定为 32 位整数 |
| storage | §7 SD 卡段 | 「必配」降级为「常见做法，以卡与板子手册为准」 |
| storage | 参考资料 | WL 默认扇区、分区表两个 nvs 尺寸、joltwallet 字段变化、补 SPIFFS 文档 |
| six-step | §电角度 | AN885 第 3 页 → 第 4 页 |
| six-step | §120°/60° 表 | 120° 状态顺序改为正向 001→011→010→110→100→101 |
| six-step | §过零延迟 / §超前角 | v_timer 改为「整圈采样计数」；超前角改为 30°+滤波延迟−超前角 |
| six-step | §启动代码 / §验证 / 参考资料 | 修 2 s 超时基准；手动慢转顺序与正向表统一；补页码与 v_timer 口径 |

以上改动都只动分给本线的 4 个文件；没有新增/删除页面，没有碰 sidebars.ts、E1/E2/Q 任务页与 wiki_state.json。
