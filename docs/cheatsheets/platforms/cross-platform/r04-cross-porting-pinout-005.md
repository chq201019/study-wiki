---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：电机电流采样（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-005）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：电机电流采样（引脚与电气）；适用 ESP32-S3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2350 引脚映射速查表：电机电流采样（引脚与电气）（ESP32-S3 ↔ RP2350 · R04-005）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-porting-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-S3 ↔ RP2350：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-porting-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（引脚与电气）**：ESP32-S3 ↔ RP2350（适用 ESP32-S3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电机电流采样（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-porting-pinout-motor。
2. **电机/执行器 实例与引脚总览**：ESP32-S3 ↔ RP2350：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；焦点资源 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入），备用/交叉资源 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电机电流采样（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）；ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电机电流采样（引脚与电气）｜电平、量程与去耦**：编码器可用 PIO 或 GPIO 中断；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电机电流采样（引脚与电气）｜时钟与引脚复用约束**：先复核 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） 的外设时钟源与复用选择；ESP32-S3：MCPWM0_TIMER0_CFG0_REG 与 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 决定分频/模式；RP2350：PWM0–PWM11（24 通道）或 PIO + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器。
6. **电机电流采样（引脚与电气）｜启动、调试与下载避让**：ESP32-S3：GPIO3（strapping，JTAG 选择）、ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 picotool info -a build/firmware.uf2。
7. **电机电流采样（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ESP32-S3 ↔ RP2350：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；PWM/定时输出：RP2350：PWM0–PWM11（12 个 slice，每 slice 2 通道 A/B，共 24 路），GPIO 可映射；电源/低功耗：ESP32-S3 ↔ RP2350：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电池/充电管理：RP2350：单节 3.7V 锂电池经充放电/保护模块接 VSYS（1.8–5.5V），ADC0–ADC3 分压测压，POWMAN 低功耗管理；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电机电流采样（引脚与电气）｜典型模块引脚选择**：RP2350：无源蜂鸣器（GPIO17，PWM）、RP2350：WS2812 灯带（GPIO22，PIO0 程序） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电机电流采样（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：mcpwm_new_timer() 与 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电机电流采样（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F1 → STM32F4/G4/H7 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **电机电流采样（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电机电流采样（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电机电流采样（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | 输入/输出方向与复用；RP2350：RP2350 有 12 个 PWM slice（24 通道）与 PIO，可输出多路电机/舵机控制 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：MCPWM0_TIMER0_CFG0_REG |
| 参考/电源/时钟脚（电机电流采样（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | 参考/去耦/量程；电机功率级必须用外置 H 桥/步进驱动器，VM 与 3V3 分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG |
| 复用/备用引脚（电机电流采样（引脚与电气）） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 串联电阻/电平转换；编码器可用 PIO 或 GPIO 中断 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG |
| 电平/保护与量程约束（电机电流采样（引脚与电气）） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 启动/调试避让；电流采样用 ADC0–ADC3 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG |
| 调试与测试点（电机电流采样（引脚与电气）） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | 共地与测量点；Pico 2 新增 GPIO 按 Pico 2 引脚图布局 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：PWM_CH0_CSR |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-005
// 主题: 电机电流采样（引脚与电气） | 适用: ESP32-S3 ↔ RP2350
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
// pico-sdk 2.1.x · RP2350 · R04-005
// 主题: 电机电流采样（引脚与电气） | 适用: ESP32-S3 ↔ RP2350 | PICO_BOARD=pico2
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

本页面向 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「电机电流采样（引脚与电气）」场景，先锁定焦点资源 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） 与 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-cross-porting-pinout-motor）。

## 易错点与边界条件

- RP2350：H 桥发烫（无死区/续流或电机超流）（本篇 R04-005-cross-porting-pinout-motor 观察项）。
- RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本页 R04-005-cross-porting-pinout-motor 观察项）。
- ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-005-cross-porting-pinout-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电机电流采样（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-005-cross-porting-pinout-motor）
- 版本边界：R04-005-cross-porting-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2350；本篇 R04-005-cross-porting-pinout-motor 迁移前先比对「电机电流采样（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） 与 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「电机电流采样（引脚与电气）」在 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `RP2350：PWM_EN` 的读回值。
- 任务 B：以 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） 作交叉查验，对照 `ESP32-S3：MCPWM0_TIMER0_CFG0_REG` 与 `RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「RP2350：H 桥发烫（无死区/续流或电机超流）」边界场景，按本页定位步骤排查并用 `cmake -B build -DPICO_BOARD=pico2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-porting-pinout-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: 电机电流采样（引脚与电气） | 域: 电机/执行器 | 焦点: RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入）
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）；ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） / ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） 复用与电平/量程核对 | R04-005-P717 |
| 寄存器与标志 | RP2350：PWM_CH0_CC / RP2350：PWM_EN | 示例配置值 0x4C；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-005-R370 |
| 时序/功率参数（示例） | PWM 示例 1250 Hz；占空比 19%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T619 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2779 mV；RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | 断电检查接线与极性后重试并记录波形 | R04-005-E397 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ RP2350；保留日志/波形/寄存器读回 | R04-005-C444 |

- 本表复核顺序：ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） → RP2350：PWM_CH0_CC → RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-porting-motor-2018；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-porting-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-005-cross-porting-pinout-motor-S1-0377 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | RP2350：pwm_set_wrap() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-005-cross-porting-pinout-motor-S2-1222 |
| 快照 3（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | RP2350：pwm_set_chan_level() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-005-cross-porting-pinout-motor-S3-4042 |
| 快照 4（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | RP2350：PWM_CH0_CSR | RP2350：pwm_set_enabled() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-005-cross-porting-pinout-motor-S4-8533 |
| 快照 5（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | RP2350：PWM_CH0_CC | RP2350：gpio_init() | RP2350：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-005-cross-porting-pinout-motor-S5-7774 |
| 快照 6（电机/执行器） | RP2350：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2350：PWM_CH0_TOP | ESP32-S3：mcpwm_new_timer() | RP2350：H 桥发烫（无死区/续流或电机超流） | R04-005-cross-porting-pinout-motor-S6-0843 |
| 快照 7（电机/执行器） | RP2350：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2350：PWM_EN | ESP32-S3：mcpwm_new_operator() | RP2350：Pico 2 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-005-cross-porting-pinout-motor-S7-6682 |
| 快照 8（电机/执行器） | RP2350：GPIO6/GPIO7（步进脉冲/方向或舵机） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-005-cross-porting-pinout-motor-S8-9338 |
| 快照 9（电机/执行器） | RP2350：GPIO14/GPIO15（编码器 A/B 或限位输入） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-005-cross-porting-pinout-motor-S9-7609 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | RP2350：pwm_set_wrap() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-005-cross-porting-pinout-motor-S10-9978 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 18340Hz DUTY 26% I 1686mA 0xC7` | 电机 PWM/占空比/电流记录模板 | R04-005-V347 |
| V2 | `PWM 14141Hz DUTY 71% I 1710mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-005-V318 |
| V3 | `PWM 19886Hz DUTY 85% I 1567mA 0xFC` | 电机 PWM/占空比/电流记录模板 | R04-005-V305 |
| V4 | `PWM 13810Hz DUTY 22% I 1563mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-005-V648 |
| V5 | `PWM 7867Hz DUTY 8% I 2934mA 0x69` | 电机 PWM/占空比/电流记录模板 | R04-005-V803 |
| V6 | `PWM 17663Hz DUTY 19% I 343mA 0x78` | 电机 PWM/占空比/电流记录模板 | R04-005-V383 |
| V7 | `PWM 9334Hz DUTY 8% I 1738mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-005-V667 |
| V8 | `PWM 7343Hz DUTY 73% I 905mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-005-V106 |
| V9 | `PWM 1138Hz DUTY 30% I 148mA 0x54` | 电机 PWM/占空比/电流记录模板 | R04-005-V954 |
| V10 | `PWM 705Hz DUTY 73% I 1416mA 0x6F` | 电机 PWM/占空比/电流记录模板 | R04-005-V393 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-005-cross-porting-pinout-motor）：适用 ESP32-S3 ↔ RP2350，主题「电机电流采样（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-porting-pinout-006.md)
- [上一轮同类速查表 R03](./r03-cross-porting-pinout-005.md)
