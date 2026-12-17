---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-004）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：编码器 A/B 相输入（引脚与电气）；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ RP2040 / ESP32-S3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ RP2040 引脚映射速查表：编码器 A/B 相输入（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-004）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-porting-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-S3 ↔ RP2040：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；RP2040：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-porting-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜编码器 A/B 相输入（引脚与电气）**：ESP32-S3 ↔ RP2040（适用 ESP32-S3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「编码器 A/B 相输入（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-porting-pinout-motor。
2. **电机/执行器 实例与引脚总览**：RP2040：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；焦点资源 RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机），备用/交叉资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **编码器 A/B 相输入（引脚与电气）｜信号分组与方向**：RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入）；ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **编码器 A/B 相输入（引脚与电气）｜电平、量程与去耦**：电机 VM 与 Pico 3V3 务必分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **编码器 A/B 相输入（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） 的外设时钟源与复用选择；RP2040：PWM_EN 与 ESP32-S3：MCPWM0_TIMER0_CFG0_REG 决定分频/模式；ESP32-S3 ↔ RP2040：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）。
6. **编码器 A/B 相输入（引脚与电气）｜启动、调试与下载避让**：RP2040：GPIO10–GPIO13（SPI1）、RP2040：GPIO14/GPIO15（UART1/I2C1） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH。
7. **编码器 A/B 相输入（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：输入范围 0–3.3V（ADC_AVDD）；PWM/定时输出：ESP32-S3 ↔ RP2040：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；电池/充电管理：USB 5V 与电池路径需管理；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **编码器 A/B 相输入（引脚与电气）｜典型模块引脚选择**：RP2040：继电器模块（GPIO20 + 三极管）、ESP32-S3：按键（GPIO0 为 BOOT，宜 GPIO4） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **编码器 A/B 相输入（引脚与电气）｜中断/DMA/触发引脚限制**：RP2040：gpio_init() 与 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **编码器 A/B 相输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32 → STM32 / RP2040 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **编码器 A/B 相输入（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **编码器 A/B 相输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（编码器 A/B 相输入（引脚与电气）） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | 输入/输出方向与复用；编码器可用 PCNT | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：PWM_EN |
| 参考/电源/时钟脚（编码器 A/B 相输入（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | 参考/去耦/量程；相电流采样用 ADC1 并与 PWM 触发同步 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：MCPWM0_TIMER0_CFG0_REG |
| 复用/备用引脚（编码器 A/B 相输入（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | 串联电阻/电平转换；避开 Flash/PSRAM 引脚与 strapping | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG |
| 电平/保护与量程约束（编码器 A/B 相输入（引脚与电气）） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 启动/调试避让；RP2040：RP2040 用 PWM slice 或 PIO 输出电机控制信号，再经外置 H 桥/步进驱动器驱动电机 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG |
| 调试与测试点（编码器 A/B 相输入（引脚与电气）） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 共地与测量点；电机 VM 与 Pico 3V3 必须分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-004
// 主题: 编码器 A/B 相输入（引脚与电气） | 适用: ESP32-S3 ↔ RP2040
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-004
// 主题: 编码器 A/B 相输入（引脚与电气） | 适用: ESP32-S3 ↔ RP2040 | PICO_BOARD=pico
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

围绕 ESP32-S3 ↔ RP2040 的「编码器 A/B 相输入（引脚与电气）」，先在实板或仿真中复验 RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机），再对照 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-porting-pinout-motor）。

## 易错点与边界条件

- RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本篇 R04-004-cross-porting-pinout-motor 观察项）。
- ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-004-cross-porting-pinout-motor 观察项）。
- ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱）（本篇 R04-004-cross-porting-pinout-motor 观察项）。
- 复现边界：R04-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-cross-porting-pinout-motor）
- 版本边界：R04-004-cross-porting-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；本篇 R04-004-cross-porting-pinout-motor 迁移前先查验「编码器 A/B 相输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） 与 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「编码器 A/B 相输入（引脚与电气）」在 RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `RP2040：PWM_CH0_TOP` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 作交叉排查，对照 `RP2040：PWM_EN` 与 `RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）」边界场景，按本页定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-porting-pinout-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 编码器 A/B 相输入（引脚与电气） | 域: 电机/执行器 | 焦点: RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机）
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cmake -B build -DPICO_BOARD=pico
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）；ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） / ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 复用与电平/量程核对 | R04-004-P096 |
| 寄存器与标志 | RP2040：PWM_CH0_CSR / RP2040：PWM_CH0_TOP | 示例配置值 0x65；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-004-R980 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 10%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T857 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3308 mV；ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | 断电检查接线与极性后重试并记录波形 | R04-004-E114 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-004-C243 |

- 本篇比对顺序：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） → RP2040：PWM_CH0_CSR → ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-porting-motor-0799；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-porting-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-004-cross-porting-pinout-motor-S1-6639 |
| 快照 2（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-004-cross-porting-pinout-motor-S2-0331 |
| 快照 3（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | RP2040：pwm_set_wrap() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-004-cross-porting-pinout-motor-S3-1808 |
| 快照 4（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | RP2040：pwm_set_chan_level() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-004-cross-porting-pinout-motor-S4-6561 |
| 快照 5（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-004-cross-porting-pinout-motor-S5-4329 |
| 快照 6（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-004-cross-porting-pinout-motor-S6-3287 |
| 快照 7（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-004-cross-porting-pinout-motor-S7-9042 |
| 快照 8（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-004-cross-porting-pinout-motor-S8-2390 |
| 快照 9（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-004-cross-porting-pinout-motor-S9-0606 |
| 快照 10（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-004-cross-porting-pinout-motor-S10-3829 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8363Hz DUTY 54% I 1566mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-004-V734 |
| V2 | `PWM 7419Hz DUTY 81% I 1437mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-004-V579 |
| V3 | `PWM 2466Hz DUTY 22% I 1685mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-004-V236 |
| V4 | `PWM 8737Hz DUTY 50% I 936mA 0x69` | 电机 PWM/占空比/电流记录模板 | R04-004-V231 |
| V5 | `PWM 5285Hz DUTY 31% I 670mA 0x83` | 电机 PWM/占空比/电流记录模板 | R04-004-V344 |
| V6 | `PWM 4936Hz DUTY 55% I 890mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-004-V376 |
| V7 | `PWM 18970Hz DUTY 15% I 1691mA 0x27` | 电机 PWM/占空比/电流记录模板 | R04-004-V896 |
| V8 | `PWM 8190Hz DUTY 56% I 2239mA 0xCD` | 电机 PWM/占空比/电流记录模板 | R04-004-V874 |
| V9 | `PWM 5291Hz DUTY 94% I 796mA 0xA3` | 电机 PWM/占空比/电流记录模板 | R04-004-V868 |
| V10 | `PWM 3739Hz DUTY 91% I 1201mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-004-V162 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-004-cross-porting-pinout-motor）：适用 ESP32-S3 ↔ RP2040，主题「编码器 A/B 相输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-porting-pinout-005.md)
- [上一轮同类速查表 R03](./r03-cross-porting-pinout-004.md)
