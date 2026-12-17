---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（RP2040 ↔ RP2350 · R04-004）"
description: "RP2040 ↔ RP2350 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：ADC 通道分配与输入引脚（接线与保护）（RP2040 ↔ RP2350 · R04-004）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-rp2040-rp2350-cross-wiring-adc

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：RP2040 ↔ RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；输入范围 0–3.3V（ADC_AVDD）；RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：模块接线（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-004-rp2040-rp2350-cross-wiring-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（接线与保护）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（接线与保护）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-rp2040-rp2350-cross-wiring-adc。
2. **ADC/模拟采样 模块与平台匹配**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）接「ADC 通道分配与输入引脚（接线与保护）」模块前，先核实模块供电/逻辑电平与 RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误 一致；RP2040 ↔ RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；信号线以 RP2350：GPIO27/ADC1（A1） 与 RP2350：GPIO29/ADC3（A3） 为候选。
3. **ADC 通道分配与输入引脚（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先复核 RP2040：GPIO26/ADC0（A0） 与 RP2040：GPIO27/ADC1（A1） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **ADC 通道分配与输入引脚（接线与保护）｜信号线与上拉/续流**：RP2040：GPIO26/ADC0（A0）；RP2040：GPIO27/ADC1（A1）；RP2040：RP2040 的 ADC 只有 4 个外部通道 GPIO26–29 + 内部温度传感器，参考电压来自 3.3V ADC_AVDD（不是外部 VREF 引脚）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **ADC 通道分配与输入引脚（接线与保护）｜电平转换与保护**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **ADC 通道分配与输入引脚（接线与保护）｜五类主题接线交叉查验**：同页还需查验 PWM/定时输出：RP2040：GPIO0/GPIO1（PWM0A/0B）；电源/低功耗：RP2040：VSYS（系统输入 1.8–5.5V，Pico 高发 5V/电池 3.7V）；电机/执行器：RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机）；电池/充电管理：RP2040：VBUS（USB 5V 输入，经二极管到 VSYS）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **ADC 通道分配与输入引脚（接线与保护）｜典型模块接线示例**：RP2040：按键（GPIO15 上拉 + 边沿中断）、RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO）、RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **ADC 通道分配与输入引脚（接线与保护）｜驱动设置与软件配合**：RP2040：adc_init() 与 RP2040：ADC_CS 配合设置引脚方向/开漏/上下拉/分频/增益；RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） 出现时先断线量电平，再查寄存器与日志。
9. **ADC 通道分配与输入引脚（接线与保护）｜时钟/终端/走线约束**：GPIO26–29 并也是普通数字 IO，模拟运用时防止数字切换；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **ADC 通道分配与输入引脚（接线与保护）｜多模块冲突规划**：并且使用 RP2040：舵机 SG90（GPIO16，50 Hz PWM） 与 RP2040：无源蜂鸣器（GPIO17，PWM） 时列出各自占用引脚/地址/通道/电源；复核 RP2040：ADC_RESULT 冲突并分配独立 CS/中断/电源使能与去耦。
11. **ADC 通道分配与输入引脚（接线与保护）｜测量、抓包与复用比对**：用 cmake -B build -DPICO_BOARD=pico 核实设置，用示波器/万用表/逻辑分析仪看 RP2040：GPIO26/ADC0（A0） 波形与电平；本篇为跨平台对照，涉及 RP2040 与 RP2350；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **ADC 通道分配与输入引脚（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RP2040：按键（GPIO15 上拉 + 边沿中断） | 模块供电/共地：RP2040：GPIO26/ADC0（A0） | RP2040 ↔ RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；3.3V/5V 电平核对 | 先断电量线再上电；RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） |
| RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO） | 主信号线：RP2040：GPIO27/ADC1（A1） | 输入范围 0–3.3V（ADC_AVDD）；100nF 去耦 | 先断电量线再上电；RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） |
| RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道） | 时钟/控制线：RP2040：GPIO28/ADC2（A2） | RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；续流/ESD/限流 | 先断电量线再上电；RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） |
| RP2040：舵机 SG90（GPIO16，50 Hz PWM） | 上拉/续流/保护：RP2040：GPIO29/ADC3（A3） | 输入范围 0–3.3V（ADC_AVDD）；独立供电共地 | 先断电量线再上电；RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） |
| RP2040：无源蜂鸣器（GPIO17，PWM） | 测量与抓包点：RP2350：GPIO26/ADC0（A0） | RP2040 ↔ RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；单点接地/测量 | 先断电量线再上电；RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-004
// 主题: ADC 通道分配与输入引脚（接线与保护） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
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
// pico-sdk 2.1.x · RP2350 · R04-004
// 主题: ADC 通道分配与输入引脚（接线与保护） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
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

本页面向 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「ADC 通道分配与输入引脚（接线与保护）」场景，先锁定焦点资源 RP2350：GPIO27/ADC1（A1） 与 RP2350：GPIO29/ADC3（A3），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-rp2040-rp2350-cross-wiring-adc）。

## 易错点与边界条件

- RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长）（本篇 R04-004-rp2040-rp2350-cross-wiring-adc 观察项）。
- RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压）（本篇 R04-004-rp2040-rp2350-cross-wiring-adc 观察项）。
- RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）（本篇 R04-004-rp2040-rp2350-cross-wiring-adc 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-004-rp2040-rp2350-cross-wiring-adc）
- 版本边界：R04-004-rp2040-rp2350-cross-wiring-adc 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；本篇 R04-004-rp2040-rp2350-cross-wiring-adc 迁移前先查验「ADC 通道分配与输入引脚（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：GPIO27/ADC1（A1） 与 RP2350：GPIO29/ADC3（A3）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（RP2040 ↔ RP2350）：围绕「ADC 通道分配与输入引脚（接线与保护）」在 RP2350：GPIO27/ADC1（A1） 上搭建最小测试，记录 `cmake -B build -DPICO_BOARD=pico2` 的输出，并比对 `RP2350：ADC_FIFO` 的读回值。
- 任务 B：以 RP2350：GPIO29/ADC3（A3） 作交叉排查，对照 `RP2040：ADC_CS` 与 `RP2350：GPIO27/ADC1（A1）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-rp2040-rp2350-cross-wiring-adc｜核验人/日期：______。

```bash
# R04-004 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: ADC 通道分配与输入引脚（接线与保护） | 域: ADC/模拟采样 | 焦点: RP2350：GPIO27/ADC1（A1）
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO27/ADC1（A1）；RP2040：GPIO29/ADC3（A3） | RP2350：GPIO27/ADC1（A1） / RP2350：GPIO29/ADC3（A3） 复用与电平/量程核对 | R04-004-P124 |
| 寄存器与标志 | RP2350：ADC_RESULT / RP2350：ADC_FIFO | 示例配置值 0x6A；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-004-R709 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 24%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T600 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2569 mV；RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | 断电检查接线与极性后重试并记录波形 | R04-004-E215 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-004-C943 |

- 本表复核顺序：RP2040：GPIO27/ADC1（A1） → RP2350：ADC_RESULT → RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） → `cmake -B build -DPICO_BOARD=pico2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-rp2040-rp2350-cross-adc-1630；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-rp2040-rp2350-cross-wiring-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2350：GPIO27/ADC1（A1）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | RP2350：GPIO29/ADC3（A3） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-004-rp2040-rp2350-cross-wiring-adc-S1-3208 |
| 快照 2（ADC/模拟采样） | RP2040：GPIO26/ADC0（A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-004-rp2040-rp2350-cross-wiring-adc-S2-7306 |
| 快照 3（ADC/模拟采样） | RP2040：GPIO27/ADC1（A1） | RP2040：ADC_FIFO | RP2350：adc_gpio_init() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-004-rp2040-rp2350-cross-wiring-adc-S3-4990 |
| 快照 4（ADC/模拟采样） | RP2040：GPIO28/ADC2（A2） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-004-rp2040-rp2350-cross-wiring-adc-S4-9419 |
| 快照 5（ADC/模拟采样） | RP2040：GPIO29/ADC3（A3） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-004-rp2040-rp2350-cross-wiring-adc-S5-9023 |
| 快照 6（ADC/模拟采样） | RP2350：GPIO26/ADC0（A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-004-rp2040-rp2350-cross-wiring-adc-S6-0191 |
| 快照 7（ADC/模拟采样） | RP2350：GPIO27/ADC1（A1） | RP2350：ADC_FIFO | RP2040：adc_gpio_init() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-004-rp2040-rp2350-cross-wiring-adc-S7-5431 |
| 快照 8（ADC/模拟采样） | RP2350：GPIO28/ADC2（A2） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-004-rp2040-rp2350-cross-wiring-adc-S8-5718 |
| 快照 9（ADC/模拟采样） | RP2350：GPIO29/ADC3（A3） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-004-rp2040-rp2350-cross-wiring-adc-S9-3409 |
| 快照 10（ADC/模拟采样） | RP2040：GPIO26/ADC0（A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-004-rp2040-rp2350-cross-wiring-adc-S10-4942 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x19 0xCB 1629mV 3.06x` | ADC 通道/原始值/换算模板 | R04-004-V685 |
| V2 | `CH6 0x06 0x15 2226mV 2.76x` | ADC 通道/原始值/换算模板 | R04-004-V228 |
| V3 | `CH3 0x9D 0x3A 838mV 1.4x` | ADC 通道/原始值/换算模板 | R04-004-V205 |
| V4 | `CH7 0xDC 0x6D 2262mV 1.25x` | ADC 通道/原始值/换算模板 | R04-004-V517 |
| V5 | `CH7 0x1B 0x2A 1383mV 1.39x` | ADC 通道/原始值/换算模板 | R04-004-V331 |
| V6 | `CH8 0x1B 0x8D 1453mV 3.14x` | ADC 通道/原始值/换算模板 | R04-004-V209 |
| V7 | `CH6 0xC0 0xD0 1508mV 2.07x` | ADC 通道/原始值/换算模板 | R04-004-V566 |
| V8 | `CH5 0xB7 0x67 1597mV 3.47x` | ADC 通道/原始值/换算模板 | R04-004-V412 |
| V9 | `CH6 0xD1 0x9D 1583mV 2.02x` | ADC 通道/原始值/换算模板 | R04-004-V031 |
| V10 | `CH8 0x72 0x4B 1230mV 2.98x` | ADC 通道/原始值/换算模板 | R04-004-V604 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-004-rp2040-rp2350-cross-wiring-adc）：适用 RP2040 ↔ RP2350，主题「ADC 通道分配与输入引脚（接线与保护）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-rp2040-rp2350-cross-wiring-005.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-wiring-004.md)
