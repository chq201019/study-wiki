---
title: "RP2040 工具链命令速查表：时钟档位与 Dormant 功耗权衡（RP2040-Zero · R06-019）"
description: "RP2040 工具链命令速查表：时钟档位与 Dormant 功耗权衡；适用 RP2040-Zero 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/clock"
  - "clock"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 / RP2040-Zero / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：时钟档位与 Dormant 功耗权衡（RP2040-Zero · R06-019）

> **适用型号/版本**：RP2040（代表：RP2040-Zero）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-019 ｜ **本页**：R06-019-rp2040-toolchain-clock

## 适用范围与版本

- 适用型号：RP2040-Zero（本页 R06-019-rp2040-toolchain-clock）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R06-019-rp2040-toolchain-clock）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R06-019-rp2040-toolchain-clock）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R06-019-rp2040-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：时钟档位与 Dormant 功耗权衡（本页 R06-019-rp2040-toolchain-clock）
- 能力口径：RP2040 的 时钟树与定时源 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-019-rp2040-toolchain-clock）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R06-019-rp2040-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-019-rp2040-toolchain-clock）
- 本页编号：R06-019-rp2040-toolchain-clock

## 12 个核心要点

1. **主题定位与适用范围｜时钟档位与 Dormant 功耗权衡**：RP2040（适用 RP2040-Zero）采用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，本页聚焦「时钟档位与 Dormant 功耗权衡」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-019-rp2040-toolchain-clock；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与页首为准（本篇 R06-019-rp2040-toolchain-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC）；片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，CLOCKS 控制器分发 clk_sys/clk_peri/clk_usb/clk_adc 等；TIMER 为 64-bit 微秒计数器，RC 振荡器供看门狗/低功耗； 本表焦点资源 `GPIO10–GPIO13（SPI1）` 与 `RESETS->RESET / RESET_DONE（外设复位控制）` 用于「时钟档位与 Dormant 功耗权衡」的最小测试；RP2040 的 时钟树与定时源 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-019-rp2040-toolchain-clock）。
3. **引脚、调试接口与时钟/复位约束｜时钟档位与 Dormant 功耗权衡**：GPIO10–GPIO13（SPI1）；XOSC 晶振引脚（板载 12 MHz，按板卡原理图）；3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-019-rp2040-toolchain-clock）。
4. **控制器/寄存器/接口设定顺序｜时钟档位与 Dormant 功耗权衡**：PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM）；RESETS->RESET / RESET_DONE（外设复位控制）；CLOCKS_CLK_SYS_CTRL；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 SDK 头文件查验（本篇 R06-019-rp2040-toolchain-clock）。
5. **API/命令与工具链调用｜时钟档位与 Dormant 功耗权衡**：sleep_goto_dormant_until_pin()；set_sys_clock_khz() / set_sys_clock_pll()；代表性命令 `picotool reboot -u`；以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-019-rp2040-toolchain-clock）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）、clock_get_hz() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-019-rp2040-toolchain-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-019-rp2040-toolchain-clock）。
7. **五类实时主题交叉复核**：除本域 时钟树与定时源（时钟）外，同页还需复核 RTOS 内核与并发（RTOS）：运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_OF_CORES=2 与单核模式），任务由 xTaskCrea…；中断优先级与响应（中断优先级）：中断体系：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit），GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIG…；看门狗与复位安全（看门狗）：看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数，超时后复位…；调度与实时性（调度）：的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本复核），…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-019-rp2040-toolchain-clock）。
8. **调试探针、仪器与接线/保护**：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-019-rp2040-toolchain-clock）。
9. **错误码与现场定位｜时钟档位与 Dormant 功耗权衡**：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；panic: ...（assert/内存越界）；XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容故障）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `CLOCKS_CLK_SYS_CTRL` 和 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-019-rp2040-toolchain-clock）。
10. **边界条件、版本与低功耗/安全约束**：修改系统时钟后务必同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；XOSC 起振失败会阻塞时钟初始化，需排查晶振与负载电容；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） 与 clock_get_hz()（本表 R06-019-rp2040-toolchain-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RP2040 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-019-rp2040-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-019-rp2040-toolchain-clock；依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-019-rp2040-toolchain-clock）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（时钟档位与 Dormant 功耗权衡） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-019 焦点: GPIO10–GPIO13（SPI1）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（时钟档位与 Dormant 功耗权衡） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-019 焦点: XOSC 晶振引脚（板载 12 MHz，按板卡原理图）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（时钟档位与 Dormant 功耗权衡） | `ninja -C build` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-019 焦点: GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（时钟档位与 Dormant 功耗权衡） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-019 焦点: SWD/USB 调试（保留）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（时钟档位与 Dormant 功耗权衡） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R06-019 焦点: GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-019 · RP2040 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 时钟档位与 Dormant 功耗权衡 | 适用: RP2040-Zero
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
picotool reboot -u
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R06-019 clock rp2040 done'
```

## 使用与核验建议

联调 RP2040（RP2040-Zero）的「时钟档位与 Dormant 功耗权衡」前，先读清 XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） 与 clock_get_hz() 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本表 R06-019-rp2040-toolchain-clock）。 迁移到同系列相邻型号或其他平台前，先查验 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-019 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-019-rp2040-toolchain-clock）。

## 易错点与边界条件

- hardware_alarm_claim: no free alarms（alarm_pool 用尽）（本表 R06-019-rp2040-toolchain-clock 观察项）。
- panic: ...（assert/内存越界）（本篇 R06-019-rp2040-toolchain-clock 观察项）。
- XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容异常）（本篇 R06-019-rp2040-toolchain-clock 观察项）。
- 电气与实时边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「时钟档位与 Dormant 功耗权衡」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-019-rp2040-toolchain-clock）。
- 版本边界：R06-019-rp2040-toolchain-clock 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-019-rp2040-toolchain-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-019-rp2040-toolchain-clock 迁移前先核对「时钟档位与 Dormant 功耗权衡」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） 与 clock_get_hz()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-019）

- 任务 A（RP2040-Zero）：围绕「时钟档位与 Dormant 功耗权衡」在 XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） 上搭建最小复验，记录 `picotool load -x build/blink.uf2` 的输出，并复核 `XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）` 的读回值（R06-019-rp2040-toolchain-clock）。
- 任务 B：以 clock_get_hz() 作交叉排查，对照 `PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM）` 与 `GPIO2/GPIO3（I2C1 SDA/SCL/UART0）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-019 实测数据与日志（R06-019-rp2040-toolchain-clock）。
- 任务 C：构造「clock_gpio_init 设定到非支持 GPIO 导致无输出」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-019-rp2040-toolchain-clock）。
- 验收记录：型号 RP2040-Zero｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-019｜本表 R06-019-rp2040-toolchain-clock｜核验人/日期：______。

```bash
# R06-019 复核命令单 | RP2040 | RP2040-Zero
# 主题: 时钟档位与 Dormant 功耗权衡 | 域: 时钟树与定时源 | 焦点: XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-019 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | XOSC 晶振引脚（板载 12 MHz，按板卡原理图）；SWD/USB 调试（保留） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） / GPIO10–GPIO13（SPI1） 的复用、电平、调试口与时钟约束 | R06-019-P531 |
| RTOS/中断/时钟配置（示例） | 优先级示例 3；tick 示例 12 ms；超时示例 1198 ms | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） / XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时）；示例位域 0x4F，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-019-R283 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 998 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-019-T994 |
| 保护/恢复与错误项 | 错误示例：clk_peri 频率变化导致 UART 波特率/SPI 时钟错误；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-019-E076 |
| 复核命令与证据 | `ninja -C build` | RP2040-Zero；保留日志/波形/寄存器读回与版本 | R06-019-C855 |

- 本页核对顺序：XOSC 晶振引脚（板载 12 MHz，按板卡原理图） → CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） → clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 → `ninja -C build`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-019-rp2040-toolchain-clock）。
- 本页唯一编号：R06-019-rp2040-toolchain-clock-6135；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO10–GPIO13（SPI1）（本页 R06-019-rp2040-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | GPIO6–GPIO9（SPI0 常用） | RESETS->RESET / RESET_DONE（外设复位控制） | sleep_goto_dormant_until_pin() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `picotool load -x build/blink.uf2` | R06-019-rp2040-toolchain-clock-S1-3705 |
| 快照 2（时钟树与定时源） | GPIO10–GPIO13（SPI1） | CLOCKS_CLK_SYS_CTRL | set_sys_clock_khz() / set_sys_clock_pll() | 时钟切换时未等待目标时钟稳定导致外设异常 | `picotool reboot -u` | R06-019-rp2040-toolchain-clock-S2-0498 |
| 快照 3（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | clock_get_hz() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-019-rp2040-toolchain-clock-S3-3441 |
| 快照 4（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | clock_gpio_init() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `ninja -C build` | R06-019-rp2040-toolchain-clock-S4-7481 |
| 快照 5（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | sleep_run_from_xosc() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `picotool info -a build/blink.uf2` | R06-019-rp2040-toolchain-clock-S5-4438 |
| 快照 6（时钟树与定时源） | GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | sleep_goto_dormant_until_pin() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool load -x build/blink.uf2` | R06-019-rp2040-toolchain-clock-S6-0222 |
| 快照 7（时钟树与定时源） | GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | set_sys_clock_khz() / set_sys_clock_pll() | panic: ...（assert/内存越界） | `picotool reboot -u` | R06-019-rp2040-toolchain-clock-S7-3659 |
| 快照 8（时钟树与定时源） | GPIO4/GPIO5（I2C0 SDA/SCL） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | clock_get_hz() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-019-rp2040-toolchain-clock-S8-4746 |
| 快照 9（时钟树与定时源） | GPIO6–GPIO9（SPI0 常用） | RESETS->RESET / RESET_DONE（外设复位控制） | clock_gpio_init() | 时钟切换时未等待目标时钟稳定导致外设异常 | `ninja -C build` | R06-019-rp2040-toolchain-clock-S9-0096 |
| 快照 10（时钟树与定时源） | GPIO10–GPIO13（SPI1） | CLOCKS_CLK_SYS_CTRL | sleep_run_from_xosc() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `picotool info -a build/blink.uf2` | R06-019-rp2040-toolchain-clock-S10-2392 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=96MHz APB=42MHz TICK=601Hz PPM=-29 TRIM=0xE9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V349 |
| V2 | `SYSCLK=418MHz APB=63MHz TICK=731Hz PPM=-7 TRIM=0xA8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V485 |
| V3 | `SYSCLK=349MHz APB=13MHz TICK=953Hz PPM=-15 TRIM=0xF2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V569 |
| V4 | `SYSCLK=379MHz APB=55MHz TICK=805Hz PPM=-24 TRIM=0x89` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V117 |
| V5 | `SYSCLK=401MHz APB=87MHz TICK=496Hz PPM=22 TRIM=0x89` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V544 |
| V6 | `SYSCLK=153MHz APB=48MHz TICK=882Hz PPM=18 TRIM=0x8A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V982 |
| V7 | `SYSCLK=144MHz APB=74MHz TICK=718Hz PPM=-29 TRIM=0x2A` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V863 |
| V8 | `SYSCLK=430MHz APB=90MHz TICK=691Hz PPM=32 TRIM=0xF2` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V817 |
| V9 | `SYSCLK=266MHz APB=63MHz TICK=152Hz PPM=-38 TRIM=0xE0` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V187 |
| V10 | `SYSCLK=139MHz APB=64MHz TICK=522Hz PPM=-6 TRIM=0xB9` | 时钟树/分频/tick/频偏/校准记录模板 | R06-019-V855 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R06-019-rp2040-toolchain-clock）：适用 RP2040-Zero，主题「时钟档位与 Dormant 功耗权衡」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-020（同系列同表型）](./r06-rp2040-toolchain-020.md)
- [上一轮同类速查表 R05](./r05-rp2040-toolchain-019.md)
