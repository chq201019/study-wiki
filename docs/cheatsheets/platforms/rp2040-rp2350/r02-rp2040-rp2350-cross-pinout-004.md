---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：GPIO FUNCSEL 复用与调试引脚（RP2040 ↔ RP2350）"
description: "RP2040 ↔ RP2350 引脚映射速查表：GPIO FUNCSEL 复用与调试引脚；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/引脚映射"
  - "series/rp2040-rp2350-cross"
  - "topic/pwm"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "引脚映射"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：GPIO FUNCSEL 复用与调试引脚（RP2040 ↔ RP2350）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 表型/平台组：引脚映射（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **GPIO FUNCSEL 复用与调试引脚｜适用封装与引脚总览**：RP2040 ↔ RP2350 适用 RP2040 ↔ RP2350；双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）；RP2040：GPIO0–GPIO29（30 个数字 GPIO，其中 GPIO26–29 可作 ADC0–ADC3；Pico 排针引出 GPIO0–22、26–28）；RP2350：RP2350A 30 GPIO（GPIO0–29）；RP2350B 48 GPIO（GPIO0–47）；ADC 0–7（部分封装）；GPIO 控制采用 IO_BANK0/PADS_BANK0/SIO 结构并扩展 PADS 与中断寄存器。本篇聚焦「GPIO FUNCSEL 复用与调试引脚」，先校验封装与板级丝印，再按本页文档版本的 Pin Definitions 复核引脚号。
2. **GPIO FUNCSEL 复用与调试引脚 / 复用与方向设置机制**：RP2040：IO_BANK0_GPIOx_INTR0/1/2/3；RP2350：IO_BANK0_GPIOx_CTRL（FUNCSEL 扩展）、RP2040：PADS_BANK0_GPIOx（IE/OD/DRIVE/PUE/PDE/SCHMITT）；RP2350：IO_BANK0_GPIOx_INTR0–3 决定引脚方向与复用；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用。本篇焦点资源为 GPIO10–GPIO13（SPI1/HSTX 复用），需与 GPIO16–GPIO21（PWM/I2C/SPI 常用） 一并比对是否共享同一端口/定时器/中断组。
3. **中断/定时器/PWM 引脚 · GPIO FUNCSEL 复用与调试引脚**：RP2040：Cortex-M0+ NVIC：32 个中断向量，4 级优先级（2 bit）；GPIO 0–29 各有 4 种中断（LEVEL_LOW/HIGH/EDGE_LOW/HIGH）经 IO_BANK0 INTR0–3 汇聚到 PROC0/PROC1 INTE/INTF；另有 TIMER_IRQ_0–3、PWM_IRQ_WRAP、PIO0_IRQ_0/1 等；RP2350：Cortex-M33 NVIC（RISC-V 模式运用 PLIC/CLINT）：每 GPIO 4 种中断，经 IO_BANK0 INTR0–3 汇聚；新增 SECCFG/TrustZone 中断归属；TIMER_IRQ_0–3、PWM_IRQ_WRAP_0/1、PIO0–2 IRQ；定时器资源：RP2040：hardware_timer（TIMER，64-bit 微秒计数器，4 个 alarm，可触发 IRQ 0–3）；PIO/Watchdog 也可产生定时；无通用 TIMx 外设；RP2350：hardware_timer（64-bit 微秒计数器，4 个 alarm）；另有 AON Timer（POWMAN 域）与 Watchdog；PIO 可作额外精确计时；PWM 资源：RP2040：PWM：8 个 slice（slice0–7），每 slice 2 个通道（A/B，共 16 通道）；16-bit 计数器与 compare，时钟来自 clk_sys（默认 125 MHz）经 8-bit 分频（CSR）与 8.4 小数 wrap/level 扩展；RP2350：PWM：12 个 slice（slice0–11），每 slice 2 通道（A/B，共 24 通道）；16-bit 计数，时钟来自 clk_sys，支持分数分频与 wrap；提供 12 个独立 slice 资源。常用向量/通道参考 PIO1_IRQ_0、PIO1_IRQ_1，输出引脚以复用表与板级图为准。
4. **电源、复位与启动边界（GPIO FUNCSEL 复用与调试引脚）**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；重点引脚（含复位/启动相关）GPIO22（WS2812 PIO 常用）、GPIO23–GPIO25（PWM/普通 IO）；上电默认电平、strapping/BOOT 与外部上下拉冲突是「GPIO FUNCSEL 复用与调试引脚」的首要排查项。
5. **GPIO FUNCSEL 复用与调试引脚｜GPIO 电气与驱动能力**：写代码前先锁定 GPIO10–GPIO13（SPI1/HSTX 复用） 的输入阈值/输出电流/上下拉设置；RP2040：RP2040 GPIO 控制分三层：IO_BANK0（功能选择 FUNCSEL，0=SIO、1=SPI、2=UART、3=I2C、4=PWM，其余值按 TRM 表）、PADS_BANK0（上下拉/驱动/施密特）、SIO（单周期读写 GPIO 0–31）；GPIO28/29 可用于 ADC 或普通 IO，Pico 上 GPIO25 为板载 LED；RP2350：RP2350 GPIO 运用 IO_BANK0/PADS_BANK0/SIO 结构，FUNCSEL 增加 HSTX、CORESIGHT 等；RP2350-E9 勘误影响输入引脚在中间电平时漏电/读值，需启用内部上拉/下拉或外部确定电平并升级芯片步进/按勘误规避；GPIO 0–47 在 RP2350B 上可用；开漏/推挽与外部上拉电阻需按数据手册电气表计算，防止直接驱动大电流负载。
6. **GPIO FUNCSEL 复用与调试引脚 / 调试、烧录与启动复用**：调试/烧录接口条件见 picotool info -a build/blink.uf2；GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） 等调试/启动复用引脚在下载或调试期间切勿外接强拉；烧录前查明 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 的目标设定。
7. **焦点引脚/资源细查 · GPIO FUNCSEL 复用与调试引脚**：GPIO10–GPIO13（SPI1/HSTX 复用） —— 对照本篇版本手册比对其复用编号、上下拉、封装引脚号与可路由的外设；与 GPIO16–GPIO21（PWM/I2C/SPI 常用） 组合运用时，排查是否落在同一中断线/定时器通道或端口组，必要时重排引脚。
8. **典型模块引脚选择（GPIO FUNCSEL 复用与调试引脚）**：WS2812 灯带（GPIO22，PIO0 程序）、HSTX 数字视频输出（GPIO12–19 复用，按板级）、I2C OLED（GPIO4 SDA / GPIO5 SCL） 优先选用普通 GPIO/带 PWM/ADC/中断的引脚；避开启动、非易失存储/PSRAM占用的引脚、USB 与调试引脚，并按 RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误设计电平与限流。
9. **GPIO FUNCSEL 复用与调试引脚｜低功耗与定时引脚约束**：RP2040：Sleep（WFI/WFE）、Dormant（关闭大部分时钟/电源域，仅保留 IO 唤醒、ROSC 与 watchdog）、SLEEP_EN 设定；pico-sdk sleep_run_from_xosc / sleep_goto_dormant_until_pin；RP2350：Sleep（WFI/WFE）、Dormant、Power-down（POWMAN 管理多电源域、AON timer 唤醒、引脚唤醒）；支持内核电压调节与 EDP/低功耗调试；pico-sdk powman API；低功耗唤醒引脚需来自 POWMAN_* 控制/状态寄存器（按 TRM） 相应的可唤醒域；休眠前保存方向/电平，唤醒后先恢复时钟与外设再继续业务。
10. **GPIO FUNCSEL 复用与调试引脚 / 封装/板卡/版本差异**：同系列不同封装或板卡（RP2040-Zero ↔ RP2350-Zero、Pico W ↔ Pico 2 W）可用 GPIO 与排针引出不同；本篇文档版本与板级原理图需交叉比对，丝印编号不等于芯片物理引脚号。
11. **迁移与原理图复用查验 · GPIO FUNCSEL 复用与调试引脚**：本篇为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移时按「引脚功能—复用编号—电平—上下拉—启动状态」五列建表，逐项查验后再改原理图与初始化代码。
12. **核验与来源（GPIO FUNCSEL 复用与调试引脚）**：核验日期 2026-12-16；依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；未在官方文档核到的引脚/电气参数不得用于量产签核，实板测量仅作为本板测试依据。

## 对照表

| 功能/场景 | 引脚/资源（本篇焦点组合） | 复用/电平与约束 | 复核/易错提示 |
| --- | --- | --- | --- |
| 输入/中断（GPIO FUNCSEL 复用与调试引脚） | GPIO14/GPIO15（UART1/I2C1/PWM） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本篇 Pin Definitions 复核复用/电平；PIO1_IRQ_0（RP2040 ↔ RP2350） |
| PWM/定时器输出（GPIO FUNCSEL 复用与调试引脚） | GPIO16–GPIO21（PWM/I2C/SPI 常用） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本篇 Pin Definitions 复核复用/电平；GPIO23–GPIO25（PWM/普通 IO）（RP2040 ↔ RP2350） |
| 复用通信（GPIO FUNCSEL 复用与调试引脚） | GPIO22（WS2812 PIO 常用） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本篇 Pin Definitions 比对复用/电平；IO_IRQ_BANK0（RP2040 ↔ RP2350） |
| 电源/复位（GPIO FUNCSEL 复用与调试引脚） | GPIO23–GPIO25（PWM/普通 IO） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本表 Pin Definitions 查验复用/电平；GPIO30–GPIO47（仅 RP2350B 封装可用）（RP2040 ↔ RP2350） |
| 模拟/调试或扩展（GPIO FUNCSEL 复用与调试引脚） | GPIO26–GPIO29（ADC0–ADC3，含 E9 勘误注意） | 焦点 GPIO10–GPIO13（SPI1/HSTX 复用） | 按本表 Pin Definitions 查验复用/电平；TIMER_IRQ_0（RP2040 ↔ RP2350） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 ↔ RP2350 · 
// 主题: GPIO FUNCSEL 复用与调试引脚 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用） | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(11, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(11);
    pwm_set_wrap(slice, 34999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(11), 1500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2040 ↔ RP2350 · 
// 主题: GPIO FUNCSEL 复用与调试引脚 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用） | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/pwm.h"
int main(void) {
    gpio_set_function(11, GPIO_FUNC_PWM);
    uint slice = pwm_gpio_to_slice_num(11);
    pwm_set_wrap(slice, 34999);
    pwm_set_chan_level(slice, pwm_gpio_to_channel(11), 1500);
    pwm_set_enabled(slice, true);
    return 0;
}
```

## 使用与核验建议

本篇面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「GPIO FUNCSEL 复用与调试引脚」场景，先锁定焦点资源 GPIO10–GPIO13（SPI1/HSTX 复用） 与 GPIO16–GPIO21（PWM/I2C/SPI 常用），再用下方对照表规划引脚/寄存器/命令。本表为跨平台对照，涉及 RP2040 与 RP2350 两侧；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- panic: ...（assert/内存越界）。
- OpenOCD: Error: Failed to connect to target（SWD 接线/BOOTSEL 模式）。
- picotool: no RP2040 found in BOOTSEL mode。
- 边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「GPIO FUNCSEL 复用与调试引脚」结果，超出本页手册范围的操作不得作为量产参照。
- 版本边界：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350 两侧；迁移前先复核本篇「GPIO FUNCSEL 复用与调试引脚」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（RP2040 ↔ RP2350）：围绕「GPIO FUNCSEL 复用与调试引脚」在 GPIO10–GPIO13（SPI1/HSTX 复用） 上搭建最小复验，记录 `picotool info -a build/blink.uf2` 的输出，并查验 `RP2040：IO_BANK0_GPIOx_CTRL（FUNCSEL/OUTOVER/INOVER）` 的读回值。
- 任务 B：以 GPIO16–GPIO21（PWM/I2C/SPI 常用） 作交叉排查，对照 `TIMER_INTE` 与 `TIMER_IRQ_1` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「进入 BOOTSEL 失败（Flash 启动代码损坏）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: GPIO FUNCSEL 复用与调试引脚 | 焦点: GPIO10–GPIO13（SPI1/HSTX 复用）
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：口径：适用 RP2040 ↔ RP2350，主题「GPIO FUNCSEL 复用与调试引脚」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rp2040-rp2350-cross-pinout-005.md)

---

**上一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：定时器通道与](./r02-rp2040-rp2350-cross-pinout-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RP2040/RP2350 跨代｜RP2040 ↔ RP2350 引脚映射速查表：低功耗唤醒引脚](./r02-rp2040-rp2350-cross-pinout-005.md)
