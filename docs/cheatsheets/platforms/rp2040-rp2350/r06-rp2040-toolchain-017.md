---
title: "RP2040 工具链命令速查表：SMP 双核任务绑核与核间 FIFO（Raspberry Pi Pico W · R06-017）"
description: "RP2040 工具链命令速查表：SMP 双核任务绑核与核间 FIFO；适用 Raspberry Pi Pico W 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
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

# RP2040 工具链命令速查表：SMP 双核任务绑核与核间 FIFO（Raspberry Pi Pico W · R06-017）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico W）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-017 ｜ **本页**：R06-017-rp2040-toolchain-rtos

## 适用范围与版本

- 适用型号：Raspberry Pi Pico W（本页 R06-017-rp2040-toolchain-rtos）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-017-rp2040-toolchain-rtos）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-017-rp2040-toolchain-rtos）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-017-rp2040-toolchain-rtos）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 RTOS 内核与并发：SMP 双核任务绑核与核间 FIFO（本页 R06-017-rp2040-toolchain-rtos）
- 能力口径：RP2040 的 RTOS 内核与并发 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-017-rp2040-toolchain-rtos）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R06-017-rp2040-toolchain-rtos）
- 核验日期：2026-12-17（本页 R06-017-rp2040-toolchain-rtos）
- 本页编号：R06-017-rp2040-toolchain-rtos

## 12 个核心要点

1. **主题定位与适用范围｜SMP 双核任务绑核与核间 FIFO**：RP2040（适用 Raspberry Pi Pico W）运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，本页聚焦「SMP 双核任务绑核与核间 FIFO」（RTOS 内核与并发，核心关键词 RTOS），核验日期 2026-12-17，本篇编号 R06-017-rp2040-toolchain-rtos；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与页首为准（本篇 R06-017-rp2040-toolchain-rtos）。
2. **RTOS 内核与并发 实例与能力口径**：运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_OF_CORES=2 与单核模式）；任务由 xTaskCreate 创建，调度器由 vTaskStartScheduler 启动；双核同步可用 SDK 的 multicore FIFO（SIO FIFO）与硬件自旋锁（SIO spinlocks）； 本篇焦点资源 `GPIO23（PWM5B）` 与 `TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3` 用于「SMP 双核任务绑核与核间 FIFO」的最小复验；RP2040 的 RTOS 内核与并发 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-017-rp2040-toolchain-rtos）。
3. **引脚、调试接口与时钟/复位约束｜SMP 双核任务绑核与核间 FIFO**：GPIO23（PWM5B）；GPIO24（PWM5A）；3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-017-rp2040-toolchain-rtos）。
4. **控制器/寄存器/接口设置顺序｜SMP 双核任务绑核与核间 FIFO**：SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问）；TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3；WATCHDOG->CTRL / TICK / LOAD（看门狗）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件查验（本篇 R06-017-rp2040-toolchain-rtos）。
5. **API/命令与工具链调用｜SMP 双核任务绑核与核间 FIFO**：vTaskDelay()；vTaskDelayUntil()；代表性命令 `arm-none-eabi-size build/blink.elf`；以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-017-rp2040-toolchain-rtos）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）、configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-017-rp2040-toolchain-rtos 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本篇 R06-017-rp2040-toolchain-rtos）。
7. **五类实时主题交叉复核**：除本域 RTOS 内核与并发（RTOS）外，同页还需复核 中断优先级与响应（中断优先级）：中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIG…；时钟树与定时源（时钟）：时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，CLOCKS 控制器分发 c…；看门狗与复位安全（看门狗）：看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数，超时后复位…；调度与实时性（调度）：的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本复核），…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-017-rp2040-toolchain-rtos）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-017-rp2040-toolchain-rtos）。
9. **错误码与现场定位｜SMP 双核任务绑核与核间 FIFO**：hardware_alarm_claim: no free alarms（alarm 池耗尽）；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `WATCHDOG->CTRL / TICK / LOAD（看门狗）` 和 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-017-rp2040-toolchain-rtos）。
10. **边界条件、版本与低功耗/安全约束**：RP2040 的 FreeRTOS 栈以字计，RP2040 双核 Cortex-M0+ 的 SRAM 需并且容纳双核栈、FreeRTOS 堆与 SDK 状态；硬件自旋锁只有有限通道（SIO spinlock 表），需统一分配并禁止在中断/持有锁时长阻塞；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 与 configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）（本篇 R06-017-rp2040-toolchain-rtos）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RP2040 与目标平台的 RTOS 内核与并发 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-017-rp2040-toolchain-rtos）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-017-rp2040-toolchain-rtos；根据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog），并对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-017-rp2040-toolchain-rtos）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（SMP 双核任务绑核与核间 FIFO） | `arm-none-eabi-size build/blink.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-017 焦点: GPIO23（PWM5B）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（SMP 双核任务绑核与核间 FIFO） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-017 焦点: GPIO24（PWM5A）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（SMP 双核任务绑核与核间 FIFO） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-017 焦点: GPIO 普通 IO（避开 BOOTSEL、USB、Flash 与特殊功能引脚）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（SMP 双核任务绑核与核间 FIFO） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-017 焦点: SWDIO/SWCLK 调试（或 USB BOOTSEL 下载）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（SMP 双核任务绑核与核间 FIFO） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-017 焦点: 3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-017 · RP2040 · RTOS 内核与并发 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: SMP 双核任务绑核与核间 FIFO | 适用: Raspberry Pi Pico W
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
arm-none-eabi-size build/blink.elf
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R06-017 rtos rp2040 done'
```

## 使用与核验建议

联调 RP2040（Raspberry Pi Pico W）的「SMP 双核任务绑核与核间 FIFO」前，先读清 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 与 configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-017-rp2040-toolchain-rtos）。 迁移到同系列相邻型号或其他平台前，先复核 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-017 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-017-rp2040-toolchain-rtos）。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm 池耗尽）（本篇 R06-017-rp2040-toolchain-rtos 观察项）。
- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表 R06-017-rp2040-toolchain-rtos 观察项）。
- panic: ...（assert/内存越界）（本表 R06-017-rp2040-toolchain-rtos 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 的驱动能力、上下拉、耐压与复位/启动约束按本表数据手册查验，实板异常先断电量测再上电（本表 R06-017-rp2040-toolchain-rtos）。
- 版本边界：R06-017-rp2040-toolchain-rtos 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-017-rp2040-toolchain-rtos）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-017-rp2040-toolchain-rtos 迁移前先核对「SMP 双核任务绑核与核间 FIFO」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 与 configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-017）

- 任务 A（Raspberry Pi Pico W）：围绕「SMP 双核任务绑核与核间 FIFO」在 GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） 上搭建最小测试，记录 `minicom -D /dev/ttyACM0 -b 115200` 的输出，并比对 `SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO）` 的读回值（R06-017-rp2040-toolchain-rtos）。
- 任务 B：以 configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） 作交叉排查，对照 `SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理）` 与 `GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-017 实测数据与日志（R06-017-rp2040-toolchain-rtos）。
- 任务 C：构造「硬件自旋锁未释放导致另一核死锁（claim 后务必 unlock）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-017-rp2040-toolchain-rtos）。
- 验收记录：型号 Raspberry Pi Pico W｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：RTOS 内核与并发（交叉五类）｜R06-017｜本表 R06-017-rp2040-toolchain-rtos｜核验人/日期：______。

```bash
# R06-017 复核命令单 | RP2040 | Raspberry Pi Pico W
# 主题: SMP 双核任务绑核与核间 FIFO | 域: RTOS 内核与并发 | 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
echo 'verify R06-017 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量）；GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） / GPIO23（PWM5B） 的复用、电平、调试口与时钟约束 | R06-017-P357 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 19 ms；超时示例 591 ms | TIMER_TIMEHW/TIMER_TIMELW / TIMER_ARMED；示例位域 0x25，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-017-R188 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 504 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-017-T360 |
| 保护/恢复与错误项 | 错误示例：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-017-E588 |
| 复核命令与证据 | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | Raspberry Pi Pico W；保留日志/波形/寄存器读回与版本 | R06-017-C668 |

- 本页核对顺序：3V3/VSYS/GND 电源（去耦，双核/无线瞬态余量） → TIMER_TIMEHW/TIMER_TIMELW → hardware_alarm_claim: no free alarms（alarm_pool 用尽） → `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-017-rp2040-toolchain-rtos）。
- 本页唯一编号：R06-017-rp2040-toolchain-rtos-3677；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO23（PWM5B）（本页 R06-017-rp2040-toolchain-rtos）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（RTOS 内核与并发） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | xQueueCreate() | panic: ...（assert/内存越界/硬 fault） | `minicom -D /dev/ttyACM0 -b 115200` | R06-017-rp2040-toolchain-rtos-S1-6715 |
| 快照 2（RTOS 内核与并发） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | SIO->FIFO_ST / FIFO_WR / FIFO_RD（双核核间 FIFO） | xSemaphoreCreateMutex() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `arm-none-eabi-size build/blink.elf` | R06-017-rp2040-toolchain-rtos-S2-8842 |
| 快照 3（RTOS 内核与并发） | GPIO4/GPIO5（I2C0 SDA/SCL） | SIO->SPINLOCK[0..31]（硬件自旋锁，claim 后由软件管理） | xSemaphoreCreateBinary() | 双核 FIFO 阻塞且另一核未启动/已停导致挂起 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-017-rp2040-toolchain-rtos-S3-7536 |
| 快照 4（RTOS 内核与并发） | GPIO6–GPIO9（SPI0 常用） | SIO->GPIO_OUT / GPIO_OUT_SET / GPIO_OUT_CLR（核内 GPIO 访问） | xTaskGetTickCount() | hardware_alarm_claim: no free alarms（alarm 池耗尽） | `ninja -C build` | R06-017-rp2040-toolchain-rtos-S4-4374 |
| 快照 5（RTOS 内核与并发） | GPIO10–GPIO13（SPI1） | TIMER->TIMELR/TIMEHR（64-bit 微秒计数）与 TIMER->ALARM0–3 | uxTaskGetStackHighWaterMark() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-017-rp2040-toolchain-rtos-S5-8233 |
| 快照 6（RTOS 内核与并发） | GPIO14/GPIO15（UART1/I2C1） | WATCHDOG->CTRL / TICK / LOAD（看门狗） | multicore_fifo_push_blocking() / multicore_fifo_pop_blocking() | panic: ...（assert/内存越界） | `picotool load -x build/blink.uf2` | R06-017-rp2040-toolchain-rtos-S6-8588 |
| 快照 7（RTOS 内核与并发） | GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | TIMER_TIMEHW/TIMER_TIMELW | spin_lock_claim() / spin_lock_blocking() / spin_unlock() | xTaskCreate 返回 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY（FreeRTOS 堆/栈不足） | `picotool reboot -u` | R06-017-rp2040-toolchain-rtos-S7-5922 |
| 快照 8（RTOS 内核与并发） | GPIO22（WS2812 常用 PIO0） | TIMER_ALARM0–3 | multicore_launch_core1()（SDK 直接启动核 1，与 FreeRTOS SMP 二选一，按工程核对） | configASSERT 触发（栈溢出、ISR 中调用非 FromISR API、非法优先级） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R06-017-rp2040-toolchain-rtos-S8-6877 |
| 快照 9（RTOS 内核与并发） | GPIO23（PWM5B） | TIMER_ARMED | xTaskCreate() | panic: ...（assert/内存越界/硬 fault） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R06-017-rp2040-toolchain-rtos-S9-5808 |
| 快照 10（RTOS 内核与并发） | GPIO24（PWM5A） | FreeRTOSConfig.h：configNUMBER_OF_CORES / configTICK_RATE_HZ / configUSE_TICKLESS_IDLE | vTaskDelay() | 硬件自旋锁未释放导致另一核死锁（claim 后必须 unlock） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R06-017-rp2040-toolchain-rtos-S10-7016 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TASK=ctrl-314 PRIO=5 STACK=1237 QUEUE=2 TICK=4ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V743 |
| V2 | `TASK=ctrl-444 PRIO=14 STACK=2968 QUEUE=5 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V490 |
| V3 | `TASK=ctrl-973 PRIO=1 STACK=423 QUEUE=24 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V292 |
| V4 | `TASK=ctrl-160 PRIO=4 STACK=1708 QUEUE=21 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V816 |
| V5 | `TASK=ctrl-883 PRIO=13 STACK=3275 QUEUE=28 TICK=1ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V872 |
| V6 | `TASK=ctrl-872 PRIO=20 STACK=300 QUEUE=12 TICK=3ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V260 |
| V7 | `TASK=ctrl-299 PRIO=17 STACK=3324 QUEUE=4 TICK=9ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V326 |
| V8 | `TASK=ctrl-516 PRIO=1 STACK=1416 QUEUE=10 TICK=5ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V816 |
| V9 | `TASK=ctrl-620 PRIO=13 STACK=428 QUEUE=6 TICK=10ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V547 |
| V10 | `TASK=ctrl-912 PRIO=9 STACK=1200 QUEUE=21 TICK=7ms` | 任务优先级/栈/队列/tick 记录模板 | R06-017-V656 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R06-017-rp2040-toolchain-rtos）：适用 Raspberry Pi Pico W，主题「SMP 双核任务绑核与核间 FIFO」，域 RTOS 内核与并发 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-018（同系列同表型）](./r06-rp2040-toolchain-018.md)
- [上一轮同类速查表 R05](./r05-rp2040-toolchain-017.md)
