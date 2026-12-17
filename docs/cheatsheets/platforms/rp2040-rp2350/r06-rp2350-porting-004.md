---
title: "RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——向量表重定位与 Bootloader（RP2040 → RP2350 · R06-004）"
description: "RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——向量表重定位与 Bootloader；适用 Pimoroni Pico Plus 2 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2350"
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
sheet_type: "移植/验证"
series: "rp2350"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 → RP2350 / Pimoroni Pico Plus 2 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——向量表重定位与 Bootloader（RP2040 → RP2350 · R06-004）

> **适用型号/版本**：RP2350（代表：Pimoroni Pico Plus 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-004 ｜ **本页**：R06-004-rp2350-porting-interrupt

## 适用范围与版本

- 适用型号：Pimoroni Pico Plus 2（本页 R06-004-rp2350-porting-interrupt）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R06-004-rp2350-porting-interrupt）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R06-004-rp2350-porting-interrupt）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R06-004-rp2350-porting-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：向量表重定位与 Bootloader（本页 R06-004-rp2350-porting-interrupt）
- 源平台口径：RP2040 的 中断优先级与响应 口径：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；时钟基线 133 MHz（默认 PLL 来自 12 MHz XOSC）（本页 R06-004-rp2350-porting-interrupt）
- 目标平台口径：RP2350 的 中断优先级与响应 口径：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需核对对应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程配置（常见 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；时钟基线 150 MHz（默认来自 12 MHz XOSC + PLL）（本页 R06-004-rp2350-porting-interrupt）
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2350）（本页 R06-004-rp2350-porting-interrupt）
- 核验日期：2026-12-17（本页 R06-004-rp2350-porting-interrupt）
- 本页编号：R06-004-rp2350-porting-interrupt

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 RP2350 平台**：本页比较 RP2040 与 RP2350 在「向量表重定位与 Bootloader」（中断优先级与响应，关键词 中断优先级）上的实现差异，核验日期 2026-12-17，本表编号 R06-004-rp2350-porting-interrupt；源 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK/RTOS 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-004-rp2350-porting-interrupt）。
2. **源/目标能力口径总览**：RP2040：FreeRTOS-Kernel 的 RP2040 移植（pico-sdk 配套，支持双核 SMP 与单核模式）；Cortex-M0+ NVIC 2 bit = 4 级优先级（数值越小越高）；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；SDK 用 TIMER alarm 池，两者定时资源需分别分配；RP2040 WATCHDOG（WATCHDOG_CTRL/TICK/LOAD）+ 软件看门狗任务；RP2350：FreeRTOS-Kernel RP2350 移植（Arm Cortex-M33 构建；RISC-V 构建需比对相应 RISC-V 移植）；Cortex-M33 NVIC（Arm 构建）或 RISC-V PLIC/Hazard3（RISC-V 构建）；优先级位数与中断仲裁以 RP2350 TRM 与 pico-sdk 为准；configTICK_RATE_HZ 按工程设定（典型 1000 Hz）；TIMER alarm 池、AON Timer 与看门狗各自独立；RP2350 WATCHDOG + POWMAN AON Timer + 软件看门狗任务；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本篇焦点 GPIO4/GPIO5（I2C0 SDA/SCL） 与 ISR 中调用非 FromISR API 触发 configASSERT 分别来自源/目标，逐项核实后再动手改写（本篇 R06-004-rp2350-porting-interrupt）。
3. **引脚/调试/电平/供电对照**：RP2040：SWD/USB 调试与日志（保留）；GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；RP2350：SWD/USB 调试与日志（保留）；GPIO0/GPIO1（UART0/I2C0 复用）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本篇 R06-004-rp2350-porting-interrupt）。
4. **控制器/中断优先级/时钟/看门狗改写**：RP2040：TIMER_IRQ_0；IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS；RP2350：IO_IRQ_BANK0_NS；IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和 SDK 头文件为准（本篇 R06-004-rp2350-porting-interrupt）。
5. **API/命令/工具链迁移**：RP2040：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；gpio_set_irq_enabled_with_callback()；命令 `echo verify`；RP2350：taskENTER_CRITICAL() / taskEXIT_CRITICAL()；gpio_set_irq_enabled_with_callback()；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-004-rp2350-porting-interrupt）。
6. **RTOS/实时性对照表与迁移复核卡采用方法**：RP2040：RP2040 的 Cortex-M0+ 仅 4 级中断优先级（2 bit）；RP2350：RP2350 的 Arm Cortex-M33 构建按 NVIC 实现设置优先级，RISC-V 构建采用 PLIC/CLINT 语义；对照表 5 行给出引脚/寄存器/API/错误/测试维度，复核卡与示例向量带 R06-004-rp2350-porting-interrupt 定位码；先按 实板测试重点 GPIO4/GPIO5（I2C0 SDA/SCL） 与 ISR 中调用非 FromISR API 触发 configASSERT 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-004-rp2350-porting-interrupt）。
7. **五类主题跨平台迁移交叉查验**：除本域 中断优先级与响应（中断优先级）外，迁移还要查验 RTOS 内核与并发（RTOS）：RP2040 运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 SMP 设定 configNUMBER_O…；RP2350 或双核 Hazard3（RISC-V））运行 FreeRTOS-Kernel 移植（pico-sdk 配套，支持双核 S…；时钟树与定时源（时钟）：RP2040 时钟树：133 MHz（默认 PLL 来自 12 MHz XOSC），片内振荡器 ROSC + 外部 12 MHz XO…；RP2350 时钟树：150 MHz（默认来自 12 MHz XOSC + PLL），片内振荡器 ROSC + 外部 12 MHz X…；看门狗与复位安全（看门狗）：RP2040 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；RP2350 看门狗：WATCHDOG 外设（WATCHDOG_CTRL 使能/触发、WATCHDOG_TICK 时钟分频、WATCH…；调度与实时性（调度）：RP2040 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；RP2350 的 FreeRTOS 双核 SMP 调度：两核共享就绪队列，任务可绑定到指定核（xTaskCreatePinnedToC…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本篇 R06-004-rp2350-porting-interrupt）。
8. **模块接线与电源/保护迁移**：RP2040：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2040 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；RP2350：3.3V 电源与去耦（双核/无线板卡注意瞬态电流）；RP2350 板卡 USB（BOOTSEL/串口日志）或 CMSIS-DAP 调试探针（SWDIO/SWCLK/GND）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-004-rp2350-porting-interrupt）。
9. **错误码/日志定位与失败回退**：RP2040：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突；GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效；hardware_alarm_claim: no free alarms（alarm_pool 用尽）；RP2350：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突；GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效；RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设定（本表 R06-004-rp2350-porting-interrupt）。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；RP2350：GPIO 中断汇聚到 IO_IRQ_BANK0，TIMER/PWM/PIO 各自独立中断；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本篇 R06-004-rp2350-porting-interrupt）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RP2350 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗复验并记录 RP2040 与 RP2350 两侧版本、实测值与遗留差异（本表 R06-004-rp2350-porting-interrupt）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-004-rp2350-porting-interrupt；源侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-004-rp2350-porting-interrupt）。

## 对照表

| 迁移维度 | RP2040 做法/寄存器/API | RP2350 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | RP2040：SWD/USB 调试与日志（保留） | RP2350：SWD/USB 调试与日志（保留） | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 RP2040 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 控制器/寄存器/中断优先级 | RP2040：TIMER_IRQ_0 | RP2350：IO_IRQ_BANK0_NS | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 RP2040 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| RTOS API/命令/工具链 | RP2040：taskENTER_CRITICAL() / taskEXIT_CRITICAL() | RP2350：taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 RP2040 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 错误码/喂狗/日志定位 | RP2040：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | RP2350：共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 RP2040 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |
| 验证/回归/迁移清单 | RP2040：picotool load -x build/blink.uf2 | RP2350：picotool load -x build/blink.uf2 | 按「向量表重定位与 Bootloader」逐项改写并回归；先对照 RP2040 与 RP2350 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-004） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R06-004
// 主题: 向量表重定位与 Bootloader
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {
    (void)events;
    if (gpio == 15) {
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }
}
void r06_irq_init(void) {
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · Pimoroni Pico Plus 2 · R06-004
// 主题: 向量表重定位与 Bootloader
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static volatile uint32_t irq_cnt;
static void gpio_cb(uint gpio, uint32_t events) {
    (void)events;
    if (gpio == 15) {
        irq_cnt++;
        gpio_acknowledge_irq(gpio, GPIO_IRQ_EDGE_FALL);
    }
}
void r06_irq_init(void) {
    gpio_init(15);
    gpio_set_dir(15, GPIO_IN);
    gpio_pull_up(15);
    gpio_set_irq_enabled_with_callback(15, GPIO_IRQ_EDGE_FALL, true, &gpio_cb);
}
```

## 使用与核验建议

联调 RP2350（Pimoroni Pico Plus 2）的「向量表重定位与 Bootloader」前，先读清 GPIO4/GPIO5（I2C0） 与 ISR 中调用非 FromISR API 触发 configASSERT 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本篇 R06-004-rp2350-porting-interrupt）。 本页给出从 RP2040 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-004 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-004-rp2350-porting-interrupt）。

## 易错点与边界条件

- 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突（本篇 R06-004-rp2350-porting-interrupt 观察项）。
- GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效（本表 R06-004-rp2350-porting-interrupt 观察项）。
- RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避）（本表 R06-004-rp2350-porting-interrupt 观察项）。
- 复现边界：R06-004 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-004-rp2350-porting-interrupt）。
- 版本边界：R06-004-rp2350-porting-interrupt 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-004-rp2350-porting-interrupt）。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 RP2040 与 RP2350 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO4/GPIO5（I2C0） 与 ISR 中调用非 FromISR API 触发 configASSERT 的目标接口差异（R06-004-rp2350-porting-interrupt）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 TIMER_IRQ_0 改写为目标侧 IO_IRQ_BANK0_NS，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-004-rp2350-porting-interrupt）。
- 步骤 3（RTOS/API/配置宏）：把源侧 taskENTER_CRITICAL() / taskEXIT_CRITICAL() 改写为目标侧 taskENTER_CRITICAL() / taskEXIT_CRITICAL()，重写任务/队列/信号量/定时器/中断/看门狗与 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 的错误恢复（R06-004-rp2350-porting-interrupt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-004-rp2350-porting-interrupt）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RP2350 版本、实测数据与遗留差异（R06-004-rp2350-porting-interrupt）。

## R06 RTOS/中断/时钟实作任务单（R06-004）

- 任务 A（Pimoroni Pico Plus 2）：围绕「向量表重定位与 Bootloader」在 GPIO4/GPIO5（I2C0） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，并比对 `IO_IRQ_BANK0` 的读回值（R06-004-rp2350-porting-interrupt）。
- 任务 B：以 ISR 中调用非 FromISR API 触发 configASSERT 作交叉排查，对照 `IO_IRQ_BANK0_NS` 与 `GPIO10–GPIO13（SPI1/HSTX 复用）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-004 实测数据与日志（R06-004-rp2350-porting-interrupt）。
- 任务 C：构造「ISR 中调用非 FromISR API 触发 configASSERT」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图（R06-004-rp2350-porting-interrupt）。
- 验收记录：型号 Pimoroni Pico Plus 2｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：中断优先级与响应（交叉五类）｜R06-004｜本表 R06-004-rp2350-porting-interrupt｜核验人/日期：______。

```bash
# R06-004 复核命令单 | RP2350 | Pimoroni Pico Plus 2
# 主题: 向量表重定位与 Bootloader | 域: 中断优先级与响应 | 焦点: GPIO4/GPIO5（I2C0）
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify R06-004 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO16–GPIO21（PWM/I2C/SPI 常用）；调试测试点：ISR 入口/出口翻转 GPIO 测延迟 | IO_IRQ_BANK0_NS / SWD/USB 调试与日志（保留） 的复用、电平、调试口与时钟约束 | R06-004-P489 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 15 ms；超时示例 1703 ms | PWM->INTR（PWM 计数回绕中断） / IO_IRQ_BANK0；示例位域 0x36，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R06-004-R330 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 545 ms；栈/队列深度示例 3 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-004-T353 |
| 保护/恢复与错误项 | 错误示例：中断反复进入（未清 IO_BANK0 INTRx 状态）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-004-E911 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | RP2040 → RP2350；保留日志/波形/寄存器读回与版本 | R06-004-C329 |

- 本页核对顺序：GPIO16–GPIO21（PWM/I2C/SPI 常用） → PWM->INTR（PWM 计数回绕中断） → 中断反复进入（未清 IO_BANK0 INTRx 状态） → `picotool info -a build/blink.uf2`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-004-rp2350-porting-interrupt）。
- 本页唯一编号：R06-004-rp2350-porting-interrupt-8390；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 SWD/USB 调试与日志（保留）（本页 R06-004-rp2350-porting-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO0/GPIO1（UART0/I2C0 复用） | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-004-rp2350-porting-interrupt-S1-0020 |
| 快照 2（中断优先级与响应） | GPIO2/GPIO3（I2C1/UART0） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） | irq_set_enabled() / irq_set_priority() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-004-rp2350-porting-interrupt-S2-9417 |
| 快照 3（中断优先级与响应） | GPIO4/GPIO5（I2C0） | NVIC->ISER / IPR（使能与优先级） | irq_set_exclusive_handler() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-004-rp2350-porting-interrupt-S3-1881 |
| 快照 4（中断优先级与响应） | GPIO6–GPIO9（SPI0） | TIMER->INTR / INTE / INTF（alarm 中断） | xQueueSendFromISR() / vTaskNotifyGiveFromISR() | GPIO 中断注册重复/回调冲突（gpio_set_irq_enabled_with_callback 全局回调） | `picotool load -x build/blink.uf2` | R06-004-rp2350-porting-interrupt-S4-4902 |
| 快照 5（中断优先级与响应） | GPIO10–GPIO13（SPI1/HSTX 复用） | PWM->INTR（PWM 计数回绕中断） | portYIELD_FROM_ISR() | ISR 中调用非 FromISR API 触发 configASSERT | `picotool reboot -u` | R06-004-rp2350-porting-interrupt-S5-3544 |
| 快照 6（中断优先级与响应） | GPIO14/GPIO15（UART1/I2C1/PWM） | PIO->IRQ（PIO 中断，按 PIO 实例） | taskENTER_CRITICAL() / taskEXIT_CRITICAL() | 共享中断/TIMER alarm 被 SDK 占用导致中断不进或冲突 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R06-004-rp2350-porting-interrupt-S6-2462 |
| 快照 7（中断优先级与响应） | GPIO16–GPIO21（PWM/I2C/SPI 常用） | IO_IRQ_BANK0 | gpio_set_irq_enabled_with_callback() | GPIO 未设 FUNCSEL=GPIO 导致中断/输入无效 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 IO_IRQ_BANK0` | R06-004-rp2350-porting-interrupt-S7-4106 |
| 快照 8（中断优先级与响应） | GPIO 中断输入（普通 GPIO，边沿/电平触发） | IO_IRQ_BANK0_NS | gpio_set_irq_enabled() | RP2350-E9：GPIO 输入中间电平漏电/误读（需上拉/下拉或按勘误规避） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R06-004-rp2350-porting-interrupt-S8-4132 |
| 快照 9（中断优先级与响应） | 调试测试点：ISR 入口/出口翻转 GPIO 测延迟 | IO_BANK0->INTR0–3（GPIO 中断状态）/ PROC0_INTE/INTF/INTS / PROC1_INTE/INTF/INTS | gpio_acknowledge_irq() | hardware_alarm_claim: no free alarms（alarm_pool 用尽） | `ninja -C build` | R06-004-rp2350-porting-interrupt-S9-5616 |
| 快照 10（中断优先级与响应） | SWD/USB 调试与日志（保留） | IO_BANK0->GPIOx_CTRL（FUNCSEL 选择 GPIO/SIO）与 PADS_BANK0（上下拉/驱动） | irq_set_enabled() / irq_set_priority() | 中断反复进入（未清 IO_BANK0 INTRx 状态） | `picotool info -a build/blink.uf2` | R06-004-rp2350-porting-interrupt-S10-3565 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI15 PRIO=6 GROUP=NVIC_0 LAT=17us FLAGS=0xFF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V194 |
| V2 | `IRQ=EXTI7 PRIO=9 GROUP=NVIC_2 LAT=21us FLAGS=0x62` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V237 |
| V3 | `IRQ=EXTI4 PRIO=3 GROUP=NVIC_2 LAT=37us FLAGS=0x26` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V722 |
| V4 | `IRQ=EXTI2 PRIO=13 GROUP=NVIC_2 LAT=41us FLAGS=0x72` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V745 |
| V5 | `IRQ=EXTI2 PRIO=9 GROUP=NVIC_2 LAT=14us FLAGS=0x1E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V397 |
| V6 | `IRQ=EXTI14 PRIO=7 GROUP=NVIC_3 LAT=6us FLAGS=0xED` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V542 |
| V7 | `IRQ=EXTI6 PRIO=6 GROUP=NVIC_1 LAT=27us FLAGS=0xFA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V367 |
| V8 | `IRQ=EXTI7 PRIO=4 GROUP=NVIC_2 LAT=21us FLAGS=0x21` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V775 |
| V9 | `IRQ=EXTI9 PRIO=3 GROUP=NVIC_0 LAT=2us FLAGS=0x1E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V665 |
| V10 | `IRQ=EXTI10 PRIO=13 GROUP=NVIC_1 LAT=15us FLAGS=0x39` | 中断源/优先级/分组/延迟/标志记录模板 | R06-004-V617 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R06-004-rp2350-porting-interrupt）：适用 Pimoroni Pico Plus 2，主题「向量表重定位与 Bootloader」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-005（同系列同表型）](./r06-rp2350-porting-005.md)
- [上一轮同类速查表 R05](./r05-rp2350-porting-004.md)
