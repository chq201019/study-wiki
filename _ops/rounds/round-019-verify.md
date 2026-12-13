# 第 19 轮 校验线 V：逐条事实核对

四页、214 条断言（64 / 60 / 50 / 40），结论：正确 205、已改正 8、无法核实并降级 1。

## 资料简写（全部本轮实测可打开）

| 简写 | 文档 | URL |
| --- | --- | --- |
| OC-AD | OpenOCD User's Guide §8 Debug Adapter Configuration（§8.1 适配器、§8.2 驱动、§8.3 传输、§8.4 速率） | https://openocd.org/doc/html/Debug-Adapter-Configuration.html |
| OC-RST | OpenOCD §9 Reset Configuration（§9.1 复位类型、§9.3 reset_config） | https://openocd.org/doc/html/Reset-Configuration.html |
| OC-TAP | OpenOCD §10 TAP Declaration（dap info、TAP 链声明） | https://openocd.org/doc/html/TAP-Declaration.html |
| OC-FLASH | OpenOCD §12 Flash Commands（program 命令） | https://openocd.org/doc/html/Flash-Commands.html |
| OC-GEN | OpenOCD §15 General Commands（telnet 4444、GDB 3333、monitor） | https://openocd.org/doc/html/General-Commands.html |
| OC-ARCH | OpenOCD §16 Architecture and Core Commands（§16.1 ETM、§16.1.3 ETB、§16.6.3 TPIU、§16.6.4 ITM、§16.6.5 Cortex-M） | https://openocd.org/doc/html/Architecture-and-Core-Commands.html |
| OC-GDB | OpenOCD §20 GDB and OpenOCD（§20.1 连接、§20.3 GDB 配置、§20.6 RTOS） | https://openocd.org/doc/html/GDB-and-OpenOCD.html |
| RM0008 | ST RM0008 Rev 21（STM32F101/102/103/105/107 参考手册） | https://www.st.com/resource/en/reference_manual/rm0008-stm32f101xx-stm32f102xx-stm32f103xx-stm32f105xx-and-stm32f107xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf |
| DS5319 | ST DS5319 Rev 20（STM32F103x8/xB 数据手册） | https://www.st.com/resource/en/datasheet/stm32f103c8.pdf |
| DS8626 | ST DS8626 Rev 12（STM32F405/407） | https://www.st.com/resource/en/datasheet/stm32f405rg.pdf |
| DS12110 | ST DS12110 Rev 11（STM32H742/743） | https://www.st.com/resource/en/datasheet/stm32h743bi.pdf |
| CMSIS | CMSIS-Core 5.6.0 Register Mapping（DWT/ITM/TPIU 映射，M0/M0+ 列） | https://arm-software.github.io/CMSIS_5/latest/Core/html/regMap_pg.html |
| SEGGER-RTT | SEGGER J-Link RTT（含 FAQ：SetRTTSearchRanges/SetRTTAddr） | https://www.segger.com/products/debug-probes/j-link/technology/about-real-time-transfer/ |
| SEGGER-FBP | SEGGER Unlimited Flash Breakpoints | https://www.segger.com/products/debug-probes/j-link/technology/flash-breakpoints/ |
| ESP-JTAG | ESP-IDF JTAG Debugging（ESP32 不支持 SWD、最小信号、Secure Boot） | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/jtag-debugging/index.html |
| ESP-TIPS | ESP-IDF Tips and Quirks（断点/观察点、20/26 MHz、GPIO12~15、Secure Boot） | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/jtag-debugging/tips-and-quirks.html |
| ESP-TRACE | ESP-IDF Tracing（esp_trace 体系、esp_sysview、Gcov） | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/tracing/index.html |
| ESP-XPORT | ESP-IDF apptrace transport（post-mortem/streaming、16 KB、块头、命令） | https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-guides/tracing/transports.html |
| TI-1149 | TI IEEE 1149.1 (JTAG) Testability Primer（SSYA002C） | https://www.ti.com/lit/an/ssya002c/ssya002c.pdf |
| LINUX-CS | Linux Kernel CoreSight 文档 | https://docs.kernel.org/trace/coresight/coresight.html |
| UM1718 | ST UM1718 Rev 51（STM32CubeMX 用户手册） | https://www.st.com/resource/en/user_manual/um1718-stm32cubemx-for-stm32-configuration-and-initialization-c-code-generation-stmicroelectronics.pdf |
| UM2609 | ST UM2609 Rev 18（STM32CubeIDE 用户手册） | https://www.st.com/resource/en/user_manual/um2609-stm32cubeide-user-guide-stmicroelectronics.pdf |
| GCC-ARM | GCC ARM Options | https://gcc.gnu.org/onlinedocs/gcc/ARM-Options.html |
| BINUTILS | GNU binutils size / objcopy | https://sourceware.org/binutils/docs/binutils/size.html |
| CMAKE | CMake cmake(1) | https://cmake.org/cmake/help/latest/manual/cmake.1.html |
| ESP32DS | Espressif ESP32 Series Datasheet v5.3 | https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf |
| ARDUINO | Arduino UNO R3 产品数据手册 | https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf |

各型号数据手册：DS10086 Rev 5（F401）、DS10314 Rev 8（F411）、DS12589 Rev 6（G431）、DS11453 Rev 3（L431）、DS13737 Rev 10（U575）、DS10184 Rev 10（L051）。
OpenOCD 配置路径以 GitHub 原始文件实测：`v0.12.0/tcl/target/stm32f1x.cfg` 与 `master/tcl/target/st/stm32f1x.cfg` 均 200，`master/tcl/target/stm32f1x.cfg` 为 404。

---

## 一、docs/hardware/debug-trace/01-swd-jtag.mdx（64 条）

| # | 页内断言 | 出处（型号 + 文档 + 章节/表号） | 结论 |
| --- | --- | --- | --- |
| 1 | 连不上多是链路某一层没对上（线/地/供电/复位/引脚复用/JTAG 当 SWD） | OC-AD §8.3、OC-RST §9；RM0008 §31.3.1 需专用序列才切 SWD | 正确 |
| 2 | 链路四层：IDE → GDB → OpenOCD → 探针 → 目标 | OC-GDB §20.1（remote 3333）+ OC-AD §8 | 正确 |
| 3 | GDB 用 remote 协议连 localhost:3333 | OC-GDB §20.1 | 正确 |
| 4 | OpenOCD 把 GDB 请求翻译成 SWD/JTAG 时序，管烧录与断点资源 | OC-AD §8.3、OC-GDB §20.3 | 正确 |
| 5 | 探针负责 USB 与 SWD/JTAG 电平/时序 | OC-AD §8.2 接口驱动列表 | 正确 |
| 6 | 目标芯片调试端口是 SWJ-DP/DAP | RM0008 §31.3（SWJ-DP = JTAG-DP 5 pin + SW-DP 2 pin） | 正确 |
| 7 | 分层排查：先用厂商工具确认供电+接线+芯片 | 方法陈述，无数字 | 正确 |
| 8 | SWD 2 根信号 + GND（可选 NRST、VREF）；JTAG 4 根信号 + GND（可选 TRST/NRST/VREF） | RM0008 §31.3、Table 219；ESP-JTAG 最小信号 TDI/TDO/TCK/TMS/GND | 正确 |
| 9 | SWD 一个 DAP；多 drop 需 SW-DP v2/SWJ-DP v2 且探针支持 | OC-AD §8.3.2 multi-drop 段（仅 cmsis_dap v2、ftdi、bitbang 支持） | 正确 |
| 10 | SWD 面向调试、不支持边界扫描；JTAG 两者都支持 | OC-AD §8.3.1、§8.3.2 原文 | 正确 |
| 11 | SWD 多器件调试支持有限 | OC-AD §8.3.2 支持列表 | 正确 |
| 12 | 包请求 8 位、应答 3 位、数据 33 位（32+奇偶） | RM0008 §31.8.2、Table 223/224/225 | 正确 |
| 13 | ACK 编码：001 FAULT、010 WAIT、100 OK | RM0008 Table 224（逐位一致） | 正确 |
| 14 | 数据 LSB first；turnaround 默认 1 bit | RM0008 §31.8.1 | 正确 |
| 15 | SWDIO 板上要有上拉，ARM 建议 100 kΩ | RM0008 §31.8.1 原文（100 kΩ recommended by Arm） | 正确 |
| 16 | F10x 内部已有弱上拉，多数最小系统板可不加外部电阻 | RM0008 §31.4.3（JTMS/SWDIO internal pull-up） | 正确 |
| 17 | 上电/切换后 SW-DP 处 RESET，需 SWCLK 低≥2 周期进 IDLE 并先读 IDCODE，否则 FAULT | RM0008 §31.8.4 | 正确 |
| 18 | 包请求位定义：Start=1、APnDP、RnW、A[3:2]、Parity、Stop=0、Park 由上拉读 1 | RM0008 Table 223 | 正确 |
| 19 | 读事务 ACK 后还要再转一次方向（WAIT/FAULT 也要） | RM0008 Table 224 注、Table 225 注 | 正确 |
| 20 | JTAG 核心是 TAP 状态机，TCK 上升沿采样 TMS | TI-1149 TAP 状态机章节 | 正确 |
| 21 | 一条链可挂多个 TAP | OC-AD §8.3.1；TI-1149 | 正确 |
| 22 | TDI/TDO 方向与 SWDIO 不同，不能把 TDI 当 SWDIO | RM0008 Table 219（TDI 仅输入、TDO 仅输出、SWDIO 双向） | 正确 |
| 23 | TAP 状态表：Test-Logic-Reset 由上电/TRST 拉低/TMS 连续拉高 5 个 TCK 进入 | TI-1149 原文：TMS 高 + 5 个以上 TCK 强制进 Test-Logic-Reset | 正确 |
| 24 | Run-Test/Idle、Capture-DR/Shift-DR/Update-DR、Capture-IR/Shift-IR/Update-IR 的职责 | TI-1149 TAP 状态机 | 正确 |
| 25 | `JTAG tap: ... expected idcode ...` 表示链上器件数/顺序与配置不一致 | OC-TAP §10（多 TAP 必须逐个声明） | 正确 |
| 26 | F103：SWDIO=PA13/JTMS、SWCLK=PA14/JTCK，前者内部上拉、后者内部下拉 | DS5319 Table 5；RM0008 §31.4.3 | 正确 |
| 27 | F103：JTDI=PA15、JTDO/TRACESWO=PB3、NJTRST=PB4，关 JTAG 后可当 GPIO | DS5319 Table 5；RM0008 Table 219、§31.4.4 | 正确 |
| 28 | SWO 输出复用在同一脚（PB3） | RM0008 Table 219、§31.3（TRACESWO 与 TDO 复用） | 正确 |
| 29 | SWJ_CFG=010 释放 PA15/PB3/PB4 且保留 SWD | RM0008 §31.4.4 原文、Table 220 | 正确 |
| 30 | 设成全关（100）后 PA13/PA14 也失去调试，只能抢连或 BOOT0 | RM0008 Table 220（JTAG/SW-DP Disabled → Released）、§31.6 | 正确 |
| 31 | 4 针 SWD 排针顺序无统一标准 | 经验陈述，文档无规定 | 正确（经验） |
| 32 | 最少 SWDIO/SWCLK/GND；VREF 只做电平参考 | ESP-JTAG（最小信号 + Vtar）；RM0008 Table 219 | 正确 |
| 33 | 不共地是 no target 首因；供电只留一边 | 经验陈述 | 正确（经验） |
| 34 | 接线顺序：先地、后信号、最后复位 | 经验陈述 | 正确（经验） |
| 35 | 3.3 V 目标用 3.3 V 探针，1.8 V 目标需支持 1.8 V 的探针 | ESP-JTAG（Vtar 设工作电压）；通例 | 正确 |
| 36 | 硬件复位拉低 NRST（低有效） | DS5319 Table 39 NRST 特性 | 正确 |
| 37 | 软件复位 SYSRESETREQ/VECTRESET；M0/M0+/M1 不支持 vectreset | OC-ARCH §16.6.5 原文 | 正确 |
| 38 | Connect under Reset 需 NRST，OpenOCD 用 connect_assert_srst | OC-RST §9.3 | 正确 |
| 39 | reset_config 的信号值 none/trst_only/srst_only/trst_and_srst | OC-RST §9.3 原文 | 已改正（原文写成 srst_and_trst，token 顺序错） |
| 40 | connect_assert_srst 只有部分目标支持，STM32 与 STR9 是例子 | OC-RST §9.3 原文 | 正确 |
| 41 | 救砖顺序：普通连接 → NRST → BOOT0 系统存储器 → 读保护 | RM0008 §3.4 Table 9、§31.6 | 正确 |
| 42 | 探针家族表：ST-Link/J-Link/DAPLink/ESP-Prog 的定位与限制 | OC-AD §8.2 驱动列表；ESP-JTAG（ESP-Prog） | 正确 |
| 43 | CMSIS-DAP v1 走 HID、v2 走 bulk 或 TCP，`cmsis-dap backend` 可强制 | OC-AD §8.2 cmsis-dap 段 | 正确 |
| 44 | ST-Link 走 st-link 或 hla 驱动，J-Link 走 jlink 驱动 | OC-AD §8.2 驱动列表 | 正确 |
| 45 | GDB 3333、telnet 4444，`monitor` 后命令发给 OpenOCD | OC-GEN §15（4444/3333、monitor 说明）、OC-GDB §20.1 | 已改正（telnet 4444 原引 §20.1，实际在 §15） |
| 46 | 配置顺序 interface → transport → target，board 配置一次搞定 | OC-AD §8.3、OC-TAP §10 | 正确 |
| 47 | `-f` 顺序写反（先 target 后 transport）会 no target | 实践结论（transport 未选时按 JTAG） | 正确（经验） |
| 48 | 0.12 是 interface/stlink.cfg、老版有 stlink-v2.cfg；target 在 0.12 为 target/stm32f1x.cfg，master 为 target/st/stm32f1x.cfg | GitHub openocd v0.12.0 / master 原始文件实测（200/200；master 旧路径 404） | 已改正（原文称 target 名字多年未变） |
| 49 | `adapter speed` 单位 kHz，实际速度不超过设定值 | OC-AD §8.4 原文 | 正确 |
| 50 | 速率起点表 1/2/4 MHz（新板/杜邦线/板载） | OC-AD §8.4（拓扑与探针影响）；经验值 | 正确（经验） |
| 51 | ESP32 JTAG 上限 20 MHz@80 MHz CPU、26 MHz@160/240 MHz；DSR/DIR 先降频 | ESP-TIPS 原文 | 正确 |
| 52 | STM32 无统一最大 SWD 频率表，以数据手册与连接日志为准 | OC-AD §8.4（芯片数据手册给 top debug clock） | 正确 |
| 53 | 频率过高表现为偶发读 ID 失败、单步不稳、校验随机错 | 经验陈述 | 正确（经验） |
| 54 | FPB 硬件断点 M3/M4 常见 6 个 | OC-GDB §20.3 示例（6 breakpoints）；SEGGER-FBP（Cortex-M 4~6） | 正确 |
| 55 | DWT 观察点 4 个（COMP0~COMP3） | CMSIS DWT 映射 | 正确 |
| 56 | RAM 软件断点改写指令；Flash 断点由调试器模拟 | SEGGER-FBP；ESP-TIPS（GDB 不能写 Flash） | 正确 |
| 57 | 连接日志 `hardware has 6 breakpoints, 4 watchpoints` 与两条 GDB limit 命令 | OC-GDB §20.3 原文 | 正确 |
| 58 | CMSIS DWT COMP0~3/MASK0~3/FUNCTION0~3；M0/M0+ 一列为「-」 | CMSIS regmap | 正确 |
| 59 | J-Link Unlimited Flash Breakpoints 支持内外 Flash，硬件用完自动切换 | SEGGER-FBP 原文 | 正确 |
| 60 | ESP32：2 硬件断点 + 32 flash + 32 IRAM 软件断点 + 2 观察点 | ESP-TIPS 原文（2 hw、64 sw、2 watch） | 正确 |
| 61 | `next` 在两个硬件断点用完后退化为 `step` | ESP-TIPS 原文 | 正确 |
| 62 | 条件断点、`ignore`、`watch/rwatch/awatch` 的语义 | GDB 命令语义（OC-GDB §20 使用方式） | 正确 |
| 63 | `cortex_m vector_catch` 可停 HardFault/MemManage/BusFault/UsageFault/复位 | OC-ARCH §16.6.5 原文（hard_err/mm_err/bus_err/irq_err/state_err/chk_err/nocp_err/reset） | 正确 |
| 64 | RTT：512 B 缓冲可达 3.5 MB/s（高接口）/1.1 MB/s（普通 J-Link）；~500 B ROM、24 B 控制块、每通道 +24 B+缓冲 | SEGGER-RTT 原文 | 正确 |

## 二、docs/hardware/debug-trace/02-trace.mdx（60 条）

| # | 页内断言 | 出处 | 结论 |
| --- | --- | --- | --- |
| 1 | 断点看不到的三类问题：死机前指令、中断风暴、栈溢出路径 | 概念（LINUX-CS；OC-ARCH §16.1） | 正确 |
| 2 | CoreSight 按 source/link/sink 分类 | LINUX-CS 原文 | 正确 |
| 3 | 配置走 APB、数据走 ATB | LINUX-CS 原文 | 正确 |
| 4 | ETM/ITM/DWT=source、ETB/TPIU=sink、Funnel/Replicator=link、ROM Table=发现 | LINUX-CS（source/link/sink 列表）；OC-TAP §10 | 正确 |
| 5 | ETM 数据量大，需要 ETB 或外部 trace 口 | OC-ARCH §16.1 | 正确 |
| 6 | ITM 32 个 stimulus port、带宽低 | CMSIS（ITM_STIM0..31）；OC-ARCH §16.6.4 | 正确 |
| 7 | DWT 比较器只有 4 个 | CMSIS | 正确 |
| 8 | ETB 常见 4 KB | OC-ARCH §16.1（4KBytes is one common ETB size） | 正确 |
| 9 | TPIU 占引脚、需探针支持 | OC-ARCH §16.1、§16.6.3 | 正确 |
| 10 | ROM Table 告诉调试器有哪些组件与基地址 | OC-TAP §10（dap info 读 ROM Table） | 正确 |
| 11 | `monitor dap info` 列出 ROM Table 每项地址与组件 ID（原引 §11） | OC-TAP §10 `dap info`（TAP Declaration 实为第 10 章） | 已改正（引用章号 §11 → §10） |
| 12 | ROM Table 不对/时钟门控时找不到组件；应看 dap info 与 MEM-AP BASE | OC-TAP §10（dap info 输出 MEM-AP BASE） | 已改正（原文称手册用 `-dbgbase` 绕过 ROM Table，手册无此选项） |
| 13 | 低功耗关电源域导致连不上 | OC-TAP §10 语境；通用 | 正确 |
| 14 | RM0008 §31.1 列出 SWJ-DP、AHB-AP、ITM、FPB、DWT、TPIU、ETM | RM0008 §31.1 原文（手册写作 AHP-AP/TPUI，为 ST 排印） | 正确 |
| 15 | TPIU/ETM 只在引脚引出的大封装可用 | RM0008 §31.1（available on larger packages） | 正确 |
| 16 | ITM 只需 SWO 一根线；ETM 需 TRACECLK + TRACED[3:0] | RM0008 §31.17；DS5319 Figure 1（TRACECLK/TRACED[0:3]） | 正确 |
| 17 | ETM 输出压缩路径流，需 ELF 与解码器还原 | OC-ARCH §16.1；LINUX-CS 示例 | 正确 |
| 18 | 解码结果含指令地址、机器码、是否跳转、时间戳 | LINUX-CS 的 Instruction/Timestamp 输出 | 正确 |
| 19 | `etm config` 的 width 4/8/16（ETMv3 起还可 1/2/24/32/48/64） | OC-ARCH §16.1.1 原文 | 正确 |
| 20 | mode normal/multiplexed/demultiplexed；clocking half/full；driver etb/dummy/厂商 | OC-ARCH §16.1.1、§16.1.3 | 正确 |
| 21 | 参数配错不会报错，而是抓到解不出的数据 | OC-ARCH §16.1.1（mode/clocking 控制实际格式） | 正确 |
| 22 | ETM 可用地址/数据比较器、计数器、sequencer 收窄记录范围 | OC-ARCH §16.1.2（reg ETM_*）、§16.1 | 正确 |
| 23 | 外部 trace 口常见 38-pin Mictor，高端探针可缓几 MB | OC-ARCH §16.1 原文 | 正确 |
| 24 | `etb trigger_percent` 默认 50%、最小 2%、最大 100% | OC-ARCH §16.1.3 原文 | 正确 |
| 25 | F103 有 ETM（大封装引出 TPIU），无 ETB | RM0008 §31.1、§31.15、§31.17（全章未列 ETB） | 正确 |
| 26 | F407 有 ETM，数据手册未列 ETB | DS8626 §3.39 | 正确 |
| 27 | H743 有 ETM、4 KB ETB | DS12110 §3.43、Features（4-Kbyte embedded trace buffer） | 正确 |
| 28 | ETM 是内核可选组件、ETB 是厂商加的 SRAM，都不是内核标配 | OC-ARCH §16.1；RM0008 §31.1 | 正确 |
| 29 | OpenOCD 的 ETM 支持用得少、可能有问题、早期只支持 ARM7/9/11 | OC-ARCH §16.1 原文 | 正确 |
| 30 | DWT 寄存器：COMP0~3/MASK0~3/FUNCTION0~3、CYCCNT、CPICNT/EXCCNT/SLEEPCNT/LSUCNT/FOLDCNT、PCSR | CMSIS regmap | 正确 |
| 31 | 计数器语义：周期、CPI、异常开销、睡眠、Load/Store、折叠指令 | CMSIS regmap 名称与含义 | 正确 |
| 32 | 读计数器不需要暂停内核 | ARM DWT 计数语义（CMSIS） | 正确 |
| 33 | CYCCNT 32 位，72 MHz 下约 59.6 秒回绕 | 复算 2^32 / 72e6 = 59.65 s | 正确 |
| 34 | 必须先把 CoreDebug DEMCR 的 TRCENA 置位 | CMSIS CoreDebug_DEMCR_TRCENA_Msk | 正确 |
| 35 | PCSR 周期采样得到统计热点 | CMSIS（PCSR）；方法 | 正确 |
| 36 | 采样会漏掉短于间隔的调用与精确顺序 | 方法陈述 | 正确 |
| 37 | ITM 写 `ITM->PORT[n]`、TER/TCR 使能 | CMSIS（PORT[]/TER/TCR）；OC-ARCH §16.6.4 | 正确 |
| 38 | port 0 在目标创建时自动打开 | OC-ARCH §16.6.4 原文 | 正确 |
| 39 | ITM 带宽低，适合事件 ID+时间戳 | OC-ARCH §16.6.3/§16.6.4；经验 | 正确 |
| 40 | TPIU：`-protocol` sync/uart/manchester；`-traceclk` 必填；`-pin-freq` 仅异步且可省 | OC-ARCH §16.6.3 原文 | 正确 |
| 41 | STM32F1 示例 `-traceclk 72000000 -pin-freq 2000000` 的写法 | OC-ARCH §16.6.3（示例为 STM32L1 24 MHz/12 MHz，参数语义相同） | 正确 |
| 42 | SWO 上看不到 PC 轨迹（除非芯片支持在 SWO 上输出 ETM） | OC-ARCH §16.6.3；概念 | 正确 |
| 43 | ETB 抓死机六步：etm config → etb config → trigger → start → status → dump | OC-ARCH §16.1.2、§16.1.3 | 正确 |
| 44 | `etm status` 能区分「触发」与「溢出」 | OC-ARCH §16.1.1（etm status 显示 overflow/triggered） | 正确 |
| 45 | ITM+SWO 与 RTT 的对照（引脚/介质/速度/开销/依赖） | OC-ARCH §16.6.3；SEGGER-RTT | 正确 |
| 46 | RTT：512 B/3.5 MB/s/1.1 MB/s、500 B ROM、24 B 控制块 | SEGGER-RTT 原文 | 正确 |
| 47 | apptrace 的 post-mortem 为默认，写满覆盖旧数据 | ESP-XPORT 原文 | 正确 |
| 48 | streaming 模式等主机读，超时丢数据 | ESP-XPORT 原文 | 正确 |
| 49 | JTAG 模式按 16 KB 块暴露；post-mortem 以 16 KB 为覆盖粒度 | ESP-XPORT 原文 | 正确 |
| 50 | 4 字节块头 = 2 B 分配大小 + 2 B 实际写入长度 | ESP-XPORT 原文 | 正确 |
| 51 | JTAG 吞吐更高、可主机控制 start/stop/dump；UART 无需探针但吞吐低 | ESP-XPORT、ESP-TRACE 原文 | 正确 |
| 52 | 原文「JTAG 与 UART 可同时用」 | ESP-XPORT：二选一，只有 APPTRACE_DEST_ALL 才能在运行时切换 | 已改正 |
| 53 | 五种 trace 入口：apptrace/SystemView/Gcov/函数插桩/自定义 | ESP-TRACE 原文 | 正确 |
| 54 | sdkconfig 四行：ESP_TRACE_ENABLE / LIB_NONE / TRANSPORT_APPTRACE / APPTRACE_DEST_JTAG | ESP-XPORT 原文四行 | 正确 |
| 55 | `esp apptrace start file://trace.log 1 2048 5 0 0` 与 `esp apptrace dump 1 trace.log` | ESP-XPORT 命令签名与示例原文 | 正确 |
| 56 | SystemView 需 `espressif/esp_sysview` 依赖 | ESP-TRACE 原文 | 正确 |
| 57 | ESP32 不支持 SWD，JTAG 四线 | ESP-JTAG 原文 | 正确 |
| 58 | ESP32（Xtensa）没有 CoreSight 的 ITM/DWT | ESP-JTAG/ESP-TRACE；Xtensa 架构 | 正确 |
| 59 | ESP32 用 esp_trace/apptrace 或 esp_timer 打时间戳 | ESP-TRACE | 正确 |
| 60 | `CONFIG_APPTRACE_POSTMORTEM_FLUSH_THRESH` 控制 panic 时刷出阈值，避免覆盖上一块 16 KB | ESP-XPORT 原文 | 正确 |

## 三、docs/hardware/stm-basics/01-what-is-stm32.mdx（50 条）

| # | 页内断言 | 出处 | 结论 |
| --- | --- | --- | --- |
| 1 | STM32 = ST 的 32 位单片机 | ST 产品定位（通用） | 正确 |
| 2 | STM32F103C8T6 是蓝板最常见芯片 | 社区事实，无数字 | 正确 |
| 3 | 型号逐位：F=通用、103=性能线、C=48 pin、8=64 KB、T=LQFP、6=-40~85 ℃ | DS5319 §7 Ordering information scheme 逐行 | 正确 |
| 4 | 引脚数 T=36/C=48/R=64/V=100 | DS5319 §7 | 正确 |
| 5 | Flash 编码 6=32K/8=64K/B=128K（F103 本篇只定义 8/B） | DS5319 §7（8=64 KB、B=128 KB）；6=32K 属 ST 通用编码，页内已注明「其它字母查数据手册」 | 正确 |
| 6 | 同一位数字在不同系列不同义 | DS5319 §7 与各系列命名对照 | 正确 |
| 7 | 家族地图 F/L/H/G/U/W 的定位 | ST 产品页 | 正确 |
| 8 | U 家族节点写「超低功耗 U0 / U5」 | ST 产品页（U0=M0+、U5=M33；原文写「M33+TrustZone」不覆盖 U0） | 已改正 |
| 9 | 系列定位表 F1/F4/G4/L4/H7/U5/L0 与典型型号 | 各型号数据手册 Features | 正确 |
| 10 | F103C8：M3 72 MHz、64 KB/20 KB、LQFP48 | DS5319 Table 2（Cx 列） | 正确 |
| 11 | F401RE：M4F 84 MHz、512 KB/96 KB、LQFP64 | DS10086 Features/Table 1 | 正确 |
| 12 | F411RE：M4F 100 MHz、512 KB/128 KB、LQFP64 | DS10314 Features | 正确 |
| 13 | G431CB：M4F 170 MHz、128 KB、32 KB（22+10 CCM）、LQFP48 | DS12589 Features（22 KB SRAM + 10 KB CCM） | 正确 |
| 14 | L431CC：M4F 80 MHz、256 KB/64 KB、LQFP48 | DS11453 Features | 正确 |
| 15 | H743ZI：M7 480 MHz、2 MB/1 MB、LQFP144 | DS12110 Features | 正确 |
| 16 | U575ZI：M33 160 MHz、2 MB/786 KB、LQFP144 | DS13737 Features | 正确 |
| 17 | L051C8：M0+ 32 MHz、64 KB/8 KB、LQFP48 | DS10184 Features | 正确 |
| 18 | Cortex-M 由 ARM 设计，ST 加外设做成芯片 | 通用 | 正确 |
| 19 | 内核差异表 M0+/M3/M4F/M7/M33 的 FPU/DSP/Cache/MPU/TrustZone | DS10184（M0+ with MPU）、DS12110（M7 双精度 FPU）、DS13737（M33 TrustZone+FPU）、通用 | 正确 |
| 20 | M7 有 16 KB I-cache + 16 KB D-cache | DS12110 Features（16 Kbytes data + 16 Kbytes instruction cache） | 正确 |
| 21 | 无 FPU 的 M0+/M3 用软件浮点，比硬件慢 | 通用 | 正确 |
| 22 | F103C8 引脚见 DS5319 Table 5、启动配置见 RM0008 §3.4 | 对应章节 | 正确 |
| 23 | 最小系统五块：电源、复位、时钟、BOOT、调试 | RM0008 §3.4；DS5319 Table 5 | 正确 |
| 24 | 电源/复位/时钟/BOOT/调试 引脚表（VDD/VDDA/VBAT/NRST/OSC/BOOT/SWD） | DS5319 Table 5、§2.3；RM0008 §3.4 | 正确 |
| 25 | 主时钟外接 4~16 MHz 晶振 | DS5319 Features（4 to 16 MHz crystal oscillator） | 正确 |
| 26 | 3.3 V 稳压到 2.0~3.6 V 工作区 | DS5319 Features、Table 2（2.0 to 3.6 V） | 正确 |
| 27 | BOOT1/BOOT0 三种启动模式表 | RM0008 §3.4 Table 9 | 正确 |
| 28 | BOOT 引脚在复位后第 4 个 SYSCLK 上升沿锁存 | RM0008 §3.4 Note 原文 | 正确 |
| 29 | 主 Flash 0x0800 0000、SRAM 0x2000 0000 | RM0008 §3.4 与内存映射 | 正确 |
| 30 | Flash 容量寄存器 0x1FFF F7E0，单位 KB，0x0080=128 KB | RM0008 §30.1.1 原文 | 正确 |
| 31 | 96 位 UID 在 0x1FFF F7E8 | RM0008 §30.2 | 正确 |
| 32 | 时钟源表 HSE/HSI/LSE/LSI（4~16 MHz、8 MHz、32.768 kHz、40 kHz） | DS5319 Figure 2 时钟树 | 正确 |
| 33 | SYSCLK/AHB 最高 72、APB1 36、APB2 72 | DS5319 Figure 2；RM0008 §7 | 正确 |
| 34 | USB 需 48 MHz，且必须 HSE 经 PLL | DS5319 §2.3.20 原文 + Figure 2 注 2 | 正确 |
| 35 | HSI 作 PLL 输入时系统最高 64 MHz | DS5319 Figure 2 注 1；RM0008 Figure 8 注 1 | 正确 |
| 36 | ADC 要 1 µs：ADCCLK=14 MHz，采样 1.5 周期（1.5+12.5=14 周期）；ADCCLK 由 PCLK2 经 /2、/4、/6、/8，故 APB2=28 或 56 MHz | RM0008 §11.1（ADCCLK≤14 MHz，prescaler /2,4,6,8）、§11.6（14 MHz+1.5 周期=1 µs）、Figure 8 | 已改正（原文写 APB2=14/28/56，14 MHz 经最小 /2 得不到 14 MHz） |
| 37 | 封装 T/C/R/V 的 GPIO 与 ADC 通道（26/37/51/80；10/10/16/16，TFBGA64 15） | DS5319 Table 2 与脚注 1 | 正确 |
| 38 | LQFP48 引脚间距 0.5 mm | DS5319 Table 62（0.50 BSC） | 正确 |
| 39 | F103C8 资源表（定时器 3+1、ADC 2×12 位 10 通道、2×SPI/2×I2C/3×USART/USB/CAN、GPIO 37、SWD+JTAG） | DS5319 Table 2、Table 5 | 正确 |
| 40 | ESP32：双核 240 MHz、520 KB SRAM、448 KB ROM、34 GPIO | ESP32DS Features | 正确 |
| 41 | Arduino Uno R3：ATmega328P 16 MHz、32 KB Flash、2 KB SRAM | ARDUINO 数据手册 | 正确 |
| 42 | Flash/SRAM 分工与 20 KB 的实际含义 | DS5319 Table 2 | 正确 |
| 43 | PC13 低电平点亮（以原理图为准） | 板级经验，页内已限定 | 正确（经验） |
| 44 | 树莓派是应用处理器+Linux，实时性/低功耗不如 MCU | 通用 | 正确 |
| 45 | 开发方式表（CubeIDE/CMake/PlatformIO/Arduino core/Keil） | 通用 | 正确 |
| 46 | 能做什么/不适合什么 两张表 | 通用 | 正确 |
| 47 | 选型五个错（只看 Flash、系列上限、封装、温度、F103 短板） | DS5319 §7/Table 2 | 正确 |
| 48 | 温度等级 6=-40~85、7=-40~105 | DS5319 §7 原文 | 正确 |
| 49 | 系列上限不等于型号资源 | 通用 | 正确 |
| 50 | 三个坎（工具链复杂、生成代码长、配置错不报错） | 经验陈述 | 正确（经验） |

## 四、docs/hardware/stm-basics/05-toolchain.mdx（40 条）

| # | 页内断言 | 出处 | 结论 |
| --- | --- | --- | --- |
| 1 | 开发是一条流水线，IDE 只是把它包起来 | UM2609 §1.1 | 正确 |
| 2 | CubeIDE 内部用 GCC 编译、GDB 调试、OpenOCD/ST-LINK GDB server 连目标 | UM2609 §1.1 原文（GCC/LLVM、GDB、ST-LINK/OpenOCD/J-Link GDB server） | 正确 |
| 3 | 工具表：gcc/CMake/Ninja/OpenOCD/GDB/CubeMX/CubeProgrammer 的分工 | 通用；UM1718 §2.2、UM2609 §1.1 | 正确 |
| 4 | CubeMX 既可独立装，也在 CubeIDE 里 | UM1718 §1 与 §2.2 原文 | 正确 |
| 5 | CubeMX 生成的是初始化 C 代码 | UM1718 §2.2 原文 | 正确 |
| 6 | 支持 EWARM/MDK-Arm/CMake/Makefile（另有 STM32CubeIDE） | UM1718 §2.2 原文、§5.3 `project toolchain` 命令表 | 正确 |
| 7 | GCC 固定一个能编过本工程的版本并写进 README | 方法陈述 | 正确 |
| 8 | CMake 需支持 `target_link_options` 的版本 | CMake 3.13 引入该命令；页内 `cmake_minimum_required(VERSION 3.20)` | 正确 |
| 9 | OpenOCD 0.12 用 target/stm32f1x.cfg，master 改 target/st/stm32f1x.cfg | GitHub 原始文件实测（200/200；master 旧路径 404） | 正确 |
| 10 | Windows 装 CubeIDE 到纯英文短路径 | 方法陈述 | 正确 |
| 11 | 首次启动提示登录 ST 账号并下载器件支持包 | UM2609/UM1718 未载明强制登录；资料只能支持「按需下载器件支持包」 | 无法核实并降级（改为「提示登录，用于更新与下载」） |
| 12 | PowerShell 用 where.exe 验证四个工具 | 方法陈述 | 正确 |
| 13 | Debian/Ubuntu 包名 gcc-arm-none-eabi/cmake/ninja-build/openocd/gdb-multiarch | 发行版通用包名 | 正确 |
| 14 | ST-Link 需 udev 规则 | OpenOCD 发行包 contrib 说明 | 正确 |
| 15 | macOS 用 Arm 官方 GNU Toolchain 或 Homebrew | 方法陈述 | 正确 |
| 16 | 四条 `--version` 验证 PATH | 方法陈述 | 正确 |
| 17 | `-dumpmachine` 应输出 arm-none-eabi | GCC 行为 | 正确 |
| 18 | IDE 与命令行对比表 | 方法陈述 | 正确 |
| 19 | 工程结构（CMakeLists/cmake/Core/Drivers/startup/ld） | CubeMX 生成结构（UM1718 §2.2） | 正确 |
| 20 | 工具链文件用 CMAKE_SYSTEM_NAME Generic 与 CMAKE_TRY_COMPILE_TARGET_TYPE STATIC_LIBRARY | CMake 交叉编译通例 | 正确 |
| 21 | CMakeLists：cmake_minimum_required 3.20、project(blink C ASM) | CMAKE 文档 | 正确 |
| 22 | `-mcpu=cortex-m3 -mthumb`；F4 改 `-mcpu=cortex-m4 -mfpu=fpv4-sp-d16 -mfloat-abi=hard` | GCC-ARM（-mcpu/-mfpu/-mfloat-abi/-mthumb 选项） | 正确 |
| 23 | `-ffunction-sections/-fdata-sections` 配合 `--gc-sections` | GCC/binutils 通用做法 | 正确 |
| 24 | `-T` 指定链接脚本、`-Wl,-Map` 生成 map | GCC 链接选项 | 正确 |
| 25 | `--specs=nano.specs --specs=nosys.specs` | newlib specs 用法 | 正确 |
| 26 | `cmake -S/-B/-G` 与 `-DCMAKE_TOOLCHAIN_FILE` | CMAKE 文档（Synopsis 中 -S/-B/-G） | 正确 |
| 27 | elf/hex/bin/map 的用途 | BINUTILS objcopy；通用 | 正确 |
| 28 | `size` 输出 text/data/bss/dec/hex | BINUTILS size 文档示例（dec/hex 为三者之和） | 正确 |
| 29 | Flash≈text+data；RAM≈data+bss+栈+堆 | 通例（size 语义） | 正确 |
| 30 | F103C8 64 KB Flash / 20 KB SRAM | DS5319 Table 2 | 正确 |
| 31 | 栈溢出是运行时才发生 | 通例 | 正确 |
| 32 | openocd.cfg 四行（source interface/transport/adapter speed/source target） | OC-AD §8.3、§8.4；OC-TAP §10 | 正确 |
| 33 | `adapter speed` 单位 kHz，1000=1 MHz | OC-AD §8.4 | 正确 |
| 34 | `program build/blink.elf verify reset exit` | OC-FLASH §12.5 `program filename [preverify] [verify] [reset] [exit] [offset]` | 正确 |
| 35 | target 配置路径会随版本变（0.12 vs master） | GitHub 原始文件实测 | 正确 |
| 36 | OpenOCD 默认在 3333 提供 GDB Server | OC-GDB §20.1 | 正确 |
| 37 | 有些发行版用 gdb-multiarch 替代 | 发行版通用 | 正确 |
| 38 | GDB 五条命令（extended-remote/reset halt/load/break/continue） | OC-GDB §20.1~20.2 | 正确 |
| 39 | 环境错误表 12 行（PATH/Ninja/specs/RAM overflow/multiple definition/open failed/init mode/udev/固件） | OC-AD/OC-GEN 报错语义、CMake/GCC 报错语义 | 正确 |
| 40 | `Error: init mode failed` 与目标停不住/复用/读保护相关 | OpenOCD 连接报错语义（OC-AD §8、OC-RST §9.3） | 正确 |

---

## 本轮改动（8 处改正 + 1 处降级）

1. **01-swd-jtag**：`reset_config` 的 token 由 `srst_and_trst` 改为 `trst_and_srst`（OC-RST §9.3 原文为 trst_and_srst）。
2. **01-swd-jtag**：telnet 4444 的引用由 §20.1 改为 §15（4444 与 monitor 在 General Commands 章，§20.1 只讲 3333）。
3. **01-swd-jtag**：删掉「`target/stm32f1x.cfg` 名字多年没变」，改为 0.12 的 `tcl/target/stm32f1x.cfg` 与 master 的 `tcl/target/st/stm32f1x.cfg`（GitHub 实测）。
4. **01-swd-jtag**：补两条参考资料（TI SSYA002C 支撑 TAP 的 5 TCK 复位；OpenOCD General Commands 支撑 4444/3333）。
5. **02-trace**：删掉「手册用 `-dbgbase` 绕过 ROM Table」——OpenOCD 用户手册无此选项；改为看 `dap info` 与 MEM-AP BASE（OC-TAP §10）。
6. **02-trace**：`dap info` 的引用由 §11 改为 §10（TAP Declaration 实为第 10 章）。
7. **02-trace**：把「JTAG 与 UART 可同时用」改为「二选一，编译成 All（APPTRACE_DEST_ALL）后运行时切换」。
8. **01-what-is-stm32**：ADC 1 µs 的 APB2 取值由「14、28 或 56 MHz」改为「28 MHz（÷2）或 56 MHz（÷4）」，并写明 ADCCLK 必须 14 MHz、采样 1.5 周期（RM0008 §11.1/§11.6）。
9. **01-what-is-stm32**：家族图 U 节点由「超低功耗 M33 / TrustZone」改为「超低功耗 U0 / U5」（U0 是 M0+，原写法覆盖不到）。
10. **05-toolchain**（降级）：CubeIDE「首次启动会要求登录 ST 账号」改为「会提示登录（注册免费，用于更新与下载器件支持包）」——UM2609/UM1718 未载明强制登录。
11. **01-what-is-stm32**（补参考资料）：硬指标表引用了 DS12589（G431）与 DS11453（L431），但 `## 参考资料` 只列了 8 份数据手册中的 6 份；补上这两条并把编号顺延到 12 条（两条 URL 本机实测 200）。

## 未改动但值得记录的判断

- 01 的「半主机 BKPT 0xAB」：OpenOCD 有 `arm semihosting`（OC-ARCH §16），ARM 半主机的 BKPT 0xAB 编码属规范约定，本轮未找到公开可访问的标准原文，正文保留通用表述，未改数字。
- 02 的「ETM 可配地址/数据比较器、计数器、sequencer」：属 ETM 架构能力（OC-ARCH §16.1.2 让用户直接写 ETM_* 寄存器），OpenOCD 手册没有逐项列 API，正文以「配置思路」表述，未写成具体命令。
- 01 的「4 针 SWD 排针顺序无标准」「不共地是首因」「地线比降频更有效」属经验陈述，无文档可指，已在结论中标注「经验」。
- 05 的「CubeProgrammer 能升级调试器固件」为 ST 工具通用能力，本轮未逐条取证，未改。
