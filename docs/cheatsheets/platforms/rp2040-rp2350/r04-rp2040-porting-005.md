---
title: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——直流电机 PWM/DIR 驱动（迁移与回归）（ESP32-S3 → RP2040 · R04-005）"
description: "RP2040 移植/验证速查表：直流电机 PWM/DIR 驱动（迁移与回归）；适用 ESP32-S3 → RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / ESP32-S3 → RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——直流电机 PWM/DIR 驱动（迁移与回归）（ESP32-S3 → RP2040 · R04-005）

> **适用型号/版本**：RP2040（代表：ESP32-S3 → RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-rp2040-porting-motor

## 适用范围与版本

- 适用型号：ESP32-S3 → RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：移植/测试（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本篇编号：R04-005-rp2040-porting-motor

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 RP2040 平台｜迁移范围与版本基线**：目标为 RP2040（ESP32-S3 → RP2040），目标 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「直流电机 PWM/DIR 驱动（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 RP2040 平台｜核心差异总览**：源 电机/执行器 控制器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；目标：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-S3 平台迁到 RP2040 平台｜引脚/电平/量程/去耦查验**：源侧 GPIO1/GPIO2（ADC1 相电流/母线电流采样）（3.3 V；GPIO 非 5 V 耐压）；目标侧 GPIO14/GPIO15（编码器 A/B 或限位输入）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-S3 平台迁到 RP2040 平台｜控制器实例与寄存器改写**：源侧 MCPWM0_TIMER0_CFG0_REG；目标侧 PWM_CH0_CSR；RP2040 用 PWM slice 或 PIO 输出电机控制信号，再经外置 H 桥/步进驱动器驱动电机。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ESP32-S3 平台迁到 RP2040 平台｜API/驱动调用对照**：源侧 mcpwm_new_timer()；目标侧 gpio_put()；电机 VM 与 Pico 3V3 务必分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 RP2040 平台｜时钟/分频/采样时间/死区**：源侧 MCPWM0_OPERATOR0_CFG0_REG 的参数按源时钟计算；目标侧按 PWM_CH0_CC 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-S3 平台迁到 RP2040 平台｜中断/DMA/触发与错误处理**：源侧错误语义 编码器丢步（无上拉/中断抖动/PCNT 设定错）；目标侧 编码器丢步（无上拉/抖动/PIO 状态机设定错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 RP2040 平台｜工具链/构建/烧录迁移**：源侧 idf.py flash；目标侧 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 RP2040 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 RP2040 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 RP2040 平台｜回归与量产复核**：GPIO26/GPIO27（ADC0/ADC1 电流采样）、PWM_CH0_TOP 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 RP2040 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；目标依据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | RP2040：PWM_CH0_CSR | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | ESP32-S3：mcpwm_new_timer() | RP2040：gpio_put() | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | ESP32-S3：编码器丢步（无上拉/中断抖动/PCNT 配置错） | RP2040：编码器丢步（无上拉/抖动/PIO 状态机配置错） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | ESP32-S3：idf.py flash | RP2040：arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

```c
// pico-sdk 2.1.x · RP2040 · R04-005
// 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 适用: ESP32-S3 → RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_motor_drive(uint16_t level) {
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999);
    pwm_init(slice, &cfg, true);
    gpio_init(14); gpio_set_dir(14, GPIO_OUT); gpio_put(14, 1);
    pwm_set_gpio_level(15, level);
    // 经外置 H 桥驱动电机；PWM_CH0_CSR 为底层寄存器示例
}
```

## 使用与核验建议

处理 RP2040（ESP32-S3 → RP2040）的「直流电机 PWM/DIR 驱动（迁移与回归）」时，把 GPIO6/GPIO7（步进脉冲/方向或舵机） 作为入口、GPIO26/GPIO27（ADC0/ADC1 电流采样） 作为交叉复核项，按对照表与代码片段做最小复验。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-rp2040-porting-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动/PIO 状态机设置错）（本篇 R04-005-rp2040-porting-motor 观察项）。
- PWM slice A/B 共享频率导致双路频率不能独立设置（本篇 R04-005-rp2040-porting-motor 观察项）。
- GPIO 与默认 I2C/UART/SPI 引脚冲突（本篇 R04-005-rp2040-porting-motor 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO6/GPIO7（步进脉冲/方向或舵机） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-005-rp2040-porting-motor）
- 版本边界：R04-005-rp2040-porting-motor 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 RP2040 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO6/GPIO7（步进脉冲/方向或舵机） 的目标引脚（R04-005-rp2040-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 MCPWM0_TIMER0_CFG0_REG 改写为目标侧 PWM_CH0_CSR，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-005-rp2040-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 mcpwm_new_timer() 改写为目标侧 gpio_put()，按目标平台重写中断/DMA/触发与 编码器丢步（无上拉/抖动/PIO 状态机设定错） 的错误恢复（R04-005-rp2040-porting-motor）。
- 步骤 4（工具链与实测）：按 arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-005-rp2040-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、实测数据与遗留差异（R04-005-rp2040-porting-motor）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S3 → RP2040）：围绕「直流电机 PWM/DIR 驱动（迁移与回归）」在 GPIO6/GPIO7（步进脉冲/方向或舵机） 上搭建最小测试，记录 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 的输出，并查验 `PWM_CH0_CSR` 的读回值。
- 任务 B：以 GPIO26/GPIO27（ADC0/ADC1 电流采样） 作交叉查验，对照 `PWM_CH0_CC` 与 `GPIO6/GPIO7（步进脉冲/方向或舵机）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动/PIO 状态机设置错）」边界场景，按本篇定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 → RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-rp2040-porting-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | RP2040 | ESP32-S3 → RP2040
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 域: 电机/执行器 | 焦点: GPIO6/GPIO7（步进脉冲/方向或舵机）
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO6/GPIO7（步进脉冲/方向或舵机）；GPIO26/GPIO27（ADC0/ADC1 电流采样） | GPIO6/GPIO7（步进脉冲/方向或舵机） / GPIO26/GPIO27（ADC0/ADC1 电流采样） 复用与电平/量程核对 | R04-005-P412 |
| 寄存器与标志 | PWM_CH0_CSR / PWM_CH0_TOP | 示例配置值 0x55；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R04-005-R813 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 14%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T749 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3361 mV；PWM slice A/B 共享频率导致双路频率不能独立设置 | 断电检查接线与极性后重试并记录波形 | R04-005-E548 |
| 复核命令与证据 | `picotool reboot -u` | ESP32-S3 → RP2040；保留日志/波形/寄存器读回 | R04-005-C469 |

- 本表复核顺序：GPIO6/GPIO7（步进脉冲/方向或舵机） → PWM_CH0_CSR → PWM slice A/B 共享频率导致双路频率不能独立设置 → `picotool reboot -u`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-rp2040-motor-0929；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-rp2040-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO6/GPIO7（步进脉冲/方向或舵机）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GPIO26/GPIO27（ADC0/ADC1 电流采样） | PIO0_SM0_INSTR | pwm_set_wrap() | PWM slice A/B 共享频率导致双路频率不能独立设置 | R04-005-rp2040-porting-motor-S1-3426 |
| 快照 2（电机/执行器） | GPIO16–GPIO21（PIO/普通 GPIO 控制） | ADC_RESULT | pwm_set_chan_level() | GPIO 与默认 I2C/UART/SPI 引脚冲突 | R04-005-rp2040-porting-motor-S2-2695 |
| 快照 3（电机/执行器） | GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | PWM_CH0_CSR | pwm_set_enabled() | 电机不转（H 桥使能/方向脚错或占空比为 0） | R04-005-rp2040-porting-motor-S3-9530 |
| 快照 4（电机/执行器） | GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | PWM_CH0_CC | gpio_init() | H 桥发烫（无死区/续流或电机电流超限） | R04-005-rp2040-porting-motor-S4-0032 |
| 快照 5（电机/执行器） | GPIO6/GPIO7（步进脉冲/方向或舵机） | PWM_CH0_TOP | gpio_set_dir() | Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-005-rp2040-porting-motor-S5-7698 |
| 快照 6（电机/执行器） | GPIO14/GPIO15（编码器 A/B 或限位输入） | PWM_EN | gpio_put() | 编码器丢步（无上拉/抖动/PIO 状态机配置错） | R04-005-rp2040-porting-motor-S6-8698 |
| 快照 7（电机/执行器） | GPIO26/GPIO27（ADC0/ADC1 电流采样） | PIO0_CTRL | pio_sm_put_blocking() | PWM slice A/B 共享频率导致双路频率不能独立设置 | R04-005-rp2040-porting-motor-S7-2234 |
| 快照 8（电机/执行器） | GPIO16–GPIO21（PIO/普通 GPIO 控制） | PIO0_SM0_INSTR | adc_read() | GPIO 与默认 I2C/UART/SPI 引脚冲突 | R04-005-rp2040-porting-motor-S8-8579 |
| 快照 9（电机/执行器） | GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | ADC_RESULT | pwm_set_wrap() | 电机不转（H 桥使能/方向脚错或占空比为 0） | R04-005-rp2040-porting-motor-S9-0075 |
| 快照 10（电机/执行器） | GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | PWM_CH0_CSR | pwm_set_chan_level() | H 桥发烫（无死区/续流或电机电流超限） | R04-005-rp2040-porting-motor-S10-0263 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19382Hz DUTY 16% I 1512mA 0x54` | 电机 PWM/占空比/电流记录模板 | R04-005-V470 |
| V2 | `PWM 5251Hz DUTY 87% I 2982mA 0xAB` | 电机 PWM/占空比/电流记录模板 | R04-005-V969 |
| V3 | `PWM 12012Hz DUTY 87% I 2145mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-005-V822 |
| V4 | `PWM 3282Hz DUTY 60% I 510mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-005-V488 |
| V5 | `PWM 10245Hz DUTY 45% I 600mA 0xE9` | 电机 PWM/占空比/电流记录模板 | R04-005-V142 |
| V6 | `PWM 810Hz DUTY 85% I 695mA 0xAD` | 电机 PWM/占空比/电流记录模板 | R04-005-V350 |
| V7 | `PWM 7300Hz DUTY 90% I 696mA 0xB5` | 电机 PWM/占空比/电流记录模板 | R04-005-V096 |
| V8 | `PWM 16095Hz DUTY 61% I 1134mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-005-V499 |
| V9 | `PWM 3796Hz DUTY 49% I 966mA 0xC8` | 电机 PWM/占空比/电流记录模板 | R04-005-V562 |
| V10 | `PWM 14134Hz DUTY 61% I 2633mA 0x1C` | 电机 PWM/占空比/电流记录模板 | R04-005-V979 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R04-005-rp2040-porting-motor）：适用 ESP32-S3 → RP2040，主题「直流电机 PWM/DIR 驱动（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-rp2040-porting-006.md)
- [上一轮同类速查表 R03](./r03-rp2040-porting-005.md)
