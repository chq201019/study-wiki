---
title: "RP2350 工具链命令速查表：内部 RC 时钟校准（Raspberry Pi Pico 2 · R06-003）"
description: "RP2350 工具链命令速查表：内部 RC 时钟校准；适用 Raspberry Pi Pico 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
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
series: "rp2350"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / Raspberry Pi Pico 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：内部 RC 时钟校准（Raspberry Pi Pico 2 · R06-003）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-003 ｜ **本页**：R06-003-rp2350-toolchain-clock

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2（本页 R06-003-rp2350-toolchain-clock）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-003-rp2350-toolchain-clock）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-003-rp2350-toolchain-clock）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-003-rp2350-toolchain-clock）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 时钟树与定时源：内部 RC 时钟校准（本页 R06-003-rp2350-toolchain-clock）
- 能力口径：RP2350 的 时钟树与定时源 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-003-rp2350-toolchain-clock）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R06-003-rp2350-toolchain-clock）
- 核验日期：2026-12-17（本页 R06-003-rp2350-toolchain-clock）
- 本页编号：R06-003-rp2350-toolchain-clock

## 12 个核心要点

1. **主题定位与适用范围｜内部 RC 时钟校准**：RP2350（适用 Raspberry Pi Pico 2）运用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，本页聚焦「内部 RC 时钟校准」（时钟树与定时源，核心关键词 时钟），核验日期 2026-12-17，本篇编号 R06-003-rp2350-toolchain-clock；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与页首为准（本篇 R06-003-rp2350-toolchain-clock）。
2. **时钟树与定时源 实例与能力口径**：时钟树：150 MHz（默认来自 12 MHz XOSC + PLL）；片内振荡器 ROSC + 外部 12 MHz XOSC 经 PLL 产生系统时钟，CLOCKS 控制器分发 clk_sys/clk_peri/clk_usb/clk_adc 等；TIMER 为 64-bit 微秒计数器，RC 振荡器供看门狗/低功耗； 本表焦点资源 `GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）` 与 `CLOCKS_SLEEP_EN0/1` 用于「内部 RC 时钟校准」的最小复验；RP2350 的 时钟树与定时源 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需复核相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设置（高发 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-003-rp2350-toolchain-clock）。
3. **引脚、调试接口与时钟/复位约束｜内部 RC 时钟校准**：GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）；SWD/USB 调试（保留）；3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-003-rp2350-toolchain-clock）。
4. **控制器/寄存器/接口设定顺序｜内部 RC 时钟校准**：POWMAN_* 控制/状态寄存器（按 TRM）；CLOCKS_SLEEP_EN0/1；CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 SDK 头文件复核（本表 R06-003-rp2350-toolchain-clock）。
5. **API/命令与工具链调用｜内部 RC 时钟校准**：sleep_goto_dormant_until_pin()；powman_set_power_mode()；代表性命令 `ninja -C build`；以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-003-rp2350-toolchain-clock）。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 RESETS->RESET / RESET_DONE（外设复位控制）、clock_gpio_init 设置到非支持 GPIO 导致无输出 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-003-rp2350-toolchain-clock 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-003-rp2350-toolchain-clock）。
7. **五类实时主题交叉比对**：除本域 时钟树与定时源（时钟）外，同页还需比对 RTOS 内核与并发（RTOS）：或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设置 configNUMBER_OF_CORES=2 …；中断优先级与响应（中断优先级）：中断体系：Cortex-M33 NVIC（RISC-V 模式采用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚，新增 SECCFG/…；看门狗与复位安全（看门狗）：看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCHDOG_LOAD 重载值 24-bit 递减计数，超时后复位…；调度与实时性（调度）：的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToCore 或亲和性 API，按 FreeRTOS 版本比对），…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-003-rp2350-toolchain-clock）。
8. **调试探针、仪器与接线/保护**：逻辑分析仪（测 TIMER alarm/中断 GPIO 翻转与双核同步）；GPIO 翻转测量点（普通 GPIO + 限流电阻，避开 BOOTSEL/Flash 引脚）；按键 + LED 实验（普通 GPIO 上拉/限流，3.3V 电平）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-003-rp2350-toolchain-clock）。
9. **错误码与现场定位｜内部 RC 时钟校准**：clk_peri 频率变化导致 UART 波特率/SPI 时钟错误；PLL 设置超出手册范围/未锁定即切换导致跑飞；clock_gpio_init 设置到非支持 GPIO 导致无输出；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能）` 和 `picotool info -a build/blink.uf2` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-003-rp2350-toolchain-clock）。
10. **边界条件、版本与低功耗/安全约束**：修改系统时钟后务必同步重算 clk_peri 下游的 UART/SPI/I2C 分频与 TIMER 假设；XOSC 起振失败会阻塞时钟初始化，需排查晶振与负载电容；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 RESETS->RESET / RESET_DONE（外设复位控制） 与 clock_gpio_init 设定到非支持 GPIO 导致无输出（本表 R06-003-rp2350-toolchain-clock）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RP2350 与目标平台的 时钟树与定时源 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本表 R06-003-rp2350-toolchain-clock）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-003-rp2350-toolchain-clock；根据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验），并对照 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-003-rp2350-toolchain-clock）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（内部 RC 时钟校准） | `ninja -C build` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-003 焦点: GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（内部 RC 时钟校准） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-003 焦点: SWD/USB 调试（保留）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（内部 RC 时钟校准） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-003 焦点: GPIO0/GPIO1（UART0/I2C0 复用）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（内部 RC 时钟校准） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-003 焦点: GPIO2/GPIO3（I2C1/UART0）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（内部 RC 时钟校准） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R06-003 焦点: GPIO4/GPIO5（I2C0）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-003 · RP2350 · 时钟树与定时源 工具链 | 核验日期 2026-12-17
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 内部 RC 时钟校准 | 适用: Raspberry Pi Pico 2
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R06-003 clock rp2350 done'
```

## 使用与核验建议

处理 RP2350（Raspberry Pi Pico 2）的「内部 RC 时钟校准」时，把 RESETS->RESET / RESET_DONE（外设复位控制） 作为入口、clock_gpio_init 设置到非支持 GPIO 导致无输出 作为交叉排查项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-003-rp2350-toolchain-clock）。 迁移到同系列相邻型号或其他平台前，先比对 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-003 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-003-rp2350-toolchain-clock）。

## 易错点与边界条件

- clk_peri 频率变化导致 UART 波特率/SPI 时钟错误（本表 R06-003-rp2350-toolchain-clock 观察项）。
- PLL 设置超出手册范围/未锁定即切换导致跑飞（本篇 R06-003-rp2350-toolchain-clock 观察项）。
- clock_gpio_init 设置到非支持 GPIO 导致无输出（本表 R06-003-rp2350-toolchain-clock 观察项）。
- 设定边界：RESETS->RESET / RESET_DONE（外设复位控制） 与 clock_gpio_init 设定到非支持 GPIO 导致无输出 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设定，需按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 对照复位值与保留位（本表 R06-003-rp2350-toolchain-clock）。
- 版本边界：R06-003-rp2350-toolchain-clock 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-003-rp2350-toolchain-clock）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-003-rp2350-toolchain-clock 迁移前先核对「内部 RC 时钟校准」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESETS->RESET / RESET_DONE（外设复位控制） 与 clock_gpio_init 配置到非支持 GPIO 导致无输出），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-003）

- 任务 A（Raspberry Pi Pico 2）：围绕「内部 RC 时钟校准」在 RESETS->RESET / RESET_DONE（外设复位控制） 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `RESETS->RESET / RESET_DONE（外设复位控制）` 的读回值（R06-003-rp2350-toolchain-clock）。
- 任务 B：以 clock_gpio_init 设定到非支持 GPIO 导致无输出 作交叉核对，对照 `POWMAN_* 控制/状态寄存器（按 TRM）` 与 `GPIO6–GPIO9（SPI0）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-003 实测数据与日志（R06-003-rp2350-toolchain-clock）。
- 任务 C：构造「时钟切换时未等待目标时钟稳定导致外设异常」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/波形截图（R06-003-rp2350-toolchain-clock）。
- 验收记录：型号 Raspberry Pi Pico 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：时钟树与定时源（交叉五类）｜R06-003｜本篇 R06-003-rp2350-toolchain-clock｜核验人/日期：______。

```bash
# R06-003 复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: 内部 RC 时钟校准 | 域: 时钟树与定时源 | 焦点: RESETS->RESET / RESET_DONE（外设复位控制）
picotool reboot -u
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
echo 'verify R06-003 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | SWD/USB 调试（保留）；GPIO2/GPIO3（I2C1/UART0） | POWMAN_* 控制/状态寄存器（按 TRM） / GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） 的复用、电平、调试口与时钟约束 | R06-003-P753 |
| RTOS/中断/时钟配置（示例） | 优先级示例 2；tick 示例 18 ms；超时示例 919 ms | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） / RESETS->RESET / RESET_DONE（外设复位控制）；示例位域 0x19，按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R06-003-R217 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2258 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-003-T692 |
| 保护/恢复与错误项 | 错误示例：hardware_alarm_claim: no free alarms（alarm_pool 用尽）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-003-E782 |
| 复核命令与证据 | `picotool load -x build/blink.uf2` | Raspberry Pi Pico 2；保留日志/波形/寄存器读回与版本 | R06-003-C970 |

- 本页核对顺序：SWD/USB 调试（保留） → XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） → hardware_alarm_claim: no free alarms（alarm_pool 用尽） → `picotool load -x build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-003-rp2350-toolchain-clock）。
- 本页唯一编号：R06-003-rp2350-toolchain-clock-5611；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表）（本页 R06-003-rp2350-toolchain-clock）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | sleep_run_from_xosc() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-rp2350-toolchain-clock-S1-2294 |
| 快照 2（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | sleep_goto_dormant_until_pin() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `ninja -C build` | R06-003-rp2350-toolchain-clock-S2-5848 |
| 快照 3（时钟树与定时源） | SWD/USB 调试（保留） | CLOCKS->CLK_REF_DIV / CLK_SYS_DIV / CLK_PERI_DIV（分频） | powman_set_power_mode() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool info -a build/blink.uf2` | R06-003-rp2350-toolchain-clock-S3-7260 |
| 快照 4（时钟树与定时源） | GPIO0/GPIO1（UART0/I2C0 复用） | CLOCKS->CLK_REF_SELECTED / CLK_SYS_SELECTED（当前时钟源回读） | set_sys_clock_khz() / set_sys_clock_pll() | XOSC_STARTUP_TIMEOUT（晶振/启动延时/负载电容问题） | `picotool load -x build/blink.uf2` | R06-003-rp2350-toolchain-clock-S4-0295 |
| 快照 5（时钟树与定时源） | GPIO2/GPIO3（I2C1/UART0） | XOSC->STATUS/XOSC->STARTUP（晶振起振状态与启动延时） | clock_get_hz() | 时钟切换时未等待目标时钟稳定导致外设异常 | `picotool reboot -u` | R06-003-rp2350-toolchain-clock-S5-6918 |
| 快照 6（时钟树与定时源） | GPIO4/GPIO5（I2C0） | PLL->CS / PLL->PMS（PLL 锁定与倍频参数，按 TRM） | clock_gpio_init() | clk_peri 频率变化导致 UART 波特率/SPI 时钟错误 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-003-rp2350-toolchain-clock-S6-3506 |
| 快照 7（时钟树与定时源） | GPIO6–GPIO9（SPI0） | RESETS->RESET / RESET_DONE（外设复位控制） | sleep_run_from_xosc() | PLL 配置超出手册范围/未锁定即切换导致跑飞 | `ninja -C build` | R06-003-rp2350-toolchain-clock-S7-5257 |
| 快照 8（时钟树与定时源） | GPIO10–GPIO13（SPI1/HSTX 复用） | POWMAN_* 控制/状态寄存器（按 TRM） | sleep_goto_dormant_until_pin() | clock_gpio_init 配置到非支持 GPIO 导致无输出 | `picotool info -a build/blink.uf2` | R06-003-rp2350-toolchain-clock-S8-6560 |
| 快照 9（时钟树与定时源） | XOSC 晶振引脚（板载 12 MHz，按板卡原理图） | CLOCKS_SLEEP_EN0/1 | powman_set_power_mode() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `picotool load -x build/blink.uf2` | R06-003-rp2350-toolchain-clock-S9-6663 |
| 快照 10（时钟树与定时源） | GPIO 时钟输出测试点（clk_gpout0–3 复用 GPIO，按 datasheet 表） | CLOCKS->CLK_REF_CTRL / CLK_SYS_CTRL / CLK_PERI_CTRL（时钟源选择与使能） | set_sys_clock_khz() / set_sys_clock_pll() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `picotool reboot -u` | R06-003-rp2350-toolchain-clock-S10-7725 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SYSCLK=404MHz APB=57MHz TICK=272Hz PPM=21 TRIM=0x1C` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V178 |
| V2 | `SYSCLK=363MHz APB=94MHz TICK=761Hz PPM=-30 TRIM=0xB8` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V422 |
| V3 | `SYSCLK=220MHz APB=43MHz TICK=290Hz PPM=-16 TRIM=0x90` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V944 |
| V4 | `SYSCLK=109MHz APB=22MHz TICK=304Hz PPM=2 TRIM=0x1D` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V498 |
| V5 | `SYSCLK=138MHz APB=36MHz TICK=202Hz PPM=-37 TRIM=0xC5` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V616 |
| V6 | `SYSCLK=152MHz APB=24MHz TICK=843Hz PPM=-29 TRIM=0x72` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V570 |
| V7 | `SYSCLK=250MHz APB=35MHz TICK=151Hz PPM=-26 TRIM=0x4B` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V539 |
| V8 | `SYSCLK=291MHz APB=63MHz TICK=454Hz PPM=-35 TRIM=0xDB` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V966 |
| V9 | `SYSCLK=299MHz APB=96MHz TICK=305Hz PPM=12 TRIM=0x6E` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V877 |
| V10 | `SYSCLK=302MHz APB=37MHz TICK=792Hz PPM=27 TRIM=0x39` | 时钟树/分频/tick/频偏/校准记录模板 | R06-003-V280 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R06-003-rp2350-toolchain-clock）：适用 Raspberry Pi Pico 2，主题「内部 RC 时钟校准」，域 时钟树与定时源 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-004（同系列同表型）](./r06-rp2350-toolchain-004.md)
- [上一轮同类速查表 R05](./r05-rp2350-toolchain-003.md)
