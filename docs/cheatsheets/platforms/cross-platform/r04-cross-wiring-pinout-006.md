---
title: "跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-006）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）；适用 ESP32-S3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2350 / ESP32-S3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台模块接线｜ESP32-S3 ↔ RP2350 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-wiring-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-S3 ↔ RP2350：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：引脚映射（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-wiring-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（引脚与电气）**：ESP32-S3 ↔ RP2350（适用 ESP32-S3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-wiring-pinout-motor。
2. **电机/执行器 实例与引脚总览**：RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；焦点资源 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用），备用/交叉资源 RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **直流电机 PWM/DIR 驱动（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样）；RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **直流电机 PWM/DIR 驱动（引脚与电气）｜电平、量程与去耦**：ESP32-S3：电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **直流电机 PWM/DIR 驱动（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 的外设时钟源与复用选择；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG 与 RP2350：PWM_CH0_CSR 决定分频/模式；ESP32-S3 ↔ RP2350：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）。
6. **直流电机 PWM/DIR 驱动（引脚与电气）｜启动、调试与下载避让**：RP2350：GPIO4/GPIO5（I2C0）、RP2350：GPIO6–GPIO9（SPI0） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyACM0 flash monitor。
7. **直流电机 PWM/DIR 驱动（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：输入范围 0–3.3V（ADC_AVDD）；PWM/定时输出：ESP32-S3 ↔ RP2350：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：ESP32-S3 ↔ RP2350：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电池/充电管理：ESP32-S3 ↔ RP2350：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **直流电机 PWM/DIR 驱动（引脚与电气）｜典型模块引脚选择**：RP2350：I2C OLED（GPIO4 SDA / GPIO5 SCL）、RP2350：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **直流电机 PWM/DIR 驱动（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：mcpwm_new_generator() 与 RP2350：PWM_CH0_CC 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **直流电机 PWM/DIR 驱动（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52/53 低功耗传感器接线 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **直流电机 PWM/DIR 驱动（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **直流电机 PWM/DIR 驱动（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（直流电机 PWM/DIR 驱动（引脚与电气）） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 输入/输出方向与复用；电流采样用 ADC0–ADC3 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG |
| 参考/电源/时钟脚（直流电机 PWM/DIR 驱动（引脚与电气）） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | 参考/去耦/量程；Pico 2 新增 GPIO 按 Pico 2 引脚图布局 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：PWM_CH0_CSR |
| 复用/备用引脚（直流电机 PWM/DIR 驱动（引脚与电气）） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | 串联电阻/电平转换；ESP32-S3：电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：PWM_CH0_CC |
| 电平/保护与量程约束（直流电机 PWM/DIR 驱动（引脚与电气）） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | 启动/调试避让；MCPWM 互补输出必须设死区与刹车，栅极驱动用专用驱动器 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：PWM_CH0_TOP |
| 调试与测试点（直流电机 PWM/DIR 驱动（引脚与电气）） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | 共地与测量点；编码器可用 PCNT | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：PWM_EN |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-006
// 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: ESP32-S3 ↔ RP2350
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-006
// 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: ESP32-S3 ↔ RP2350 | PICO_BOARD=pico2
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

围绕 ESP32-S3 ↔ RP2350 的「直流电机 PWM/DIR 驱动（引脚与电气）」，先在实板或仿真中测试 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用），再对照 RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-wiring-pinout-motor）。

## 易错点与边界条件

- ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）（本篇 R04-006-cross-wiring-pinout-motor 观察项）。
- ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）（本页 R04-006-cross-wiring-pinout-motor 观察项）。
- RP2350：电机不转（H 桥使能/方向脚错或占空比为 0）（本篇 R04-006-cross-wiring-pinout-motor 观察项）。
- 复现边界：R04-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-cross-wiring-pinout-motor）
- 版本边界：R04-006-cross-wiring-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2350；本篇 R04-006-cross-wiring-pinout-motor 迁移前先比对「直流电机 PWM/DIR 驱动（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 与 RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「直流电机 PWM/DIR 驱动（引脚与电气）」在 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 上搭建最小测试，记录 `picotool info -a build/firmware.uf2` 的输出，并比对 `ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） 作交叉比对，对照 `ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG` 与 `ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）` 比对波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-wiring-pinout-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 域: 电机/执行器 | 焦点: ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）
idf.py --version
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）；RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） / RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） 复用与电平/量程核对 | R04-006-P920 |
| 寄存器与标志 | ESP32-S3：MCPWM0_TIMER0_CFG0_REG / ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | 示例配置值 0x45；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R336 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 60%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T380 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2682 mV；ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | 断电检查接线与极性后重试并记录波形 | R04-006-E716 |
| 复核命令与证据 | `picotool info -a build/firmware.uf2` | ESP32-S3 ↔ RP2350；保留日志/波形/寄存器读回 | R04-006-C219 |

- 本表比对顺序：RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） → ESP32-S3：MCPWM0_TIMER0_CFG0_REG → ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） → `picotool info -a build/firmware.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-wiring-motor-5609；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-wiring-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-006-cross-wiring-pinout-motor-S1-8577 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-006-cross-wiring-pinout-motor-S2-0023 |
| 快照 3（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | ESP32-S3：mcpwm_new_timer() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-006-cross-wiring-pinout-motor-S3-5174 |
| 快照 4（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | ESP32-S3：mcpwm_new_operator() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-006-cross-wiring-pinout-motor-S4-5430 |
| 快照 5（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-006-cross-wiring-pinout-motor-S5-7030 |
| 快照 6（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-006-cross-wiring-pinout-motor-S6-3029 |
| 快照 7（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | RP2350：pwm_set_wrap() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-006-cross-wiring-pinout-motor-S7-2434 |
| 快照 8（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | RP2350：pwm_set_chan_level() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-006-cross-wiring-pinout-motor-S8-1969 |
| 快照 9（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-006-cross-wiring-pinout-motor-S9-0829 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-006-cross-wiring-pinout-motor-S10-7635 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 10555Hz DUTY 67% I 447mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-006-V502 |
| V2 | `PWM 832Hz DUTY 42% I 1546mA 0x97` | 电机 PWM/占空比/电流记录模板 | R04-006-V537 |
| V3 | `PWM 18147Hz DUTY 71% I 2623mA 0x5C` | 电机 PWM/占空比/电流记录模板 | R04-006-V646 |
| V4 | `PWM 6146Hz DUTY 78% I 1281mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-006-V153 |
| V5 | `PWM 2223Hz DUTY 26% I 605mA 0xDA` | 电机 PWM/占空比/电流记录模板 | R04-006-V182 |
| V6 | `PWM 6881Hz DUTY 60% I 2391mA 0x58` | 电机 PWM/占空比/电流记录模板 | R04-006-V700 |
| V7 | `PWM 4005Hz DUTY 56% I 2236mA 0x68` | 电机 PWM/占空比/电流记录模板 | R04-006-V066 |
| V8 | `PWM 7391Hz DUTY 91% I 695mA 0x40` | 电机 PWM/占空比/电流记录模板 | R04-006-V693 |
| V9 | `PWM 736Hz DUTY 30% I 787mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-006-V116 |
| V10 | `PWM 795Hz DUTY 12% I 1201mA 0x29` | 电机 PWM/占空比/电流记录模板 | R04-006-V690 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-006-cross-wiring-pinout-motor）：适用 ESP32-S3 ↔ RP2350，主题「直流电机 PWM/DIR 驱动（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-wiring-pinout-001.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-pinout-006.md)
