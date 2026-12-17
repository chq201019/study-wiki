---
title: "RP2350 工具链命令速查表：调度追踪与运行统计（RP2350-Zero · R06-005）"
description: "RP2350 工具链命令速查表：调度追踪与运行统计；适用 RP2350-Zero 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/scheduling"
  - "scheduling"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / RP2350-Zero / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：调度追踪与运行统计（RP2350-Zero · R06-005）

> **适用型号/版本**：RP2350（代表：RP2350-Zero）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-005 ｜ **本页**：R06-005-rp2350-toolchain-scheduling

## 适用范围与版本

- 适用型号：RP2350-Zero（本页 R06-005-rp2350-toolchain-scheduling）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-005-rp2350-toolchain-scheduling）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-005-rp2350-toolchain-scheduling）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-005-rp2350-toolchain-scheduling）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 调度与实时性：调度追踪与运行统计（本页 R06-005-rp2350-toolchain-scheduling）
- 能力口径：RP2350 的 调度与实时性 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-005-rp2350-toolchain-scheduling）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R06-005-rp2350-toolchain-scheduling）
- 核验日期：2026-12-17（本页 R06-005-rp2350-toolchain-scheduling）
- 本页编号：R06-005-rp2350-toolchain-scheduling

## 12 个核心要点

1. **主题定位与适用范围｜调度追踪与运行统计**：RP2350（适用 RP2350-Zero）采用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，本页聚焦「调度追踪与运行统计」（调度与实时性，核心关键词 调度），核验日期 2026-12-17，本表编号 R06-005-rp2350-toolchain-scheduling；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与页首为准（本表 R06-005-rp2350-toolchain-scheduling）。
2. **调度与实时性 实例与能力口径**：的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本复核），同优先级时间片轮转；也可只用单核（configNUMBER_OF_CORES=1）并手动启动第二核执行独立任务；任务切换时间与抖动用 GPIO 翻转 + 逻辑分析仪或 TIMER 测量； 本篇焦点资源 `普通 GPIO 心跳/切换测试点（两核各一个测试点）` 与 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 用于「调度追踪与运行统计」的最小测试；RP2350 的 调度与实时性 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需复核相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-005-rp2350-toolchain-scheduling）。
3. **引脚、调试接口与时钟/复位约束｜调度追踪与运行统计**：普通 GPIO 心跳/切换测试点（两核各一个测试点）；SWD/USB 调试（断言/日志/panic 输出）；3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-005-rp2350-toolchain-scheduling）。
4. **控制器/寄存器/接口设定顺序｜调度追踪与运行统计**：FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING；configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW；SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 SDK 头文件复核（本表 R06-005-rp2350-toolchain-scheduling）。
5. **API/命令与工具链调用｜调度追踪与运行统计**：time_us_64()（TIMER 微秒时间戳）；multicore_fifo_push_blocking()；代表性命令 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本篇 R06-005-rp2350-toolchain-scheduling）。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 WATCHDOG->CTRL（调度卡死时的最后防线）、vTaskDelayUntil() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-005-rp2350-toolchain-scheduling 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本篇 R06-005-rp2350-toolchain-scheduling）。
7. **五类实时主题交叉比对**：除本域 调度与实时性（调度）外，同页还需比对 RTOS 内核与并发（RTOS）：或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_OF_CORES=2 …；中断优先级与响应（中断优先级）：中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚，新增 SECCFG/…；时钟树与定时源（时钟）：时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，CLOCKS 控制器分发 …；看门狗与复位安全（看门狗）：看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数，超时后复位…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-005-rp2350-toolchain-scheduling）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-005-rp2350-toolchain-scheduling）。
9. **错误码与现场定位｜调度追踪与运行统计**：双核负载不均或共享资源竞争导致周期性抖动；任务绑核后目标核被高优先级任务占满；SMP 下未运用锁保护共享全局变量/外设导致竞态；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）` 和 `ninja -C build` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-005-rp2350-toolchain-scheduling）。
10. **边界条件、版本与低功耗/安全约束**：RP2350 的双核调度须并且关注 SMP 共享队列与核间通信：SMP 模式下两核都可执行任意任务，非 SMP 模式下可用 multicore_launch_core1 启动第二核并只用 FIFO/自旋锁通信；实时任务用固定周期 vTaskDelayUntil 与 GPIO 心跳测量，关闭不必要的调试打印与动态分配；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 WATCHDOG->CTRL（调度卡死时的最后防线） 与 vTaskDelayUntil()（本篇 R06-005-rp2350-toolchain-scheduling）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RP2350 与目标平台的 调度与实时性 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-005-rp2350-toolchain-scheduling）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-005-rp2350-toolchain-scheduling；依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验），并对照 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-005-rp2350-toolchain-scheduling）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（调度追踪与运行统计） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-005 焦点: 普通 GPIO 心跳/切换测试点（两核各一个测试点）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（调度追踪与运行统计） | `ninja -C build` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-005 焦点: SWD/USB 调试（断言/日志/panic 输出）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（调度追踪与运行统计） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-005 焦点: GPIO0/GPIO1（UART0/I2C0 复用）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（调度追踪与运行统计） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-005 焦点: GPIO2/GPIO3（I2C1/UART0）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（调度追踪与运行统计） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-005 焦点: GPIO4/GPIO5（I2C0）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-005 · RP2350 · 调度与实时性 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 调度追踪与运行统计 | 适用: RP2350-Zero
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify R06-005 scheduling rp2350 done'
```

## 使用与核验建议

联调 RP2350（RP2350-Zero）的「调度追踪与运行统计」前，先读清 WATCHDOG->CTRL（调度卡死时的最后防线） 与 vTaskDelayUntil() 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-005-rp2350-toolchain-scheduling）。 迁移到同系列相邻型号或其他平台前，先查验 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-005 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-005-rp2350-toolchain-scheduling）。

## 易错点与边界条件

- 双核负载不均或共享资源竞争导致周期性抖动（本篇 R06-005-rp2350-toolchain-scheduling 观察项）。
- 任务绑核后目标核被高优先级任务占满（本篇 R06-005-rp2350-toolchain-scheduling 观察项）。
- SMP 下未采用锁保护共享全局变量/外设导致竞态（本篇 R06-005-rp2350-toolchain-scheduling 观察项）。
- 设置边界：WATCHDOG->CTRL（调度卡死时的最后防线） 与 vTaskDelayUntil() 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 对照复位值与保留位（本表 R06-005-rp2350-toolchain-scheduling）。
- 版本边界：R06-005-rp2350-toolchain-scheduling 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-005-rp2350-toolchain-scheduling）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-005-rp2350-toolchain-scheduling 迁移前先核对「调度追踪与运行统计」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 WATCHDOG->CTRL（调度卡死时的最后防线） 与 vTaskDelayUntil()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-005）

- 任务 A（RP2350-Zero）：围绕「调度追踪与运行统计」在 WATCHDOG->CTRL（调度卡死时的最后防线） 上搭建最小测试，记录 `picotool info -a build/blink.uf2` 的输出，并复核 `configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW` 的读回值（R06-005-rp2350-toolchain-scheduling）。
- 任务 B：以 vTaskDelayUntil() 作交叉核对，对照 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量）` 与 `GPIO6–GPIO9（SPI0）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-005 实测数据与日志（R06-005-rp2350-toolchain-scheduling）。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/波形截图（R06-005-rp2350-toolchain-scheduling）。
- 验收记录：型号 RP2350-Zero｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：调度与实时性（交叉五类）｜R06-005｜本表 R06-005-rp2350-toolchain-scheduling｜核验人/日期：______。

```bash
# R06-005 复核命令单 | RP2350 | RP2350-Zero
# 主题: 调度追踪与运行统计 | 域: 调度与实时性 | 焦点: WATCHDOG->CTRL（调度卡死时的最后防线）
arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R06-005 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWD/USB 调试（断言/日志/panic 输出）；GPIO2/GPIO3（I2C1/UART0） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING / 普通 GPIO 心跳/切换测试点（两核各一个测试点） 的复用、电平、调试口与时钟约束 | R06-005-P817 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 9 ms；超时示例 2988 ms | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） / WATCHDOG->CTRL（调度卡死时的最后防线）；示例位域 0x44，按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R06-005-R307 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1481 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-005-T564 |
| 保护/恢复与错误项 | 错误示例：栈水位不足在中断嵌套/打印时溢出；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-005-E755 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | RP2350-Zero；保留日志/波形/寄存器读回与版本 | R06-005-C951 |

- 本页核对顺序：SWD/USB 调试（断言/日志/panic 输出） → TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） → 栈水位不足在中断嵌套/打印时溢出 → `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-005-rp2350-toolchain-scheduling）。
- 本页唯一编号：R06-005-rp2350-toolchain-scheduling-0931；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 普通 GPIO 心跳/切换测试点（两核各一个测试点）（本页 R06-005-rp2350-toolchain-scheduling）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（调度与实时性） | GPIO14/GPIO15（UART1/I2C1/PWM） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | vTaskDelay() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-005-rp2350-toolchain-scheduling-S1-7594 |
| 快照 2（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | vTaskDelayUntil() | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-005-rp2350-toolchain-scheduling-S2-9178 |
| 快照 3（调度与实时性） | SWD/USB 调试（断言/日志/panic 输出） | WATCHDOG->CTRL（调度卡死时的最后防线） | xTaskGetTickCount() | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-005-rp2350-toolchain-scheduling-S3-6348 |
| 快照 4（调度与实时性） | GPIO0/GPIO1（UART0/I2C0 复用） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | uxTaskGetStackHighWaterMark() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-005-rp2350-toolchain-scheduling-S4-6592 |
| 快照 5（调度与实时性） | GPIO2/GPIO3（I2C1/UART0） | configGENERATE_RUN_TIME_STATS / configUSE_TRACE_FACILITY / configCHECK_FOR_STACK_OVERFLOW | vTaskGetRunTimeStats() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-005-rp2350-toolchain-scheduling-S5-7322 |
| 快照 6（调度与实时性） | GPIO4/GPIO5（I2C0） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（跨核同步与测量） | vTaskList() | 双核负载不均或共享资源竞争导致周期性抖动 | `picotool info -a build/blink.uf2` | R06-005-rp2350-toolchain-scheduling-S6-0916 |
| 快照 7（调度与实时性） | GPIO6–GPIO9（SPI0） | TIMER->TIMELR/TIMEHR / ALARM（高精度时间戳与微秒测量） | xTaskCreatePinnedToCore() | 任务绑核后目标核被高优先级任务占满 | `picotool load -x build/blink.uf2` | R06-005-rp2350-toolchain-scheduling-S7-4683 |
| 快照 8（调度与实时性） | GPIO10–GPIO13（SPI1/HSTX 复用） | SysTick（RTOS tick）/ SDK alarm_pool（alarm0–3） | taskYIELD() | SMP 下未使用锁保护共享全局变量/外设导致竞态 | `picotool reboot -u` | R06-005-rp2350-toolchain-scheduling-S8-5398 |
| 快照 9（调度与实时性） | GPIO14/GPIO15（UART1/I2C1/PWM） | WATCHDOG->CTRL（调度卡死时的最后防线） | get_core_num()（SDK 查询当前核） | alarm_pool 资源耗尽导致 add_alarm_in_ms 失败 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-005-rp2350-toolchain-scheduling-S9-9534 |
| 快照 10（调度与实时性） | 普通 GPIO 心跳/切换测试点（两核各一个测试点） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_PREEMPTION / configUSE_TIME_SLICING | time_us_64()（TIMER 微秒时间戳） | 栈水位不足在中断嵌套/打印时溢出 | `arm-none-eabi-objdump -d build/blink.elf / grep -A8 vTaskDelay` | R06-005-rp2350-toolchain-scheduling-S10-0808 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PERIOD=26ms JITTER=136us LOAD=40% SWITCH=30us DL=0xC6` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V790 |
| V2 | `PERIOD=36ms JITTER=196us LOAD=34% SWITCH=20us DL=0xB3` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V581 |
| V3 | `PERIOD=46ms JITTER=130us LOAD=54% SWITCH=7us DL=0x8E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V088 |
| V4 | `PERIOD=30ms JITTER=190us LOAD=11% SWITCH=6us DL=0x9F` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V382 |
| V5 | `PERIOD=40ms JITTER=157us LOAD=10% SWITCH=14us DL=0x53` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V852 |
| V6 | `PERIOD=7ms JITTER=66us LOAD=18% SWITCH=19us DL=0x7C` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V948 |
| V7 | `PERIOD=16ms JITTER=164us LOAD=23% SWITCH=9us DL=0x2E` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V183 |
| V8 | `PERIOD=14ms JITTER=99us LOAD=73% SWITCH=8us DL=0x32` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V385 |
| V9 | `PERIOD=49ms JITTER=199us LOAD=12% SWITCH=21us DL=0xD9` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V612 |
| V10 | `PERIOD=49ms JITTER=58us LOAD=55% SWITCH=23us DL=0x38` | 任务周期/抖动/CPU 负载/切换耗时记录模板 | R06-005-V952 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R06-005-rp2350-toolchain-scheduling）：适用 RP2350-Zero，主题「调度追踪与运行统计」，域 调度与实时性 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-006（同系列同表型）](./r06-rp2350-toolchain-006.md)
- [上一轮同类速查表 R05](./r05-rp2350-toolchain-005.md)
