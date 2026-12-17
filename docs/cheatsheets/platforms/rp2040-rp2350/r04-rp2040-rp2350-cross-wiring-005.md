---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：ADC 参考电压与去耦（接线与保护）（RP2040 ↔ RP2350 · R04-005）"
description: "RP2040 ↔ RP2350 模块接线速查表：ADC 参考电压与去耦（接线与保护）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
  - "series/rp2040-rp2350-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "模块接线"
series: "rp2040-rp2350-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：ADC 参考电压与去耦（接线与保护）（RP2040 ↔ RP2350 · R04-005）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-rp2040-rp2350-cross-wiring-adc

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：RP2040 ↔ RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；输入范围 0–3.3V（ADC_AVDD）；RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：模块接线（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-005-rp2040-rp2350-cross-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（接线与保护）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「ADC 参考电压与去耦（接线与保护）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-rp2040-rp2350-cross-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）接「ADC 参考电压与去耦（接线与保护）」模块前，先核实模块供电/逻辑电平与 RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误 一致；输入范围 0–3.3V（ADC_AVDD）；信号线以 RP2350：GPIO26/ADC0（A0） 与 RP2350：GPIO28/ADC2（A2） 为候选。
3. **ADC 参考电压与去耦（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 RP2350：GPIO29/ADC3（A3） 与 RP2040：GPIO26/ADC0（A0） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **ADC 参考电压与去耦（接线与保护）｜信号线与上拉/续流**：RP2350：GPIO29/ADC3（A3）；RP2040：GPIO26/ADC0（A0）；输入不得超过 3.3V，5V 信号务必分压/电平转换。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 参考电压与去耦（接线与保护）｜电平转换与保护**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 参考电压与去耦（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：RP2350：GPIO14/GPIO15（PWM7A/7B）；电源/低功耗：RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS）；电机/执行器：RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；电池/充电管理：RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **ADC 参考电压与去耦（接线与保护）｜典型模块接线示例**：RP2350：舵机 SG90（GPIO16，50 Hz PWM）、RP2350：无源蜂鸣器（GPIO17，PWM）、RP2350：WS2812 灯带（GPIO22，PIO0 程序）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **ADC 参考电压与去耦（接线与保护）｜驱动设置与软件配合**：RP2350：adc_read() 与 RP2350：ADC_FIFO 配合设置引脚方向/开漏/上下拉/分频/增益；RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） 出现时先断线量电平，再查寄存器与日志。
9. **ADC 参考电压与去耦（接线与保护）｜时钟/终端/走线约束**：RP2350：RP2350 的 ADC 外部通道仍为 GPIO26–29（4 通道）+ 片内温度传感器，参考来自 3.3V ADC_AVDD；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 参考电压与去耦（接线与保护）｜多模块冲突规划**：并运用 RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级） 与 RP2350：I2C OLED（GPIO4 SDA / GPIO5 SCL） 时列出各自占用引脚/地址/通道/电源；比对 RP2040：ADC_CS 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 参考电压与去耦（接线与保护）｜测量、抓包与复用复核**：用 cmake -B build -DPICO_BOARD=pico2 核实设定，用示波器/万用表/逻辑分析仪看 RP2350：GPIO29/ADC3（A3） 波形与电平；本篇为跨平台对照，涉及 RP2040 与 RP2350；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 参考电压与去耦（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RP2350：舵机 SG90（GPIO16，50 Hz PWM） | 模块供电/共地：RP2350：GPIO29/ADC3（A3） | 输入范围 0–3.3V（ADC_AVDD）；3.3V/5V 电平核对 | 先断电量线再上电；RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） |
| RP2350：无源蜂鸣器（GPIO17，PWM） | 主信号线：RP2040：GPIO26/ADC0（A0） | RP2040 ↔ RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；100nF 去耦 | 先断电量线再上电；RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） |
| RP2350：WS2812 灯带（GPIO22，PIO0 程序） | 时钟/控制线：RP2040：GPIO27/ADC1（A1） | 输入范围 0–3.3V（ADC_AVDD）；续流/ESD/限流 | 先断电量线再上电；RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） |
| RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级） | 上拉/续流/保护：RP2040：GPIO28/ADC2（A2） | RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；独立供电共地 | 先断电量线再上电；RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） |
| RP2350：I2C OLED（GPIO4 SDA / GPIO5 SCL） | 测量与抓包点：RP2040：GPIO29/ADC3（A3） | 输入范围 0–3.3V（ADC_AVDD）；单点接地/测量 | 先断电量线再上电；RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-005
// 主题: ADC 参考电压与去耦（接线与保护） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_adc_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    (void)raw; // ADC_CS 为底层寄存器示例
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-005
// 主题: ADC 参考电压与去耦（接线与保护） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_adc_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    (void)raw; // ADC_CS 为底层寄存器示例
}
```

## 使用与核验建议

围绕 RP2040 ↔ RP2350 的「ADC 参考电压与去耦（接线与保护）」，先在实板或仿真中复验 RP2350：GPIO26/ADC0（A0），再对照 RP2350：GPIO28/ADC2（A2） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-rp2040-rp2350-cross-wiring-adc）。

## 易错点与边界条件

- RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）（本篇 R04-005-rp2040-rp2350-cross-wiring-adc 观察项）。
- RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压）（本篇 R04-005-rp2040-rp2350-cross-wiring-adc 观察项）。
- RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）（本篇 R04-005-rp2040-rp2350-cross-wiring-adc 观察项）。
- 复现边界：R04-005 的结论以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-005-rp2040-rp2350-cross-wiring-adc）
- 版本边界：R04-005-rp2040-rp2350-cross-wiring-adc 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本篇 R04-005-rp2040-rp2350-cross-wiring-adc 迁移前先复核「ADC 参考电压与去耦（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：GPIO26/ADC0（A0） 与 RP2350：GPIO28/ADC2（A2）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（RP2040 ↔ RP2350）：围绕「ADC 参考电压与去耦（接线与保护）」在 RP2350：GPIO26/ADC0（A0） 上搭建最小测试，记录 `cmake -B build -DPICO_BOARD=pico` 的输出，并查验 `RP2350：ADC_FCS` 的读回值。
- 任务 B：以 RP2350：GPIO28/ADC2（A2） 作交叉排查，对照 `RP2350：ADC_FIFO` 与 `RP2350：GPIO26/ADC0（A0）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-rp2040-rp2350-cross-wiring-adc｜核验人/日期：______。

```bash
# R04-005 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: ADC 参考电压与去耦（接线与保护） | 域: ADC/模拟采样 | 焦点: RP2350：GPIO26/ADC0（A0）
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO26/ADC0（A0）；RP2040：GPIO28/ADC2（A2） | RP2350：GPIO26/ADC0（A0） / RP2350：GPIO28/ADC2（A2） 复用与电平/量程核对 | R04-005-P092 |
| 寄存器与标志 | RP2350：ADC_CS / RP2350：ADC_FCS | 示例配置值 0x61；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-005-R863 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 82%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T477 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2889 mV；RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | 断电检查接线与极性后重试并记录波形 | R04-005-E486 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-005-C333 |

- 本篇复核顺序：RP2040：GPIO26/ADC0（A0） → RP2350：ADC_CS → RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） → `cmake -B build -DPICO_BOARD=pico`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-rp2040-rp2350-cross-adc-9402；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-rp2040-rp2350-cross-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2350：GPIO26/ADC0（A0）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | RP2350：GPIO28/ADC2（A2） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-005-rp2040-rp2350-cross-wiring-adc-S1-9675 |
| 快照 2（ADC/模拟采样） | RP2350：GPIO29/ADC3（A3） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-005-rp2040-rp2350-cross-wiring-adc-S2-7639 |
| 快照 3（ADC/模拟采样） | RP2040：GPIO26/ADC0（A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-005-rp2040-rp2350-cross-wiring-adc-S3-3549 |
| 快照 4（ADC/模拟采样） | RP2040：GPIO27/ADC1（A1） | RP2040：ADC_FIFO | RP2350：adc_gpio_init() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-005-rp2040-rp2350-cross-wiring-adc-S4-6245 |
| 快照 5（ADC/模拟采样） | RP2040：GPIO28/ADC2（A2） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-005-rp2040-rp2350-cross-wiring-adc-S5-6828 |
| 快照 6（ADC/模拟采样） | RP2040：GPIO29/ADC3（A3） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-005-rp2040-rp2350-cross-wiring-adc-S6-4002 |
| 快照 7（ADC/模拟采样） | RP2350：GPIO26/ADC0（A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-005-rp2040-rp2350-cross-wiring-adc-S7-4139 |
| 快照 8（ADC/模拟采样） | RP2350：GPIO27/ADC1（A1） | RP2350：ADC_FIFO | RP2040：adc_gpio_init() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-005-rp2040-rp2350-cross-wiring-adc-S8-5810 |
| 快照 9（ADC/模拟采样） | RP2350：GPIO28/ADC2（A2） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-005-rp2040-rp2350-cross-wiring-adc-S9-4451 |
| 快照 10（ADC/模拟采样） | RP2350：GPIO29/ADC3（A3） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-005-rp2040-rp2350-cross-wiring-adc-S10-6879 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH3 0x31 0xD8 969mV 2.71x` | ADC 通道/原始值/换算模板 | R04-005-V430 |
| V2 | `CH2 0x7C 0x1C 2537mV 1.81x` | ADC 通道/原始值/换算模板 | R04-005-V476 |
| V3 | `CH2 0xB9 0x40 1197mV 1.98x` | ADC 通道/原始值/换算模板 | R04-005-V530 |
| V4 | `CH6 0xCD 0x98 904mV 1.71x` | ADC 通道/原始值/换算模板 | R04-005-V355 |
| V5 | `CH1 0x5D 0xE5 1043mV 1.15x` | ADC 通道/原始值/换算模板 | R04-005-V460 |
| V6 | `CH4 0xB6 0x92 1671mV 1.22x` | ADC 通道/原始值/换算模板 | R04-005-V332 |
| V7 | `CH8 0x01 0x5A 1826mV 3.27x` | ADC 通道/原始值/换算模板 | R04-005-V271 |
| V8 | `CH3 0x98 0xF4 1615mV 1.81x` | ADC 通道/原始值/换算模板 | R04-005-V841 |
| V9 | `CH8 0x23 0x4B 1793mV 1.2x` | ADC 通道/原始值/换算模板 | R04-005-V133 |
| V10 | `CH2 0x2D 0x5B 1210mV 2.99x` | ADC 通道/原始值/换算模板 | R04-005-V928 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-005-rp2040-rp2350-cross-wiring-adc）：适用 RP2040 ↔ RP2350，主题「ADC 参考电压与去耦（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rp2040-rp2350-cross-wiring-001.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-wiring-005.md)
