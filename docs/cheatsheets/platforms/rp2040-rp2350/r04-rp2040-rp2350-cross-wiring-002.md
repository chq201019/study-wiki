---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（RP2040 ↔ RP2350 · R04-002）"
description: "RP2040 ↔ RP2350 模块接线速查表：电源路径与 USB 电池切换（接线与保护）；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 模块接线速查表：电源路径与 USB 电池切换（接线与保护）（RP2040 ↔ RP2350 · R04-002）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-rp2040-rp2350-cross-wiring-battery

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；USB 5V 与电池路径需管理；RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理
- 表型/平台组：模块接线（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本表编号：R04-002-rp2040-rp2350-cross-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（接线与保护）**：RP2040 ↔ RP2350（适用 RP2040 ↔ RP2350）以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为工具链，本篇聚焦「电源路径与 USB 电池切换（接线与保护）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-rp2040-rp2350-cross-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：RP2040 ↔ RP2350（RP2040 ↔ RP2350）接「电源路径与 USB 电池切换（接线与保护）」模块前，先查明模块供电/逻辑电平与 RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误 一致；USB 5V 与电池路径需管理；信号线以 RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） 与 RP2350：GPIO27/ADC1（NTC/电流采样 A1） 为候选。
3. **电源路径与 USB 电池切换（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 与 RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电源路径与 USB 电池切换（接线与保护）｜信号线与上拉/续流**：RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V）；RP2350：VBUS（USB 5V 输入，经二极管到 VSYS）；充电板与保护板按电池规格选型，防止 VBUS 与电池倒灌。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电源路径与 USB 电池切换（接线与保护）｜电平转换与保护**：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电源路径与 USB 电池切换（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：RP2350：GPIO28/ADC2（A2）；PWM/定时输出：RP2350：GPIO14/GPIO15（PWM7A/7B）；电源/低功耗：RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS）；电机/执行器：RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **电源路径与 USB 电池切换（接线与保护）｜典型模块接线示例**：RP2350：低功耗唤醒按键（POWMAN + GPIO 唤醒）、RP2350：光敏 ADC（GPIO26 ADC0）、RP2040：按键（GPIO15 上拉 + 边沿中断）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电源路径与 USB 电池切换（接线与保护）｜驱动设置与软件配合**：RP2350：adc_select_input() 与 RP2350：ADC_FCS 配合设置引脚方向/开漏/上下拉/分频/增益；RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） 出现时先断线量电平，再查寄存器与日志。
9. **电源路径与 USB 电池切换（接线与保护）｜时钟/终端/走线约束**：低功耗用 POWMAN 与时钟/GPIO ISO 设定（按 TRM）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电源路径与 USB 电池切换（接线与保护）｜多模块冲突规划**：并且运用 RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO） 与 RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道） 时列出各自占用引脚/地址/通道/电源；复核 RP2350：POWMAN_*（电源管理，按 TRM） 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电源路径与 USB 电池切换（接线与保护）｜测量、抓包与复用比对**：用 picotool info -a build/firmware.uf2 核实设定，用示波器/万用表/逻辑分析仪看 RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） 波形与电平；本篇为跨平台对照，涉及 RP2040 与 RP2350；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电源路径与 USB 电池切换（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RP2350：低功耗唤醒按键（POWMAN + GPIO 唤醒） | 模块供电/共地：RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；3.3V/5V 电平核对 | 先断电量线再上电；RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） |
| RP2350：光敏 ADC（GPIO26 ADC0） | 主信号线：RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | USB 5V 与电池路径需管理；100nF 去耦 | 先断电量线再上电；RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） |
| RP2040：按键（GPIO15 上拉 + 边沿中断） | 时钟/控制线：RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理；续流/ESD/限流 | 先断电量线再上电；RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） |
| RP2040：旋转编码器 EC11（GPIO18/19 + 中断/PIO） | 上拉/续流/保护：RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040 ↔ RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V 输入），ADC0–ADC3 分压测压；独立供电共地 | 先断电量线再上电；RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） |
| RP2040：PWM 调光 LED（GPIO16，slice0 或 4 通道） | 测量与抓包点：RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | USB 5V 与电池路径需管理；单点接地/测量 | 先断电量线再上电；RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-002
// 主题: 电源路径与 USB 电池切换（接线与保护） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico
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
// pico-sdk 2.1.x · RP2350 · R04-002
// 主题: 电源路径与 USB 电池切换（接线与保护） | 适用: RP2040 ↔ RP2350 | PICO_BOARD=pico2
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

阅读本篇后可直接按 RP2040 ↔ RP2350 的「电源路径与 USB 电池切换（接线与保护）」查验清单比对 RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） 与 RP2350：GPIO27/ADC1（NTC/电流采样 A1），防止把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 RP2040 与 RP2350；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-rp2040-rp2350-cross-wiring-battery）。

## 易错点与边界条件

- RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发）（本篇 R04-002-rp2040-rp2350-cross-wiring-battery 观察项）。
- RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS）（本篇 R04-002-rp2040-rp2350-cross-wiring-battery 观察项）。
- RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）（本篇 R04-002-rp2040-rp2350-cross-wiring-battery 观察项）。
- 设定边界：RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） 与 RP2350：GPIO27/ADC1（NTC/电流采样 A1） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。（本页 R04-002-rp2040-rp2350-cross-wiring-battery）
- 版本边界：R04-002-rp2040-rp2350-cross-wiring-battery 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 RP2040 与 RP2350；本篇 R04-002-rp2040-rp2350-cross-wiring-battery 迁移前先比对「电源路径与 USB 电池切换（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） 与 RP2350：GPIO27/ADC1（NTC/电流采样 A1）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（RP2040 ↔ RP2350）：围绕「电源路径与 USB 电池切换（接线与保护）」在 RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） 上搭建最小复验，记录 `picotool info -a build/firmware.uf2` 的输出，并复核 `RP2350：ADC_RESULT` 的读回值。
- 任务 B：以 RP2350：GPIO27/ADC1（NTC/电流采样 A1） 作交叉复核，对照 `RP2350：ADC_FCS` 与 `RP2040：VBUS（USB 5V 输入，经二极管到 VSYS）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发）」边界场景，按本页定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-rp2040-rp2350-cross-wiring-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 电源路径与 USB 电池切换（接线与保护） | 域: 电池/充电管理 | 焦点: RP2040：VBUS（USB 5V 输入，经二极管到 VSYS）
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS）；RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） / RP2350：GPIO27/ADC1（NTC/电流采样 A1） 复用与电平/量程核对 | R04-002-P263 |
| 寄存器与标志 | RP2040：CLOCKS_SLEEP_EN0 / RP2350：ADC_RESULT | 示例配置值 0x22；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-002-R646 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 35%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T961 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2590 mV；RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | 断电检查接线与极性后重试并记录波形 | R04-002-E383 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | RP2040 ↔ RP2350；保留日志/波形/寄存器读回 | R04-002-C731 |

- 本篇复核顺序：RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） → RP2040：CLOCKS_SLEEP_EN0 → RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-rp2040-rp2350-cross-battery-5438；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-rp2040-rp2350-cross-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2040：VBUS（USB 5V 输入，经二极管到 VSYS）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | RP2040：adc_gpio_init() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-002-rp2040-rp2350-cross-wiring-battery-S1-0716 |
| 快照 2（电池/充电管理） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-002-rp2040-rp2350-cross-wiring-battery-S2-8398 |
| 快照 3（电池/充电管理） | RP2350：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-002-rp2040-rp2350-cross-wiring-battery-S3-5713 |
| 快照 4（电池/充电管理） | RP2040：GPIO26/ADC0（电池分压采样 A0） | RP2040：ADC_FCS | RP2350：adc_init() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-002-rp2040-rp2350-cross-wiring-battery-S4-7947 |
| 快照 5（电池/充电管理） | RP2040：GPIO27/ADC1（NTC/电流采样 A1） | RP2040：CLOCKS_SLEEP_EN0 | RP2350：adc_gpio_init() | RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-002-rp2040-rp2350-cross-wiring-battery-S5-4500 |
| 快照 6（电池/充电管理） | RP2040：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2350：ADC_CS | RP2350：adc_select_input() | RP2350：充电模块发热/不充电（5V 不足、过放或保护板触发） | R04-002-rp2040-rp2350-cross-wiring-battery-S6-3882 |
| 快照 7（电池/充电管理） | RP2040：VBUS（USB 5V 输入，经二极管到 VSYS） | RP2350：ADC_RESULT | RP2350：adc_read() | RP2350：Pico 2 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-002-rp2040-rp2350-cross-wiring-battery-S7-6906 |
| 快照 8（电池/充电管理） | RP2350：GPIO26/ADC0（电池分压采样 A0） | RP2350：ADC_FCS | RP2040：adc_init() | RP2040：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗） | R04-002-rp2040-rp2350-cross-wiring-battery-S8-3437 |
| 快照 9（电池/充电管理） | RP2350：GPIO27/ADC1（NTC/电流采样 A1） | RP2350：POWMAN_*（电源管理，按 TRM） | RP2040：adc_gpio_init() | RP2040：充电模块发热/不充电（5V 不足、电池过放或保护板触发） | R04-002-rp2040-rp2350-cross-wiring-battery-S9-0890 |
| 快照 10（电池/充电管理） | RP2350：VSYS（1.8–5.5V 系统输入，接电池经保护板或 5V） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2040：Pico 复位（电池内阻大时电机/WS2812 瞬态拉低 VSYS） | R04-002-rp2040-rp2350-cross-wiring-battery-S10-9354 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3799mV 733mA NTC 33C 0x06 0x03` | 电池电压/电流/NTC 记录模板 | R04-002-V435 |
| V2 | `BAT 3733mV 433mA NTC 46C 0xCB 0xE4` | 电池电压/电流/NTC 记录模板 | R04-002-V085 |
| V3 | `BAT 3333mV 226mA NTC 44C 0xE5 0x40` | 电池电压/电流/NTC 记录模板 | R04-002-V303 |
| V4 | `BAT 3726mV 604mA NTC 31C 0x5C 0x12` | 电池电压/电流/NTC 记录模板 | R04-002-V243 |
| V5 | `BAT 3404mV 1671mA NTC 46C 0xA6 0xE3` | 电池电压/电流/NTC 记录模板 | R04-002-V298 |
| V6 | `BAT 3471mV 726mA NTC 32C 0x6C 0x65` | 电池电压/电流/NTC 记录模板 | R04-002-V774 |
| V7 | `BAT 4126mV 1412mA NTC 38C 0xF2 0xB4` | 电池电压/电流/NTC 记录模板 | R04-002-V658 |
| V8 | `BAT 3912mV 1058mA NTC 47C 0x3F 0x80` | 电池电压/电流/NTC 记录模板 | R04-002-V189 |
| V9 | `BAT 3958mV 1147mA NTC 30C 0xD1 0x7F` | 电池电压/电流/NTC 记录模板 | R04-002-V919 |
| V10 | `BAT 3547mV 390mA NTC 37C 0x69 0xC7` | 电池电压/电流/NTC 记录模板 | R04-002-V095 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-002-rp2040-rp2350-cross-wiring-battery）：适用 RP2040 ↔ RP2350，主题「电源路径与 USB 电池切换（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-rp2040-rp2350-cross-wiring-003.md)
- [上一轮同类速查表 R03](./r03-rp2040-rp2350-cross-wiring-002.md)
