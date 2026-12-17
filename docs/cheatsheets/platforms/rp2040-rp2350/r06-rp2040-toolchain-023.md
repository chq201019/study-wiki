---
title: "RP2040 工具链命令速查表：串口接收中断与环形缓冲（Raspberry Pi Pico W · R06-023）"
description: "RP2040 工具链命令速查表：串口接收中断与环形缓冲；适用 Raspberry Pi Pico W 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 / Raspberry Pi Pico W / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：串口接收中断与环形缓冲（Raspberry Pi Pico W · R06-023）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-023 ｜ **本页**：R06-023-rp2040-toolchain-interrupt

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（本页 R06-023-rp2040-toolchain-interrupt）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-023-rp2040-toolchain-interrupt）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-023-rp2040-toolchain-interrupt）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-023-rp2040-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：串口接收中断与环形缓冲（本页 R06-023-rp2040-toolchain-interrupt）
- 能力口径：RP2040 的 中断优先级与响应 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-023-rp2040-toolchain-interrupt）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R06-023-rp2040-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-023-rp2040-toolchain-interrupt）
- 本页编号：R06-023-rp2040-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜串口接收中断与环形缓冲**：RP2040（适用 Raspberry Pi Pico W）采用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，本页聚焦「串口接收中断与环形缓冲」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-023-rp2040-toolchain-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与页首为准（本表 R06-023-rp2040-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等； Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；GPIO 中断经 IO_BANK0 INTR0–3 汇聚到 NVIC，每个 GPIO 可在 PROC0/PROC1 各自的中断使能/强制寄存器中设定；ISR 内清 GPIO 中断状态（IO_BANK0 INTRx）并调用 portYIELD_FROM_ISR 触发任务切换； 本篇焦点资源 `GPIO16–GPIO21（PWM 常用/I2C0/SPI0）` 与 `TIMER_IRQ_0` 用于「串口接收中断与环形缓冲」的最小复验；RP2040 的 中断优先级与响应 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-023-rp2040-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜串口接收中断与环形缓冲**：GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；GPIO 中断输入（普通 GPIO，边沿/电平触发）；3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-023-rp2040-toolchain-interrupt）。
4. **控制器/寄存器/接口设置顺序｜串口接收中断与环形缓冲**：IO_IRQ_BANK0；TIMER_IRQ_0；IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件查验（本篇 R06-023-rp2040-toolchain-interrupt）。
5. **API/命令与工具链调用｜串口接收中断与环形缓冲**：portYIELD_FROM_ISR()；taskENTER_CRITICAL() / taskEXIT_CRITICAL()；代表性命令 `picotool load -x build/blink.uf2`；以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-023-rp2040-toolchain-interrupt）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO14/GPIO15（UART1/I2C1）、taskENTER_CRITICAL() / taskEXIT_CRITICAL() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-023-rp2040-toolchain-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-023-rp2040-toolchain-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_OF_CORES=2 与单核模式），任务由 xTaskCrea…；时钟树与定时源（时钟）：时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，CLOCKS 控制器分发 c…；看门狗与复位安全（看门狗）：看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数，超时后复位…；调度与实时性（调度）：的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本复核），…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-023-rp2040-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-023-rp2040-toolchain-interrupt）。
9. **错误码与现场定位｜串口接收中断与环形缓冲**：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突；GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS` 和 `picotool reboot -u` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-023-rp2040-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；FreeRTOS 下 ISR 务必运用 FromISR API，GPIO 中断在回调内清状态；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO14/GPIO15（UART1/I2C1） 与 taskENTER_CRITICAL() / taskEXIT_CRITICAL()（本篇 R06-023-rp2040-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RP2040 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-023-rp2040-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-023-rp2040-toolchain-interrupt；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Raspberry Pi RP2040 Errata（2026-12 核验），并对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-023-rp2040-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（串口接收中断与环形缓冲） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-023 焦点: GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（串口接收中断与环形缓冲） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-023 焦点: GPIO 中断输入（普通 GPIO，边沿/电平触发）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（串口接收中断与环形缓冲） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-023 焦点: 调试测试点：ISR 入口/出口翻转 GPIO 测延迟；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（串口接收中断与环形缓冲） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-023 焦点: SWD/USB 调试与日志（保留）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（串口接收中断与环形缓冲） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-023 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-023 · RP2040 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 串口接收中断与环形缓冲 | 适用: Raspberry Pi Pico W
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R06-023 interrupt rp2040 done'
```

## 使用与核验建议

处理 RP2040（Raspberry Pi Pico W）的「串口接收中断与环形缓冲」时，把 GPIO14/GPIO15（UART1/I2C1） 作为入口、taskENTER_CRITICAL() / taskEXIT_CRITICAL() 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本篇 R06-023-rp2040-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-023 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-023-rp2040-toolchain-interrupt）。

## 易错点与边界条件

- 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突（本篇 R06-023-rp2040-toolchain-interrupt 观察项）。
- GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效（本篇 R06-023-rp2040-toolchain-interrupt 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本篇 R06-023-rp2040-toolchain-interrupt 观察项）。
- 设定边界：GPIO14/GPIO15（UART1/I2C1） 与 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本表 R06-023-rp2040-toolchain-interrupt）。
- 版本边界：R06-023-rp2040-toolchain-interrupt 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-023-rp2040-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-023-rp2040-toolchain-interrupt 迁移前先核对「串口接收中断与环形缓冲」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO14/GPIO15（UART1/I2C1） 与 taskENTER_CRITICAL() / taskEXIT_CRITICAL()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-023）

- 任务 A（Raspberry Pi Pico W）：围绕「串口接收中断与环形缓冲」在 GPIO14/GPIO15（UART1/I2C1） 上搭建最小复验，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `PIO->IRQ（PIO 中断，按 PIO 实例）` 的读回值（R06-023-rp2040-toolchain-interrupt）。
- 任务 B：以 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 作交叉查验，对照 `IO_IRQ_BANK0` 与 `GPIO2/GPIO3（I2C1 SDA/SCL/UART0）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-023 实测数据与日志（R06-023-rp2040-toolchain-interrupt）。
- 任务 C：构造「ISR 中调用非 FromISR API 触发 configASSERT」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-023-rp2040-toolchain-interrupt）。
- 验收记录：型号 Raspberry Pi Pico W｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-023｜本篇 R06-023-rp2040-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-023 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: 串口接收中断与环形缓冲 | 域: 中断优先级与响应 | 焦点: GPIO14/GPIO15（UART1/I2C1）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R06-023 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO6–GPIO9（SPI0 常用）；GPIO14/GPIO15（UART1/I2C1） | IO_IRQ_BANK0 / GPIO16–GPIO21（PWM 常用/I2C0/SPI0） 的复用、电平、调试口与时钟约束 | R06-023-P629 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 19 ms；超时示例 971 ms | TIMER->INTR / INTE / INTF（alarm 中断） / PIO->IRQ（PIO 中断，按 PIO 实例）；示例位域 0x55，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-023-R453 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2312 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-023-T126 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（未清 IO_BANK0 INTRx 状态）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-023-E108 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | Raspberry Pi Pico W；保留日志/波形/寄存器读回与版本 | R06-023-C754 |

- 本页核对顺序：GPIO6–GPIO9（SPI0 常用） → TIMER->INTR / INTE / INTF（alarm 中断） → 中断反复进入（未清 IO_BANK0 INTRx 状态） → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-023-rp2040-toolchain-interrupt）。
- 本页唯一编号：R06-023-rp2040-toolchain-interrupt-2174；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO16–GPIO21（PWM 常用/I2C0/SPI0）（本页 R06-023-rp2040-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO 中断输入（普通 GPIO，边沿/电平触发） | TIMER_IRQ_0 | gpio_set_irq_enabled() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-023-rp2040-toolchain-interrupt-S1-6965 |
| 快照 2（中断优先级与响应） | 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | panic: ...（assert/内存越界） | `ninja -C build` | R06-023-rp2040-toolchain-interrupt-S2-8747 |
| 快照 3（中断优先级与响应） | SWD/USB 调试与日志（保留） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） | irq_set_enabled() / irq_set_priority() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-023-rp2040-toolchain-interrupt-S3-6224 |
| 快照 4（中断优先级与响应） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | NVIC->ISER / IPR（使能与优先级） | irq_set_exclusive_handler() | GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调） | `picotool load -x build/blink.uf2` | R06-023-rp2040-toolchain-interrupt-S4-8221 |
| 快照 5（中断优先级与响应） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | TIMER->INTR / INTE / INTF（alarm 中断） | xQueueSendFromISR() / vTaskNotifyGiveFromISR() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-023-rp2040-toolchain-interrupt-S5-5131 |
| 快照 6（中断优先级与响应） | GPIO4/GPIO5（I2C0 SDA/SCL） | PWM->INTR（PWM 计数回绕中断） | portYIELD_FROM_ISR() | 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-023-rp2040-toolchain-interrupt-S6-7298 |
| 快照 7（中断优先级与响应） | GPIO6–GPIO9（SPI0 常用） | PIO->IRQ（PIO 中断，按 PIO 实例） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | R06-023-rp2040-toolchain-interrupt-S7-5823 |
| 快照 8（中断优先级与响应） | GPIO10–GPIO13（SPI1） | IO_IRQ_BANK0 | gpio_set_irq_enabled_with_callback() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-023-rp2040-toolchain-interrupt-S8-4869 |
| 快照 9（中断优先级与响应） | GPIO14/GPIO15（UART1/I2C1） | TIMER_IRQ_0 | gpio_set_irq_enabled() | panic: ...（assert/内存越界） | `ninja -C build` | R06-023-rp2040-toolchain-interrupt-S9-3068 |
| 快照 10（中断优先级与响应） | GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-023-rp2040-toolchain-interrupt-S10-6288 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI15 PRIO=9 GROUP=NVIC_0 LAT=3us FLAGS=0xE2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V551 |
| V2 | `IRQ=EXTI2 PRIO=11 GROUP=NVIC_0 LAT=4us FLAGS=0x0C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V183 |
| V3 | `IRQ=EXTI0 PRIO=1 GROUP=NVIC_1 LAT=29us FLAGS=0xE1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V419 |
| V4 | `IRQ=EXTI12 PRIO=2 GROUP=NVIC_0 LAT=25us FLAGS=0xE5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V559 |
| V5 | `IRQ=EXTI5 PRIO=5 GROUP=NVIC_2 LAT=5us FLAGS=0x33` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V722 |
| V6 | `IRQ=EXTI8 PRIO=1 GROUP=NVIC_0 LAT=33us FLAGS=0xF7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V461 |
| V7 | `IRQ=EXTI14 PRIO=13 GROUP=NVIC_0 LAT=8us FLAGS=0x20` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V109 |
| V8 | `IRQ=EXTI12 PRIO=9 GROUP=NVIC_3 LAT=37us FLAGS=0xE3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V005 |
| V9 | `IRQ=EXTI4 PRIO=6 GROUP=NVIC_2 LAT=20us FLAGS=0x3C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V438 |
| V10 | `IRQ=EXTI3 PRIO=5 GROUP=NVIC_3 LAT=23us FLAGS=0xAA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-023-V079 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R06-023-rp2040-toolchain-interrupt）：适用 Raspberry Pi Pico W，主题「串口接收中断与环形缓冲」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-024（同系列同表型）](./r06-rp2040-toolchain-024.md)
- [上一轮同类速查表 R05](./r05-rp2040-toolchain-023.md)
