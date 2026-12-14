# 第 22 轮校验线 V：逐条核对记录

- 分支：`kettu/session-c92b70-verify-14`（worktree `kettu-session-c92b70-ver-5c1d7cc5`）
- 范围：round-022.json 分给 V 线的 4 项（第 21 轮新建/扩写、首次过 V）
- 资料口径：芯片数据手册/参考手册、厂商文档、语言与框架官方文档、GNU 工具链手册、内核文档、man-pages；不认博客与百科
- 方法：PDF 用 `pdftotext -layout` 抽文本，HTML 转纯文本后逐条检索原文；源码用 raw 原文件
- 结论口径：正确 / 已改正 / 无法核实并降级表述；另列「补注」（原文不算错，但按原文补一句前提）

| 页面 | 断言 | 正确 | 已改正 | 无法核实并降级 | 补注 |
| --- | --- | --- | --- | --- | --- |
| docs/software/architecture/01-layers.mdx | 51 | 49 | 2 | 0 | 0 |
| docs/software/architecture/02-events-state.mdx | 50 | 48 | 2 | 0 | 0 |
| docs/chips/stm32/link-script.mdx | 95 | 89 | 5 | 1 | 1 |
| docs/chips/stm32/pool-allocator.mdx | 64 | 56 | 8 | 0 | 0 |
| 合计 | 260 | 242 | 17 | 1 | 1 |

> 断言 = 逐条列出、逐条给结论的可核查事实（API 名与签名、文档章节/表号、寄存器位、地址与数值、源码行为）。设计约定与经验建议（分层职责表、背压策略表、OOM 策略等）不计入断言，单列在每页最后一组。

## 零、资料版本（全部本机实测可打开）

- Espressif ESP-IDF v6.1.1（stable）文档：Build System、Hardware Abstraction、Running Applications on Host、Watchdogs、IDF FreeRTOS（SMP）、v6.0 迁移指南（Legacy I2C EOL）；v5.5 源码 `driver/i2c.h`、`esp_driver_gpio/include/driver/gpio.h`；esp-mqtt `include/mqtt_client.h`。
- Zephyr 最新文档：Modules、Message Queues、Interrupts、Build/Kconfig。
- FreeRTOS-Kernel `main`：`queue.c`、`heap_1.c` ～ `heap_5.c`、`include/task.h`；freertos.org 的任务、xQueueSend、内存管理三页（均 200）。
- Quantum Leaps QP/C 8.1.7 Reference Manual：Conceptual Model、Example Projects。
- GNU binutils：ld 的 MEMORY、Output Section Type、Output Section LMA、PROVIDE、Orphan Sections、Input Section Keep；objcopy。
- GCC 14.2 手册 Common Variable Attributes；man7 `malloc(3)`；Linux 内核 Memory Allocation Guide 与 slab 文档；ThrowTheSwitch Unity。
- ST：RM0008 Rev 21（本地 PDF 13.1 MB，抽文本 3.67 MB）、RM0090 Rev 23（21.4 MB，5.70 MB）、DS5319 Rev 20（1.97 MB，398 KB）。

## 一、01-layers（51 条）

依据：ESP-IDF v6.1.1 Build System / Hardware Abstraction / Host；Zephyr Modules / Build-Kconfig；QP/C 8.1.7 Example Projects；esp-mqtt `mqtt_client.h`；ESP-IDF v5.5 `driver/i2c.h`、`driver/gpio.h`；FreeRTOS `task.h`；Unity `unity.h`。

| # | 断言组 | 依据 | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| A1 | driver → HAL → LL → 寄存器头的逐层依赖；LL 不保证线程安全、由上层保证寄存器不被并发访问；HAL 不含队列/信号量/互斥量，同步留给 driver | ESP-IDF Hardware Abstraction（含 "LL functions are not thread-safe" 与 "HAL functions should not contain any OS primitives such as queues, semaphores, mutexes" 原文） | 5 | 正确 |
| A2 | REQUIRES 收公开头文件依赖并传递给依赖者；PRIV_REQUIRES 只收源文件依赖、不向上传递；CMake 上等价于 PUBLIC/PRIVATE；main 自动依赖全部组件；循环依赖时 CMake 把库名重复两次、仍可能 undefined reference，首选重构 | ESP-IDF Build System：Component Requirements、Main Component Requirements、Circular Dependencies | 7 | 正确 |
| A3 | `INCLUDE_DIRS` 对依赖者可见；`PRIV_INCLUDE_DIRS` 只加进本组件源文件的搜索路径 | ESP-IDF Build System：`idf_component_register` 参数表（"added to the include search path for this component's source files only"） | 3 | 正确 |
| A4 | 主机目标命令 `idf.py --preview set-target linux`；主机应用要 `set(COMPONENTS main)`；COMPONENTS 用来裁组件；CMock 与 FreeRTOS POSIX/Linux 模拟器两条路；实验特性、API 不保证稳定；模拟不能完整代表目标板，目标板测试仍要做 | ESP-IDF Running Applications on Host | 8 | 正确 |
| A5 | `zephyr/module.yml` 是模块描述文件；`name`、`build.cmake`、`build.kconfig` 三个键；模块经 west 或 `ZEPHYR_MODULES` 被发现；`cmake` 默认 `zephyr` | Zephyr Modules：Module description file、`ZEPHYR_MODULES` | 6 | 正确 |
| A6 | ESP-IDF 的 `sdkconfig` 保存整个工程唯一一份配置、`menuconfig` 生成 `CONFIG_*`；Zephyr 的 Kconfig 输出 `autoconf.h` | ESP-IDF Build System："Project configuration is held in a single file ... exactly one project configuration"；Zephyr Build/Kconfig："output from Kconfig is a header file autoconf.h" | 3 | 正确 |
| A7 | 参考条目 5 的描述应与 QP/C Example Projects 页内容一致（按开发板组织的示例、`examples/posix-win32` 在主机跑） | QP/C 8.1.7 Example Projects | 2 | 已改正（原描述「BSP 只放硬件相关代码」在该页没有对应原文） |
| A8 | Unity 是纯 ANSI C 的单元测试框架，提供断言与测试运行器 | ThrowTheSwitch Unity | 2 | 正确 |
| A9 | 旧版 I2C 主机 API `i2c_master_write_read_device(port, addr, wbuf, wlen, rbuf, rlen, ticks)` 的 7 个参数顺序与 `esp_err_t` 返回 | ESP-IDF v5.5 `driver/i2c.h`（v6.0 起标 EOL、计划 v7.0 移除，v6.1.1 仍可用） | 3 | 正确 |
| A10 | `gpio_set_level(gpio_num_t, uint32_t)`；`vTaskDelay(TickType_t)`；`pdMS_TO_TICKS` | ESP-IDF v5.5 `driver/gpio.h`；FreeRTOS `task.h` | 3 | 正确 |
| A11 | 示例里的 `mqtt_publish()` 不是 ESP-IDF API；应为 `esp_mqtt_client_publish(client, topic, data, len, qos, retain)`（6 参数、返回 int） | esp-mqtt `mqtt_client.h` 第 594 行 | 2 | 已改正 |
| A12 | 函数表 `const` 放 Flash；每个实例多一个指针，32 位机 4 字节 | C 对象布局与 ARM 32 位 ABI（推理，非文档断言） | 2 | 正确 |
| A13 | `idf_component_register(SRCS/INCLUDE_DIRS/REQUIRES/PRIV_REQUIRES)`、`add_library`、`target_include_directories(PUBLIC/PRIVATE)` 的语义 | ESP-IDF Build System 的 CMake 等价说明；CMake 目标属性 | 3 | 正确 |
| A14 | `TEST_ASSERT_EQUAL_INT(expected, actual)`；测试替身与驱动实现共用公开头文件 | Unity `unity.h`；页面代码自洽 | 2 | 正确 |

**设计约定（不计入断言）**：五层职责表、依赖方向、失败回滚顺序、迁移六步、症状→层表、四问自检，都是工程约定，按「能不能替换最底层」这一判据自洽，没有可指认的外部原文，不作事实断言。

### 已改正（2 条）

1. 坏结构示例的 `mqtt_publish("home/temp", &t, sizeof(t))` → `esp_mqtt_client_publish(s_mqtt, "home/temp", (const char *)&t, sizeof(t), 0, 0)`，并在代码首行注明 `s_mqtt`/`cmd` 定义省略。依据：esp-mqtt `mqtt_client.h` 的签名；`mqtt_publish` 在 ESP-IDF 中不存在。
2. 参考条目 5 的描述「BSP 只放硬件相关代码，应用代码保持可移植、可测试」→「示例工程如何按开发板组织，以及同一份应用在主机（`examples/posix-win32`）与目标板两种方式下运行」。依据：QP/C Example Projects 页只讲示例与板卡，没有 BSP 方法论的原文。

### 核对后未改的关键值

- `REQUIRES`/`PRIV_REQUIRES` 的传递性与 main 的特殊待遇；循环依赖「重复两次→undefined reference→重构」。
- `idf.py --preview set-target linux`、`set(COMPONENTS main)`、CMock、POSIX 模拟器、实验特性两条边界。
- Zephyr `module.yml` 三键、`ZEPHYR_MODULES`、`autoconf.h`。
- 旧版 I2C 七参数顺序、`gpio_set_level`、`vTaskDelay`、Unity 断言宏。
- 函数表 `const` 进 Flash、实例多一个指针（32 位 4 字节）。

## 二、02-events-state（50 条）

依据：FreeRTOS-Kernel `queue.c`、`task.h`；Zephyr Message Queues / Interrupts；QP/C 8.1.7 Conceptual Model；ESP-IDF Watchdogs 与 IDF FreeRTOS（SMP）。

| # | 断言组 | 依据 | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| B1 | 队列创建时固定长度与元素大小；数据按值拷贝；`xQueueSend` 可阻塞指定 tick；ISR 必须用 `xQueueSendFromISR` 且不能阻塞 | FreeRTOS `queue.c`（`uxLength`/`uxItemSize`、`prvCopyDataToQueue`）；xQueueSend 文档 | 6 | 正确 |
| B2 | `queueOVERWRITE` 的断言要求队列长度为 1；只适用于「最新值」语义 | `queue.c` 第 962 行 `configASSERT( !( ( xCopyPosition == queueOVERWRITE ) && ( pxQueue->uxLength != 1 ) ) )` | 2 | 正确 |
| B3 | Zephyr 消息队列是固定大小元素的环形缓冲；ISR 可投递但不能等待；`k_msgq_purge()` 清空；大元素建议传指针；环形缓冲不要求对齐 | Zephyr Message Queues | 7 | 正确 |
| B4 | ISR 应快速执行；耗时处理下沉到线程；许多内核 API 只能线程调用，`k_is_in_isr()` 用于区分 | Zephyr Interrupts（原文 "An ISR should execute quickly to ensure predictable system operation"） | 4 | 正确 |
| B5 | 主动对象各有事件队列与执行上下文；事件异步投递；run-to-completion；shared-nothing 不是框架强制、要应用自己守；支持层次状态 | QP/C Concept：Active Objects、Run-to-Completion、Shared-Nothing Principle（"QP/C Framework component by itself cannot ... enforce the shared-nothing principle"） | 5 | 已改正 1 条（原文把 shared-nothing 写成模型自动成立的结论） |
| B6 | QS 追踪覆盖状态进入/退出、事件投递、时间事件，可经串口送主机解码 | QP/C Example Projects（QS trace instrumentation、Q-Spy） | 2 | 正确 |
| B7 | TWDT 默认监视每个核的 IDLE；`esp_task_wdt_add()` 订阅、`esp_task_wdt_reset()` 喂狗；超时默认打印警告+回溯；`CONFIG_ESP_TASK_WDT_PANIC` 可改成 panic/复位；超时至少覆盖单任务最长一次 CPU 独占 | ESP-IDF Watchdogs：TWDT 段与故障排查段 | 6 | 正确 |
| B8 | IWDT 专抓「中断被屏蔽太久」，临界区过长也会触发 | ESP-IDF Watchdogs：IWDT 段 | 2 | 正确 |
| B9 | IDF SMP 的临界区用自旋锁实现；自旋锁类型是 `portMUX_TYPE`；`taskENTER_CRITICAL(&spinlock)` 带参数；只关本核中断不够 | ESP-IDF IDF FreeRTOS：Critical Sections（"critical sections in IDF FreeRTOS are implemented using spinlocks"） | 3 | 已改正 1 条（补上 SMP 版 API 与参数） |
| B10 | `TickType_t` 位宽由移植层配置；无符号减法转有符号比较；2^31 tick 上限；1 ms tick 约 24.8 天 | FreeRTOS `task.h`/`FreeRTOSConfig.h` 的 `configUSE_16_BIT_TICKS`；算术复算（2^31 ms = 24.855 天） | 4 | 正确 |
| B11 | `xQueueCreate`、`xQueueSend`、`xQueueSendFromISR`、`xQueueReceive`、`xTaskGetTickCount`、`xTaskGetTickCountFromISR`、`portYIELD_FROM_ISR`、`esp_task_wdt_reset` 的名称与用途 | FreeRTOS `queue.c`/`task.h`；ESP-IDF Watchdogs | 9 | 正确 |

**设计约定（不计入断言）**：三种事件模型对比、队列长度估算式、四种背压、两种状态机写法与代价表、喂狗位置表、事件日志布局、八条坑表。

### 已改正（2 条）

1. 「主动对象之间只通过事件通信，不共享数据，因此不需要互斥锁」→ 补前提：shared-nothing 是应用要守的纪律，QP/C 文档明确说框架不强制，共享了资源照样有并发风险。依据：QP/C Conceptual Model 的 Shared-Nothing Principle 段。
2. 临界区代码后的说明改为：该代码是原生 FreeRTOS/单核写法；ESP-IDF SMP 里 API 是 `taskENTER_CRITICAL(&spinlock)` / `taskEXIT_CRITICAL(&spinlock)`，`spinlock` 为 `portMUX_TYPE`、用 `portMUX_INITIALIZER_UNLOCKED` 静态初始化。依据：ESP-IDF IDF FreeRTOS 的 Critical Sections 段。

### 核对后未改的关键值

- 队列固定长度/按值拷贝、`queueOVERWRITE` 长度 1、Zephyr 的 `k_msgq_purge` 与「大元素传指针」。
- Zephyr ISR 原文、`k_is_in_isr()`、TWDT 的 IDLE 默认监视与 `CONFIG_ESP_TASK_WDT_PANIC`。
- `TickType_t` 位宽可配、无符号减法、2^31 tick / 24.8 天。
- 9 个 API 名称与用途。

## 三、link-script（95 条）

依据：GNU ld 的 MEMORY / Output Section Type / Output Section LMA / PROVIDE / Orphan Sections / Input Section Keep；objcopy；GCC 14.2 属性；RM0008 Rev 21；RM0090 Rev 23；DS5319 Rev 20。

| # | 断言组 | 依据 | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| C1 | 编译/汇编/链接/转换四步与各自输入输出；链接脚本只管链接一步 | GCC/ld/objcopy 手册的命令语义 | 5 | 正确 |
| C2 | `objcopy -O binary` 生成的是内存转储；丢弃全部符号与重定位；从「被复制进输出的最低节的加载地址」开始 | objcopy 手册原文 | 4 | 正确 |
| C3 | 节是链接器处理对象、段是加载器看的 `PT_LOAD`；`readelf -S` / `-l` 各看什么 | ELF 规范与 readelf 语义 | 3 | 正确 |
| C4 | `.isr_vector`/`.text`/`.rodata`/`.data`/`.bss`/`.noinit`/堆栈的初值、运行时位置与是否占 Flash | ELF 节语义与启动拷贝流程 | 7 | 正确 |
| C5 | VMA 是运行时地址、LMA 是装载地址；`.text`/`.rodata` 两者相同；`.data` VMA 在 RAM、LMA 在 Flash | ld 手册 Output Section LMA | 3 | 正确 |
| C6 | `_sidata`/`_sdata`/`_edata` 与 `LOADADDR(.data)` 的对应关系 | ld 手册 `LOADADDR`；启动代码语义 | 4 | 正确 |
| C7 | `NOLOAD` 是「不装载」；不产生文件内容；对 ELF 仍分配运行时地址空间；手册注明该行为可能改 | ld 手册 Output Section Type（含 "Note - the ELF behaviour is a bug that may change"） | 4 | 补注 1 条（把「未来可能改」写进正文） |
| C8 | F103C8T6 为 64 KB Flash + 20 KB SRAM；C8 的 `8` = 64 KB；Flash 基址 `0x0800 0000`；SRAM 基址 `0x2000 0000`；Table 5 是中容量 Flash 组织 | DS5319 Rev 20 第 1 页 Features、§7 订购信息（第 103 页）；RM0008 §3.3.1 / §3.3.3 / Table 5 | 6 | 已改正 1 条（补 C8 的订购信息出处） |
| C9 | MEMORY 属性 R/W/X/A/I/L/! 的含义；`I` 与 `L` 同义 | ld 手册 MEMORY Command 属性表 | 7 | 正确 |
| C10 | 属性是「未显式映射的输入节」的兜底放置规则，不是权限；显式 `>REGION` 不受约束 | ld 手册 MEMORY Command 原文 | 2 | 正确 |
| C11 | ORIGIN/LENGTH 必须是常量、不能引用符号；可在表达式里用 `ORIGIN()`/`LENGTH()` | ld 手册 MEMORY Command | 4 | 正确 |
| C12 | `SECTIONS`、位置计数器 `.`、`ALIGN(n)`、符号赋值的语义 | ld 手册 SECTIONS / Location Counter | 3 | 正确 |
| C13 | `*(.text*)` 收 `-ffunction-sections` 生成的节；COMMON 与新 GCC 的 `-fno-common`；`PROVIDE` 只在「被引用但未定义」时定义；对齐会填进 `.bin` | ld 手册 PROVIDE；GCC 10 起 `-fno-common` 默认；ld 对齐语义 | 4 | 已改正 1 条（PROVIDE 漏了「被引用」条件） |
| C14 | 不写 AT/AT> 时的 LMA 启发式五条 | ld 手册 Output Section LMA 原文 | 5 | 正确 |
| C15 | `.ramfunc` 用 `>RAM AT> FLASH` + 启动拷贝；`FLASH_ACR.LATENCY` 的 0/1/2 等待周期与边界 | RM0008 Rev 21 FLASH_ACR 位 2:0（0 < SYSCLK ≤ 24 MHz 零等待、24 < SYSCLK ≤ 48 一个、48 < SYSCLK ≤ 72 两个） | 5 | 已改正 1 条（原文把 24 MHz 归进「一个等待」） |
| C16 | `--gc-sections` 从入口与保留符号出发；需要 `-ffunction-sections -fdata-sections`；`KEEP` 防删；`used` 管不了链接器；KEEP archive 成员会拉进依赖 | ld 手册 Input Section Keep / `--gc-sections`；GCC `used` 属性 | 5 | 正确 |
| C17 | `section` 属性把变量/函数放进指定节；`aligned(n)` 要求 2 的幂；链接脚本不接收则该节成孤儿 | GCC 14.2 Common Variable Attributes；ld Orphan Sections | 3 | 正确 |
| C18 | RM0008 §13.2：源/目的地址必须按数据宽度对齐；byte/half-word/word 对应 1/2/4 字节 | RM0008 Rev 21 §13.2 | 3 | 正确 |
| C19 | RM0090 §2.3.1：CCM 在 `0x1000 0000`、只能由 CPU 经 D-bus 访问；§2.1：CCM 不属于总线矩阵 | RM0090 Rev 23 §2.1、§2.3.1（原文 "not part of the bus matrix and can be accessed only through the CPU"） | 4 | 降级 1 条（「传输完成但数据旧」无原文，改为「总线/传输错误，数据不更新」） |
| C20 | F7/H7 的 D-Cache 一致性要单独处理 | ARM Cortex-M7 架构事实；页内链到 dma-deep | 1 | 正确 |
| C21 | `size -A` 示例的 6 个地址/大小互相对得上：0x8000000+0x10c=0x800010c；0x800010c+0x4790=0x800489c；0x20000000+0x138=0x20000138；0x20000138+0x8c0 对齐到 0x20000a00 | 算术复算 | 6 | 正确 |
| C22 | `size -A`/`nm -n`/`readelf -S,-l`/`.map` 各自回答什么问题 | 各工具手册语义 | 4 | 正确 |
| C23 | `region overflowed`、`undefined reference to _sidata`、`.noinit` 被清零三类现象 | ld 报错语义；启动代码语义 | 3 | 正确 |

**设计约定（不计入断言）**：十行坑表里的经验对策、改脚本前备份基线、`_Min_Heap_Size`/`_Min_Stack_Size` 的取值建议。

### 已改正（5 条）

1. `FLASH_ACR.LATENCY` 的边界：「0～24 MHz 零等待、24～48 MHz 一个、48～72 MHz 两个」→「≤24 MHz 零等待、24～48 MHz 一个、48～72 MHz 两个（24 MHz 仍是 0 等待、48 MHz 是 1 个等待）」。依据：RM0008 Rev 21 FLASH_ACR 位 2:0 原文。
2. `PROVIDE`：「只在符号未被定义时才定义」→「只在符号被引用但未被定义时才定义」。依据：ld 手册 3.5.3 PROVIDE 原文。
3. `.bin` 坑行：「`.bin` 比 `.elf` 小很多，因为中间有洞」→ 洞会让 `.bin` 变大；`.bin` 比 `.elf` 小是正常的（符号与调试信息被丢弃）。依据：objcopy 手册「symbols and relocation information discarded」与 gap 填充语义。
4. 同一张坑表里「DMA 静默失败」→「DMA 传输失败或数据不更新」，与第 3 节降级后的表述保持一致。
5. 内存大小出处补精确：DS5319 第 1 页只给「64 或 128 KB」两档，C8 的 64 KB 要指到 §7 订购信息（第 103 页，`8`=64 KB、`B`=128 KB）。

### 降级（1 条）

- 「把 DMA 缓冲放进 CCM 的典型现象是：链接通过、`HAL_DMA_Start` 返回 OK、传输完成中断也来了，但缓冲区里是旧数据。」→ 原文只支持「CCM 只能 CPU 访问、DMA 到不了」，不支持「传输完成却数据旧」这个具体现象。改为：链接不报错，但 DMA 访问不到该地址，传输以总线/传输错误收场、缓冲区不按预期更新；具体错误标志随型号与错误处理而异。

### 补注（1 条）

- `NOLOAD` 的 ELF 行为补一句：ld 手册把「ELF 仍分配运行时地址空间」标为既成行为、并注明将来可能改，别当跨工具链保证。

### 核对后未改的关键值

- objcopy 的「最低节加载地址」原文、VMA/LMA 定义、AT/AT> 五条启发式。
- RM0008 Table 5（中容量）、Flash `0x0800 0000`、SRAM `0x2000 0000`、§13.2 对齐要求。
- RM0090 CCM `0x1000 0000`、只能 CPU 经 D-bus、不属于总线矩阵。
- `size -A` 示例全部地址与大小、`.isr_vector` 268 = 0x10c、`.bss` 2240 = 0x8c0。
- `--gc-sections` 的两个编译前提、`KEEP` 的四个典型场景、`used` 不阻止链接器回收。

## 四、pool-allocator（64 条）

依据：man7 `malloc(3)`；FreeRTOS-Kernel `heap_1.c` ～ `heap_5.c`；Linux 内核 Memory Allocation Guide / slab 文档；页面代码自洽性检查。

| # | 断言组 | 依据 | 条数 | 结论 |
| --- | --- | --- | --- | --- |
| D1 | `malloc`/`free` 是 MT-Safe；分配耗时无上界；中断里不能分配 | man7 malloc(3) 的 Thread safety 表（MT-Safe）；分配器语义 | 3 | 正确 |
| D2 | 外部碎片/内部碎片的定义与「此消彼长」；4 KB 空闲、最大连续 2 KB、请求 3 KB 失败的例子 | 分配器语义；算术 | 4 | 正确 |
| D3 | 固定块池分配/释放 O(1)；块必须 ≥ 指针；必须是原始字节数组（128 vs 2048）；位图 1 bit/块、32 块 4 字节；范围/边界/重复释放三重校验；峰值与失败计数 | 页面代码逐行核对；C 对象布局 | 8 | 正确 |
| D4 | 块大小取 2 的幂、池基址按块大小对齐；整除判断本身与块大小无关；`aligned()` 参数必须是 2 的幂 | GCC `aligned` 属性；C 指针算术 | 3 | 已改正 2 条（原文的因果说反了；代码只 `aligned(8)` 与 64 字节块不符） |
| D5 | slab 分级；100→128 内部碎片 28 B（21.9%）、1000→1024 24 B（2.3%）；kmalloc 由 slab/slub 服务；kmem_cache_alloc；slabinfo | 算术；Linux 内核 Memory Allocation Guide 与 slab 文档 | 6 | 正确（另改 1 处措辞） |
| D6 | arena 分配 O(1)、零外部碎片、不能单独释放、`reset` 一次回收 | 页面代码与分配器语义 | 4 | 正确 |
| D7 | `heap_1` 不能释放；`vPortFree` 断言 `pv == NULL`；bump 分配 | `heap_1.c` 第 143～152 行与 `xNextFreeByte` | 3 | 正确 |
| D8 | `heap_2` 能释放、不合并相邻块、按字节地址顺序首次适配 | `heap_2.c` 头部注释与第 222 行 | 3 | 正确（改 1 处「不推荐新设计」的出处表述） |
| D9 | `heap_3` 包装 C 库 `malloc`/`free` 并挂起调度器；需要链接脚本提供 heap 区；没有堆统计 API | `heap_3.c` 头部注释与 `vTaskSuspendAll`；全文件无 `xPortGetFreeHeapSize`/`vPortGetHeapStats` | 4 | 已改正 1 条（原文说 heap_3 有 `xPortGetFreeHeapSize`） |
| D10 | `heap_4` 释放时向前/向后合并；块头 `xHeapStructSize`；最小块是它的两倍；首次适配 | `heap_4.c` 第 31～32、59、242 行 | 4 | 正确 |
| D11 | `heap_5` 多区域；`HeapRegion_t`；区域按地址升序；`{NULL,0}` 结尾；必须在任何 `pvPortMalloc`/对象创建前调用；只能调用一次；顺序错会命中断言 | `heap_5.c` 第 40～68、571、611～614 行 | 7 | 已改正 2 条（示例区域顺序写反；原文漏了运行期断言） |
| D12 | `vPortGetHeapStats` 七个字段的名称与含义 | `heap_4.c` 第 609～618 行；`HeapStats_t` 定义 | 7 | 正确 |
| D13 | `heap_1`/`heap_2` 有 `xPortGetFreeHeapSize` | `heap_1.c` 第 162 行、`heap_2.c` 第 340 行 | 2 | 正确 |
| D14 | `configUSE_MALLOC_FAILED_HOOK` 与 `vApplicationMallocFailedHook()` 的配合 | `heap_3.c` 第 70～74 行 | 2 | 正确 |
| D15 | heap_5 示例的两段区域地址（CCM 0x1000_0000 / SRAM 0x2000_0000）与升序要求一致 | `heap_5.c` 的区域顺序要求；示例复算 | 2 | 已改正 |
| D16 | CCM 只连 CPU，堆里含 CCM 时缓冲区不能直接给 DMA | 见 link-script 的 RM0090 §2.1/§2.3.1 | 1 | 正确 |

**设计约定（不计入断言）**：OOM 四种策略、三个「不该用池」的信号、MISRA/功能安全的静态分配建议、slab 尺寸级表的具体分档。

### 已改正（8 条）

1. `g_pool` 的 `aligned(8)` 与「每块按块大小对齐」矛盾（块 64 B）→ `aligned(POOL_BLK_SIZE)`，并加 `_Static_assert` 要求块大小为 2 的幂。依据：GCC `aligned` 属性要求 2 的幂；页面自己的硬约束第 3 条。
2. 硬约束 3 的因果说反了：「`p - base` 能否整除块大小，取决于块大小是否对齐」→ 整除对任意块大小都成立；取 2 的幂是为了 `aligned()` 合法与块起点自然对齐。依据：C 指针算术与 GCC 属性。
3. slab 段「每个尺寸级都要预留下界」→「每个尺寸级都要预留一块缓存」。原句语义不通，且与上下文「级数越多浪费越大」不符。
4. `heap_2` 的「不推荐新设计」→「源码注释明说会碎片；新设计用 heap_4」。依据：`heap_2.c` 头部注释只承诺「不合并、会碎片」，没给「不推荐」的原文。
5. heap_5 表格里「内部 SRAM + 外部 SRAM/CCM」→「内部 SRAM + 外部 SRAM 或 CCM」（CCM 是片内，不是外部）。
6. heap_5 示例区域顺序写反（`0x2000_0000` 在前、`0x1000_0000` 在后，与注释「地址低放前面」和源码要求相反）→ 交换为 CCM 在前、SRAM 在后。依据：`heap_5.c` 第 54～56 行。
7. heap_5「顺序错只乱序」→ 补运行期行为：打开 `configASSERT` 会命中「地址必须递增」的断言，关掉才表现为链表乱序。依据：`heap_5.c` 第 611～614 行。
8. 堆统计段「heap_1/heap_2/heap_3 没有这个函数，只能用 `xPortGetFreeHeapSize()`」→ `heap_1`/`heap_2` 有 `xPortGetFreeHeapSize`；`heap_3` 两个都没有。依据：三个源文件逐个检索。

### 核对后未改的关键值

- `malloc` 的 MT-Safe、分配耗时无上界、碎片定义与 28 B/21.9%、24 B/2.3%。
- 固定块池的位图 1 bit/块、32 块 4 字节、范围+边界+重复释放三重校验。
- `heap_1` 的 `configASSERT(pv == NULL)`、`heap_2` 不合并、`heap_4` 的 `xHeapStructSize << 1`、`heap_5` 的 `{NULL,0}` 与「调用一次」。
- `vPortGetHeapStats` 七个字段名、`configUSE_MALLOC_FAILED_HOOK`。

## 五、本机校验（全部 exit 0）

- 只含 4 个 V 任务的临时 round（`%TEMP%\v22\round-022-v.json`，未入库）：`node _ops/pipeline.mjs gate --round ... --strict` → 4 页，错误 0，告警 0。
- `node _ops/pipeline.mjs sources --round ...` → 4 页 30 个去重 URL 全部 200，失败 0/30。
- 六项固定检查：`check_sidebar.js` → `sidebars.ts OK`（借主工作区 node_modules 的 junction 跑，跑完删除）；`check_docid.py` → 所有 id 与文件名一致；`check_jsx_safe.py` 指定 4 页 → 0 处；`check_links.py` → 全部有效；`check_mdx_all.py` → 733 文件 0 问题；`check_frontmatter.py` → 733 文件 0 问题。
- `@mdx-js/mdx` 3.1.1 + remark-frontmatter/gfm/math/directive + rehype-katex 编译 4 个改动文件：4/4 OK。
- `git diff --check` 通过；正文无半角 `~`、无 TODO/占位、admonition 均为 `:::tip[标题]` 形式。

## 六、给复核/发布的事实

1. 只改 4 个 docs 文件（+ round-022.json 的 verify 块 + 本文件），docs 仍 733 页，未新增/删除页面，未碰 sidebars.ts，未改 E1/E2/Q 页面。
2. 行数（文件行数，含 frontmatter）：01-layers 469、02-events-state 401、link-script 444、pool-allocator 443，均不低于改动前（467/400/443/440）。
3. 新增 1 条外链（esp-mqtt `mqtt_client.h`），其余 29 条为原有来源，本轮全部复验 200。
4. 本步不构建、不发布：构建与线上抽检在复核/发布步骤；本 worktree 的 `node_modules` 是临时 junction，提交前已删除，无 build 产物、无临时脚本。
5. 跑 git 前已清 `GIT_CONFIG_COUNT`/`GIT_CONFIG_VALUE_0`/`GIT_CONFIG_KEY_0`；只 add 本步 6 个文件（4 页 + round-022.json + 本文件）。
