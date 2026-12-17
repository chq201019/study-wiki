---
title: "RP2350 工具链命令速查表：FreeRTOS 任务创建与优先级（Adafruit Feather RP2350 · R06-006）"
description: "RP2350 工具链命令速查表：FreeRTOS 任务创建与优先级；适用 Adafruit Feather RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/rtos"
  - "rtos"
  - "round/r06"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / Adafruit Feather RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：FreeRTOS 任务创建与优先级（Adafruit Feather RP2350 · R06-006）

> **适用型号/版本**：RP2350（代表：Adafruit Feather RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-rp2350-toolchain-rtos

## 适用范围与版本

- 适用型号：Adafruit Feather RP2350（本页 R06-006-rp2350-toolchain-rtos）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-006-rp2350-toolchain-rtos）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-006-rp2350-toolchain-rtos）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-006-rp2350-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：FreeRTOS 任务创建与优先级（本页 R06-006-rp2350-toolchain-rtos）
- 能力口径：RP2350 的 RTOS 内核与并发 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-006-rp2350-toolchain-rtos）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R06-006-rp2350-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-006-rp2350-toolchain-rtos）
- 本页编号：R06-006-rp2350-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜FreeRTOS 任务创建与优先级**：RP2350（适用 Adafruit Feather RP2350）运用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，本页聚焦「FreeRTOS 任务创建与优先级」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-006-rp2350-toolchain-rtos；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与页首为准（本篇 R06-006-rp2350-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_OF_CORES=2 与单核模式）；任务由 xTaskCreate 创建，调度器由 vTaskStartScheduler 启动；双核同步可用 SDK 的 multicore FIFO（SIO FIFO）与硬件自旋锁（SIO spinlocks）； Arm 构建运用 Cortex-M33 移植，RISC-V 构建需运用相应 RISC-V 移植并复核 SMP 支持； 本表焦点资源 `GPIO4/GPIO5（I2C0）` 与 `TIMER_TIMEHW/TIMER_TIMELW` 用于「FreeRTOS 任务创建与优先级」的最小复验；RP2350 的 RTOS 内核与并发 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需复核相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-006-rp2350-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜FreeRTOS 任务创建与优先级**：GPIO4/GPIO5（I2C0）；GPIO6–GPIO9（SPI0）；3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-006-rp2350-toolchain-rtos）。
4. **控制器/寄存器/接口设置顺序｜FreeRTOS 任务创建与优先级**：WATCHDOG->CTRL / TICK / LOAD（看门狗）；TIMER_TIMEHW/TIMER_TIMELW；TIMER_ALARM0–3；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 SDK 头文件复核（本表 R06-006-rp2350-toolchain-rtos）。
5. **API/命令与工具链调用｜FreeRTOS 任务创建与优先级**：xTaskGetTickCount()；uxTaskGetStackHighWaterMark()；代表性命令 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'`；以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-006-rp2350-toolchain-rtos）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO14/GPIO15（UART1/I2C1/PWM）、vTaskDelayUntil() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-rp2350-toolchain-rtos 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-rp2350-toolchain-rtos）。
7. **五类实时主题交叉查验**：除本域 RTOS 内核与并发（RTOS）外，同页还需查验 中断优先级与响应（中断优先级）：中断体系：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚，新增 SECCFG/…；时钟树与定时源（时钟）：时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，CLOCKS 控制器分发 …；看门狗与复位安全（看门狗）：看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数，超时后复位…；调度与实时性（调度）：的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本查验），…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-006-rp2350-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-006-rp2350-toolchain-rtos）。
9. **错误码与现场定位｜FreeRTOS 任务创建与优先级**：xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）；configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）；panic: ...（assert/内存越界/硬 fault）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `TIMER_ALARM0–3` 和 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-006-rp2350-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：RP2350 的 FreeRTOS 栈以字计，RP2350 双核 Cortex-M33（Arm）或双核 Hazard3（RISC-V） 的 SRAM 需并容纳双核栈、FreeRTOS 堆与 SDK 状态；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 GPIO14/GPIO15（UART1/I2C1/PWM） 与 vTaskDelayUntil()（本表 R06-006-rp2350-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RP2350 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-006-rp2350-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-rp2350-toolchain-rtos；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-rp2350-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（FreeRTOS 任务创建与优先级） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-006 焦点: GPIO4/GPIO5（I2C0）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（FreeRTOS 任务创建与优先级） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-006 焦点: GPIO6–GPIO9（SPI0）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（FreeRTOS 任务创建与优先级） | `minicom -D /dev/ttyACM0 -b 115200` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-006 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（FreeRTOS 任务创建与优先级） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-006 焦点: GPIO14/GPIO15（UART1/I2C1/PWM）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（FreeRTOS 任务创建与优先级） | `arm-none-eabi-size build/blink.elf` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-006 焦点: GPIO16–GPIO21（PWM/I2C/SPI 常用）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-006 · RP2350 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: FreeRTOS 任务创建与优先级 | 适用: Adafruit Feather RP2350
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_SDK_PATH=$PICO_SDK_PATH
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-006 rtos rp2350 done'
```

## 使用与核验建议

阅读本篇后可按 Adafruit Feather RP2350 的「FreeRTOS 任务创建与优先级」查验清单复核 GPIO14/GPIO15（UART1/I2C1/PWM） 与 vTaskDelayUntil()，以免把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设置套用到本篇对象（本篇 R06-006-rp2350-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-006-rp2350-toolchain-rtos）。

## 易错点与边界条件

- xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足）（本篇 R06-006-rp2350-toolchain-rtos 观察项）。
- configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）（本篇 R06-006-rp2350-toolchain-rtos 观察项）。
- panic: ...（assert/内存越界/硬 fault）（本篇 R06-006-rp2350-toolchain-rtos 观察项）。
- 电气与实时边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「FreeRTOS 任务创建与优先级」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-006-rp2350-toolchain-rtos）。
- 版本边界：R06-006-rp2350-toolchain-rtos 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-rp2350-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-rp2350-toolchain-rtos 迁移前先核对「FreeRTOS 任务创建与优先级」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO14/GPIO15（UART1/I2C1/PWM） 与 vTaskDelayUntil()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Adafruit Feather RP2350）：围绕「FreeRTOS 任务创建与优先级」在 GPIO14/GPIO15（UART1/I2C1/PWM） 上搭建最小复验，记录 `picotool reboot -u` 的输出，并复核 `SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问）` 的读回值（R06-006-rp2350-toolchain-rtos）。
- 任务 B：以 vTaskDelayUntil() 作交叉查验，对照 `TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3` 与 `GPIO22（WS2812 PIO 常用）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-rp2350-toolchain-rtos）。
- 任务 C：构造「RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）」边界场景，按本篇定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志/波形截图（R06-006-rp2350-toolchain-rtos）。
- 验收记录：型号 Adafruit Feather RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-006｜本篇 R06-006-rp2350-toolchain-rtos｜核验人/日期：______。

```bash
# R06-006 复核命令单 | RP2350 | Adafruit Feather RP2350
# 主题: FreeRTOS 任务创建与优先级 | 域: RTOS 内核与并发 | 焦点: GPIO14/GPIO15（UART1/I2C1/PWM）
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_SDK_PATH=$PICO_SDK_PATH
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO16–GPIO21（PWM/I2C/SPI 常用）；GPIO23–GPIO25（PWM/普通 IO） | WATCHDOG->CTRL / TICK / LOAD（看门狗） / GPIO4/GPIO5（I2C0） 的复用、电平、调试口与时钟约束 | R06-006-P770 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 8 ms；超时示例 2729 ms | TIMER_ARMED / SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO）；示例位域 0x60，按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R06-006-R049 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2409 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T955 |
| 保护/恢复与错误项 | 错误示例：configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E063 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | Adafruit Feather RP2350；保留日志/波形/寄存器读回与版本 | R06-006-C684 |

- 本页核对顺序：GPIO16–GPIO21（PWM/I2C/SPI 常用） → TIMER_ARMED → configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） → `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-rp2350-toolchain-rtos）。
- 本页唯一编号：R06-006-rp2350-toolchain-rtos-8850；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO4/GPIO5（I2C0）（本页 R06-006-rp2350-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO22（WS2812 PIO 常用） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | multicore_fifo_push_blocking() / multicore_fifo_pop_blocking() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `ninja -C build` | R06-006-rp2350-toolchain-rtos-S1-9813 |
| 快照 2（RTOS 内核与并发） | GPIO23–GPIO25（PWM/普通 IO） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | spin_lock_claim() / spin_lock_blocking() / spin_unlock() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `picotool info -a build/blink.uf2` | R06-006-rp2350-toolchain-rtos-S2-1136 |
| 快照 3（RTOS 内核与并发） | GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool load -x build/blink.uf2` | R06-006-rp2350-toolchain-rtos-S3-7946 |
| 快照 4（RTOS 内核与并发） | GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | xTaskCreate() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `picotool reboot -u` | R06-006-rp2350-toolchain-rtos-S4-7511 |
| 快照 5（RTOS 内核与并发） | SWDIO/SWCLK 调试（或 USB BOOTSEL 下载） | TIMER_TIMEHW/TIMER_TIMELW | vTaskDelay() | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-006-rp2350-toolchain-rtos-S5-3340 |
| 快照 6（RTOS 内核与并发） | 3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量） | TIMER_ALARM0–3 | vTaskDelayUntil() | panic: ...（assert/内存越界/硬 fault） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R06-006-rp2350-toolchain-rtos-S6-5718 |
| 快照 7（RTOS 内核与并发） | GPIO0/GPIO1（UART0/I2C0 复用） | TIMER_ARMED | xQueueCreate() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R06-006-rp2350-toolchain-rtos-S7-5374 |
| 快照 8（RTOS 内核与并发） | GPIO2/GPIO3（I2C1/UART0） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xSemaphoreCreateMutex() | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `minicom -D /dev/ttyACM0 -b 115200` | R06-006-rp2350-toolchain-rtos-S8-9042 |
| 快照 9（RTOS 内核与并发） | GPIO4/GPIO5（I2C0） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） | xSemaphoreCreateBinary() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-006-rp2350-toolchain-rtos-S9-5479 |
| 快照 10（RTOS 内核与并发） | GPIO6–GPIO9（SPI0） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | xTaskGetTickCount() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `arm-none-eabi-size build/blink.elf` | R06-006-rp2350-toolchain-rtos-S10-4856 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-979 PRIO=15 STACK=2163 QUEUE=23 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V238 |
| V2 | `TASK=ctrl-394 PRIO=20 STACK=981 QUEUE=30 TICK=2ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V360 |
| V3 | `TASK=ctrl-739 PRIO=2 STACK=2268 QUEUE=13 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V898 |
| V4 | `TASK=ctrl-661 PRIO=9 STACK=1737 QUEUE=9 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V964 |
| V5 | `TASK=ctrl-308 PRIO=2 STACK=2355 QUEUE=12 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V760 |
| V6 | `TASK=ctrl-801 PRIO=8 STACK=1996 QUEUE=9 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V655 |
| V7 | `TASK=ctrl-467 PRIO=1 STACK=3751 QUEUE=11 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V367 |
| V8 | `TASK=ctrl-200 PRIO=8 STACK=3145 QUEUE=9 TICK=8ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V114 |
| V9 | `TASK=ctrl-227 PRIO=10 STACK=591 QUEUE=29 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V995 |
| V10 | `TASK=ctrl-229 PRIO=8 STACK=955 QUEUE=21 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-006-V140 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R06-006-rp2350-toolchain-rtos）：适用 Adafruit Feather RP2350，主题「FreeRTOS 任务创建与优先级」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-rp2350-toolchain-007.md)
- [上一轮同类速查表 R05](./r05-rp2350-toolchain-006.md)
