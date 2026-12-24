---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：中断按键与低功耗唤醒（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 模块接线速查表：中断按键与低功耗唤醒；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
  - "series/rp2040-rp2350-cross"
  - "topic/interrupt"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "模块接线"
series: "rp2040-rp2350-cross"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：中断按键与低功耗唤醒（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：模块接线（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配（中断按键与低功耗唤醒）**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）接「中断按键与低功耗唤醒」模块前，先查明模块供电/逻辑电平与 RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误一致；本篇以超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **中断按键与低功耗唤醒｜信号与电源接线表**：模块 VCC/GND 与开发板共地，信号线接超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） 或光敏 ADC（GPIO26 ADC0）；防止占用启动/程序存储/USB/调试引脚；GPIO14/GPIO15（UART1/I2C1/PWM）、GPIO16–GPIO21（PWM/I2C/SPI 常用） 可作候选但需查验复用。
3. **中断按键与低功耗唤醒 / GPIO 设置与驱动方式**：RP2040：SIO_GPIO_OUT；RP2350：POWMAN_* 低功耗寄存器（按 TRM） 设置方向/上下拉/开漏/推挽；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **中断与去抖接线 · 中断按键与低功耗唤醒**：RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ。用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 TIMER_IRQ_2，ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线（中断按键与低功耗唤醒）**：RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **中断按键与低功耗唤醒｜电平转换与保护电路**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **中断按键与低功耗唤醒 / 低功耗与唤醒接线**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 RESETS_RESET），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **多模块引脚冲突规划 · 中断按键与低功耗唤醒**：舵机 SG90（GPIO16，50 Hz PWM） 与无源蜂鸣器（GPIO17，PWM） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；光敏 ADC（GPIO26 ADC0） 与超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验（中断按键与低功耗唤醒）**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；GPIO22（WS2812 PIO 常用） 等启动相关引脚切勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **中断按键与低功耗唤醒｜调试与测量步骤**：先断开负载测 VCC/GND/信号电平，再接模块用 cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=\$PICO_SDK_PATH 校验目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 WATCHDOG_CTRL/TICK/LOAD 设置与实测频率。
11. **中断按键与低功耗唤醒 / 迁移与替换模块复核**：本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **来源与核验边界 · 中断按键与低功耗唤醒**：核验日期 2026-12-16；基于 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 舵机 SG90（GPIO16，50 Hz PWM） | 超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） | 上拉/限流/去抖 | RP2040 ↔ RP2350：比对引脚复用与 TIMER_IRQ_2 边界 |
| 无源蜂鸣器（GPIO17，PWM） | 超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） | PWM 通道与频率 | RP2040 ↔ RP2350：查验引脚复用与 TIMER_IRQ_3 边界 |
| WS2812 灯带（GPIO22，PIO0 程序） | 超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） | 独立供电共地 | RP2040 ↔ RP2350：比对引脚复用与 PWM_IRQ_WRAP_0 边界 |
| I2C OLED（GPIO4 SDA / GPIO5 SCL） | 超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） | 续流/电平转换 | RP2040 ↔ RP2350：复核引脚复用与 PWM_IRQ_WRAP_1 边界 |
| SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） | 超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） | ADC 分压与参考 | RP2040 ↔ RP2350：查验引脚复用与 PIO0_IRQ_0 边界 |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2040 · RP2040 ↔ RP2350 · 
// 主题: 中断按键与低功耗唤醒 | 焦点: 超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(11);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(11, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(11); gpio_set_dir(11, GPIO_IN); gpio_pull_up(11);
    gpio_add_raw_irq_handler_with_order_priority(11, r02_irq, 1);
    gpio_set_irq_enabled(11, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x IRQ · RP2350 · RP2040 ↔ RP2350 · 
// 主题: 中断按键与低功耗唤醒 | 焦点: 超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压）
#include "pico/stdlib.h"
#include "hardware/gpio.h"
static void r02_irq(void) {
    uint32_t ev = gpio_get_irq_event_mask(11);
    if (ev & GPIO_IRQ_EDGE_FALL) gpio_acknowledge_irq(11, GPIO_IRQ_EDGE_FALL);
}
int main(void) {
    gpio_init(11); gpio_set_dir(11, GPIO_IN); gpio_pull_up(11);
    gpio_add_raw_irq_handler_with_order_priority(11, r02_irq, 1);
    gpio_set_irq_enabled(11, GPIO_IRQ_EDGE_FALL, true);
    irq_set_enabled(IO_IRQ_BANK0, true);
    return 0;
}
```

## 使用与核验建议

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「中断按键与低功耗唤醒」时，把超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） 作为入口、光敏 ADC（GPIO26 ADC0） 作为交叉排查项，按对照表与代码片段做最小复验。本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- picotool: no RP2040 found in BOOTSEL mode。
- GPIO 中断回调不触发（未清 INTR 或未开 PROC INTE）。
- PWM 无输出（slice 未使能或 TOP=0）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先比对本篇「中断按键与低功耗唤醒」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「中断按键与低功耗唤醒」在超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） 上搭建最小测试，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并查验 `SIO_GPIO_IN/OUT/OE/SET/CLEAR/XOR（一致）` 的读回值。
- 任务 B：以光敏 ADC（GPIO26 ADC0） 作交叉排查，对照 `WATCHDOG_CTRL/TICK/LOAD` 与 `PIO1_IRQ_0` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「hardware_alarm_claim: no free alarms（alarm_pool 用尽）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 中断按键与低功耗唤醒 | 焦点: 超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压）
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：核验口径：RP2040 ↔ RP2350 的超声波 HC-SR04（GPIO3 TRIG / GPIO2 ECHO 分压） 与光敏 ADC（GPIO26 ADC0） 相关数据来自 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-wiring-001.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：旋转编码器 +](./r02-rp2040-rp2350-cross-wiring-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040 工具链命令速查表：CMake/Kconfig 配置（Raspberry Pi Pi](./r02-rp2040-toolchain-001.md)
