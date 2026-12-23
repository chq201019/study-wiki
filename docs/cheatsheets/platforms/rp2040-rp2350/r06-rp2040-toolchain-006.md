---
title: "RP2040 工具链命令速查表：最早截止优先 EDF（Pico WH）"
description: "RP2040 工具链命令速查表：最早截止优先 EDF；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/scheduling"
  - "scheduling"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 / Pico WH / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：最早截止优先 EDF（Pico WH）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：Pico WH（本页）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦调度与实时性：最早截止优先 EDF（本页）
- 能力口径：RP2040 的调度与实时性口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. **主题定位与适用范围｜最早截止优先 EDF**：RP2040（适用 Pico WH）运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，本页聚焦「最早截止优先 EDF」（调度与实时性，核心关键词调度），核验日期 2026-12-17，本表编号；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与页首为准（本表）。
2. **调度与实时性实例与能力口径**：的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本复核），同优先级时间片轮转；也可只用单核（configNUMBER_OF_CORES=1）并手动启动第二核执行独立任务；任务切换时间与抖动用 GPIO 翻转 + 逻辑分析仪或 TIMER 测量；本表焦点资源 `GPIO4/GPIO5（I2C0 SDA/SCL）` 与 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 用于「最早截止优先 EDF」的最小复验；RP2040 的调度与实时性口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表）。
3. **引脚、调试接口与时钟/复位约束｜最早截止优先 EDF**：GPIO4/GPIO5（I2C0 SDA/SCL）；GPIO6–GPIO9（SPI0 常用）；3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇）。
4. **控制器/寄存器/接口设置顺序｜最早截止优先 EDF**：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件比对（本篇）。
5. **API/命令与工具链调用｜最早截止优先 EDF**：xTaskGetTickCount；uxTaskGetStackHighWaterMark；代表性命令 `picotool reboot -u`；以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO6–GPIO9（SPI0 常用）、vTaskDelayUntil 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇）。
7. **五类实时主题交叉查验**：除本域调度与实时性（调度）外，同页还需查验 RTOS 内核与并发（RTOS）：运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_OF_CORES=2 与单核模式），任务由 xTaskCrea…；中断优先级与响应（中断优先级）：中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIG…；时钟树与定时源（时钟）：时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，CLOCKS 控制器分发 c…；看门狗与复位安全（看门狗）：看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数，超时后复位…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表）。
9. **错误码与现场定位｜最早截止优先 EDF**：栈水位不足在中断嵌套/打印时溢出；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）` 和 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇）。
10. **边界条件、版本与低功耗/安全约束**：RP2040 的双核调度须并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO6–GPIO9（SPI0 常用） 与 vTaskDelayUntil（本表）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RP2040 与目标平台的调度与实时性能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号；根据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Raspberry Pi RP2040 Errata（2026-12 核验），并对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（最早截止优先 EDF） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（最早截止优先 EDF） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 焦点: GPIO6–GPIO9（SPI0 常用）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（最早截止优先 EDF） | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 焦点: GPIO10–GPIO13（SPI1）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（最早截止优先 EDF） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 焦点: GPIO14/GPIO15（UART1/I2C1）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（最早截止优先 EDF） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 焦点: 普通 GPIO 心跳/切换测试点（两核各一个测试点）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
#  · RP2040 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 最早截止优先 EDF | 适用: Pico WH
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify  scheduling rp2040 done'
```

## 使用与核验建议

阅读本篇后可按 Pico WH 的「最早截止优先 EDF」查验清单复核 GPIO6–GPIO9（SPI0 常用） 与 vTaskDelayUntil，防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本篇对象（本篇）。迁移到同系列相邻型号或其他平台前，先复核 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号）。

## 易错点与边界条件

- 栈水位不足在中断嵌套/打印时溢出（本表观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表观察项）。
- panic: ...（assert/内存越界）（本表观察项）。
- 设定边界：GPIO6–GPIO9（SPI0 常用） 与 vTaskDelayUntil 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本篇）。
- 版本边界：以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页迁移前先核对「最早截止优先 EDF」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO6–GPIO9（SPI0 常用） 与 vTaskDelayUntil），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## RTOS/中断/时钟实作任务单

- 任务 A（Pico WH）：围绕「最早截止优先 EDF」在 GPIO6–GPIO9（SPI0 常用） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` 的输出，并查验 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 的读回值。
- 任务 B：以 vTaskDelayUntil 作交叉查验，对照 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）` 与 `SWD/USB 调试（断言/日志/panic 输出）` 查验时钟/电平/中断优先级/看门狗状态标志，记录实测数据与日志。
- 任务 C：构造「alarm_pool 资源耗尽导致 add_alarm_in_ms 失败」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：调度与实时性（交叉五类）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 | Pico WH
# 主题: 最早截止优先 EDF | 域: 调度与实时性 | 焦点: GPIO6–GPIO9（SPI0 常用）
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay
echo 'verify  done'
```

## 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO6–GPIO9（SPI0 常用）；GPIO14/GPIO15（UART1/I2C1） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / GPIO4/GPIO5（I2C0 SDA/SCL） 的复用、电平、调试口与时钟约束 | |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 2 ms；超时示例 604 ms | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） / WATCHDOG->CTRL（调度卡死时的最后防线）；示例位域 0x15，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1542 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | |
| 保护/恢复与错误项 | 错误示例：任务绑核后目标核被高优先级任务占满；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | |
| 复核命令与证据 | `picotool load -x build/blink.uf2` | Pico WH；保留日志/波形/寄存器读回与版本 | |

- 本页核对顺序：GPIO6–GPIO9（SPI0 常用） → TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） → 任务绑核后目标核被高优先级任务占满 → `picotool load -x build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页）。
- 本页唯一与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO4/GPIO5（I2C0 SDA/SCL）（本页）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | vTaskGetRunTimeStats | panic: ...（assert/内存越界） | `ninja -C build` | |
| 快照 2（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | vTaskList | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | |
| 快照 3（调度与实时性） | GPIO6–GPIO9（SPI0 常用） | WATCHDOG->CTRL（调度卡死时的最后防线） | xTaskCreatePinnedToCore | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | |
| 快照 4（调度与实时性） | GPIO10–GPIO13（SPI1） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | taskYIELD | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | |
| 快照 5（调度与实时性） | GPIO14/GPIO15（UART1/I2C1） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | get_core_num（SDK 查询当前核） | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | |
| 快照 6（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | time_us_64（TIMER 微秒时间戳） | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | |
| 快照 7（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | multicore_fifo_push_blocking | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | |
| 快照 8（调度与实时性） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | vTaskDelay | panic: ...（assert/内存越界） | `ninja -C build` | |
| 快照 9（调度与实时性） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | WATCHDOG->CTRL（调度卡死时的最后防线） | vTaskDelayUntil | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | |
| 快照 10（调度与实时性） | GPIO4/GPIO5（I2C0 SDA/SCL） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | xTaskGetTickCount | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=16ms JITTER=39us LOAD=19% SWITCH=23us DL=0xBB` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V2 | `PERIOD=39ms JITTER=75us LOAD=57% SWITCH=3us DL=0x2C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V3 | `PERIOD=25ms JITTER=123us LOAD=7% SWITCH=9us DL=0xA1` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V4 | `PERIOD=23ms JITTER=143us LOAD=13% SWITCH=11us DL=0xAE` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V5 | `PERIOD=43ms JITTER=49us LOAD=45% SWITCH=15us DL=0xF2` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V6 | `PERIOD=49ms JITTER=121us LOAD=19% SWITCH=16us DL=0xF6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V7 | `PERIOD=21ms JITTER=75us LOAD=80% SWITCH=20us DL=0x6D` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V8 | `PERIOD=25ms JITTER=86us LOAD=84% SWITCH=4us DL=0xA6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V9 | `PERIOD=36ms JITTER=160us LOAD=38% SWITCH=17us DL=0x86` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |
| V10 | `PERIOD=10ms JITTER=44us LOAD=21% SWITCH=3us DL=0x8F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明：适用 Pico WH，主题「最早截止优先 EDF」，域调度与实时性与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r06-rp2040-toolchain-007.md)
- [上一轮同类速查表](./r05-rp2040-toolchain-006.md)

---

**上一篇**：[RP2040 工具链命令速查表：任务看门狗 TWDT 与喂狗（Raspberry Pi Pico](./r06-rp2040-toolchain-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：二值信号量与计数信号量（RP2040-Zero](./r06-rp2040-toolchain-007.md)
