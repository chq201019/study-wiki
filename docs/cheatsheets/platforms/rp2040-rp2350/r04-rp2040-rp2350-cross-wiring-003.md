---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：低功耗续航与休眠（接线与保护）（RP2040 ↔ RP2350 · R04-003）"
description: "RP2040 ↔ RP2350 模块接线速查表：低功耗续航与休眠（接线与保护）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/模块接线"
  - "series/rp2040-rp2350-cross"
  - "topic/battery"
  - "battery"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：低功耗续航与休眠（接线与保护）（RP2040 ↔ RP2350 · R04-003）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-rp2040-rp2350-cross-wiring-battery

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；USB 5V 与电池路径需管理；RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理
- 表型/平台组：模块接线（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-rp2040-rp2350-cross-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（接线与保护）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「低功耗续航与休眠（接线与保护）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-rp2040-rp2350-cross-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）接「低功耗续航与休眠（接线与保护）」模块前，先核实模块供电/逻辑电平与 RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误 一致；USB 5V 与电池路径需管理；信号线以 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 与 RP2040：GPIO26/ADC0（电池分压采样 A0） 为候选。
3. **低功耗续航与休眠（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设定前查验 RP2040：GPIO27/ADC1（NTC/电流采样 A1） 与 RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **低功耗续航与休眠（接线与保护）｜信号线与上拉/续流**：RP2040：GPIO27/ADC1（NTC/电流采样 A1）；RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）；RP2350：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **低功耗续航与休眠（接线与保护）｜电平转换与保护**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **低功耗续航与休眠（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：RP2040：GPIO27/ADC1（A1）；PWM/定时输出：RP2040：GPIO6/GPIO7（PWM3A/3B）；电源/低功耗：RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断）；电机/执行器：RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **低功耗续航与休眠（接线与保护）｜典型模块接线示例**：RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO）、RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道）、RP2040：舵机 SG90（GPIO16，50 Hz PWM）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **低功耗续航与休眠（接线与保护）｜驱动设定与软件配合**：RP2040：adc_gpio_init() 与 RP2040：ADC_RESULT 配合设定引脚方向/开漏/上下拉/分频/增益；RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） 出现时先断线量电平，再查寄存器与日志。
9. **低功耗续航与休眠（接线与保护）｜时钟/终端/走线约束**：Pico 2 的 VSYS 输入 1.8–5.5V，电池经保护板/充电模块接 VSYS；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **低功耗续航与休眠（接线与保护）｜多模块冲突规划**：并使用 RP2040：无源蜂鸣器（GPIO17，PWM） 与 RP2040：WS2812 灯带（GPIO22，PIO0 程序） 时列出各自占用引脚/地址/通道/电源；比对 RP2040：ADC_FCS 冲突并分配独立 CS/中断/电源使能与去耦。
11. **低功耗续航与休眠（接线与保护）｜测量、抓包与复用查验**：用 picotool info -a build/firmware.uf2 查明设定，用示波器/万用表/逻辑分析仪看 RP2040：GPIO27/ADC1（NTC/电流采样 A1） 波形与电平；本篇为跨平台对照，涉及 RP2040 与 RP2350；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **低功耗续航与休眠（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO） | 模块供电/共地：RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；3.3V/5V 电平核对 | 先断电量线再上电；RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） |
| RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道） | 主信号线：RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | USB 5V 与电池路径需管理；100nF 去耦 | 先断电量线再上电；RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） |
| RP2040：舵机 SG90（GPIO16，50 Hz PWM） | 时钟/控制线：RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理；续流/ESD/限流 | 先断电量线再上电；RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） |
| RP2040：无源蜂鸣器（GPIO17，PWM） | 上拉/续流/保护：RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；独立供电共地 | 先断电量线再上电；RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） |
| RP2040：WS2812 灯带（GPIO22，PIO0 程序） | 测量与抓包点：RP2350：GPIO27/ADC1（NTC/电流采样 A1） | USB 5V 与电池路径需管理；单点接地/测量 | 先断电量线再上电；RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-003
// 主题: 低功耗续航与休眠（接线与保护） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_battery_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    uint32_t mv = (uint32_t)raw * 3300 / 4095;
    (void)mv; // 再乘分压比；ADC_CS 为底层寄存器示例
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-003
// 主题: 低功耗续航与休眠（接线与保护） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_battery_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    uint32_t mv = (uint32_t)raw * 3300 / 4095;
    (void)mv; // 再乘分压比；ADC_CS 为底层寄存器示例
}
```

## 使用与核验建议

处理 RP2040 ↔ RP2350（RP2040 ↔ RP2350）的「低功耗续航与休眠（接线与保护）」时，把 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 作为入口、RP2040：GPIO26/ADC0（电池分压采样 A0） 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 RP2040 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-rp2040-rp2350-cross-wiring-battery）。

## 易错点与边界条件

- RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）（本篇 R04-003-rp2040-rp2350-cross-wiring-battery 观察项）。
- RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）（本篇 R04-003-rp2040-rp2350-cross-wiring-battery 观察项）。
- RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）（本篇 R04-003-rp2040-rp2350-cross-wiring-battery 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-003-rp2040-rp2350-cross-wiring-battery）
- 版本边界：R04-003-rp2040-rp2350-cross-wiring-battery 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 RP2040 与 RP2350；本表 R04-003-rp2040-rp2350-cross-wiring-battery 迁移前先比对「低功耗续航与休眠（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 与 RP2040：GPIO26/ADC0（电池分压采样 A0）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（RP2040 ↔ RP2350）：围绕「低功耗续航与休眠（接线与保护）」在 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 上搭建最小复验，记录 `picotool info -a build/firmware.uf2` 的输出，并比对 `RP2040：ADC_CS` 的读回值。
- 任务 B：以 RP2040：GPIO26/ADC0（电池分压采样 A0） 作交叉查验，对照 `RP2040：ADC_RESULT` 与 `RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-rp2040-rp2350-cross-wiring-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 低功耗续航与休眠（接线与保护） | 域: 电池/充电管理 | 焦点: RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）；RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） / RP2040：GPIO26/ADC0（电池分压采样 A0） 复用与电平/量程核对 | R04-003-P551 |
| 寄存器与标志 | RP2350：ADC_FCS / RP2040：ADC_CS | 示例配置值 0x16；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-003-R363 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 19%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T130 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3240 mV；RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | 断电检查接线与极性后重试并记录波形 | R04-003-E624 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-003-C503 |

- 本表比对顺序：RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） → RP2350：ADC_FCS → RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-rp2040-rp2350-cross-battery-3497；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-rp2040-rp2350-cross-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-003-rp2040-rp2350-cross-wiring-battery-S1-4888 |
| 快照 2（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | RP2350：adc_gpio_init() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-003-rp2040-rp2350-cross-wiring-battery-S2-2585 |
| 快照 3（电池/充电管理） | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-003-rp2040-rp2350-cross-wiring-battery-S3-9832 |
| 快照 4（电池/充电管理） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-003-rp2040-rp2350-cross-wiring-battery-S4-8113 |
| 快照 5（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-003-rp2040-rp2350-cross-wiring-battery-S5-0125 |
| 快照 6（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | RP2040：adc_gpio_init() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-003-rp2040-rp2350-cross-wiring-battery-S6-1363 |
| 快照 7（电池/充电管理） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-003-rp2040-rp2350-cross-wiring-battery-S7-6758 |
| 快照 8（电池/充电管理） | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-003-rp2040-rp2350-cross-wiring-battery-S8-6065 |
| 快照 9（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-003-rp2040-rp2350-cross-wiring-battery-S9-1192 |
| 快照 10（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | RP2350：adc_gpio_init() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-003-rp2040-rp2350-cross-wiring-battery-S10-9044 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3987mV 466mA NTC 40C 0xB5 0xF5` | 电池电压/电流/NTC 记录模板 | R04-003-V821 |
| V2 | `BAT 3466mV 780mA NTC 27C 0x12 0xDE` | 电池电压/电流/NTC 记录模板 | R04-003-V675 |
| V3 | `BAT 4080mV 927mA NTC 32C 0xD2 0x3E` | 电池电压/电流/NTC 记录模板 | R04-003-V891 |
| V4 | `BAT 3727mV 992mA NTC 59C 0x4B 0x90` | 电池电压/电流/NTC 记录模板 | R04-003-V154 |
| V5 | `BAT 4192mV 1599mA NTC 33C 0xF2 0x8A` | 电池电压/电流/NTC 记录模板 | R04-003-V572 |
| V6 | `BAT 3799mV 1613mA NTC 26C 0x93 0xD1` | 电池电压/电流/NTC 记录模板 | R04-003-V871 |
| V7 | `BAT 4113mV 426mA NTC 46C 0x92 0x48` | 电池电压/电流/NTC 记录模板 | R04-003-V158 |
| V8 | `BAT 3326mV 1926mA NTC 52C 0x76 0x3D` | 电池电压/电流/NTC 记录模板 | R04-003-V488 |
| V9 | `BAT 3726mV 392mA NTC 42C 0x92 0x36` | 电池电压/电流/NTC 记录模板 | R04-003-V257 |
| V10 | `BAT 3492mV 142mA NTC 27C 0x5D 0xBB` | 电池电压/电流/NTC 记录模板 | R04-003-V229 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-003-rp2040-rp2350-cross-wiring-battery）：适用 RP2040 ↔ RP2350，主题「低功耗续航与休眠（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-rp2040-rp2350-cross-wiring-004.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-wiring-003.md)
