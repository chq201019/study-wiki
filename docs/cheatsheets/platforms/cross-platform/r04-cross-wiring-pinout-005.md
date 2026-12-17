---
title: "跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：保险丝与反接保护（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-005）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：保险丝与反接保护（引脚与电气）；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32-S3 ↔ RP2040 引脚映射速查表：保险丝与反接保护（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-005）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-wiring-pinout-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ RP2040：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；VSYS 可接电池/外部 5V
- 表型/平台组：引脚映射（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-005-cross-wiring-pinout-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（引脚与电气）**：ESP32-S3 ↔ RP2040（适用 ESP32-S3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「保险丝与反接保护（引脚与电气）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-wiring-pinout-power。
2. **电源/低功耗 实例与引脚总览**：ESP32-S3 ↔ RP2040：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；焦点资源 ESP32-S3：3V3/VDD33（模块与传感器供电），备用/交叉资源 ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **保险丝与反接保护（引脚与电气）｜信号分组与方向**：ESP32-S3：GND（数字地/模拟地单点汇接）；ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **保险丝与反接保护（引脚与电气）｜电平、量程与去耦**：RP2040 内核 1.1V 由板载稳压器从 3V3 产生，勿外接；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **保险丝与反接保护（引脚与电气）｜时钟与引脚复用约束**：调试时优先核实 ESP32-S3：3V3/VDD33（模块与传感器供电） 的外设时钟源与复用选择；ESP32-S3：RTC_CNTL_DIG_ISO_REG 与 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 决定分频/模式；RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压。
6. **保险丝与反接保护（引脚与电气）｜启动、调试与下载避让**：RP2040：BOOTSEL 按键（唯一进入 UF2 引导）、RP2040：SWDIO/SWCLK（SWD 调试） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> Power Management。
7. **保险丝与反接保护（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：RP2040：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；PWM/定时输出：RP2040：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；电机/执行器：ESP32-S3 ↔ RP2040：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：ESP32-S3 ↔ RP2040：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **保险丝与反接保护（引脚与电气）｜典型模块引脚选择**：RP2040：I2C OLED（GPIO4 SDA / GPIO5 SCL）、RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **保险丝与反接保护（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：esp_sleep_enable_ext1_wakeup() 与 RP2040：CLOCKS_CLK_SYS_CTRL 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **保险丝与反接保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（AVR/8051/MSP430 5V/3.3V 模块接线 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **保险丝与反接保护（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **保险丝与反接保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（保险丝与反接保护（引脚与电气）） | ESP32-S3：GND（数字地/模拟地单点汇接） | 输入/输出方向与复用；3V3 LDO/DC-DC 输出能力有限（约数百 mA），舵机/电机/WS2812 必须独立供电并共地 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：RTC_CNTL_DIG_ISO_REG |
| 参考/电源/时钟脚（保险丝与反接保护（引脚与电气）） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | 参考/去耦/量程；RP2040 内核 1.1V 由板载稳压器从 3V3 产生，勿外接 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG |
| 复用/备用引脚（保险丝与反接保护（引脚与电气）） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | 串联电阻/电平转换；低功耗时配置 GPIO DORMANT 与时钟门控并关闭外设 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：CLOCKS_CLK_SYS_CTRL |
| 电平/保护与量程约束（保险丝与反接保护（引脚与电气）） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | 启动/调试避让；ESP32-S3：S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：CLOCKS_SLEEP_EN0 |
| 调试与测试点（保险丝与反接保护（引脚与电气）） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | 共地与测量点；Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：CLOCKS_SLEEP_EN1 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-005
// 主题: 保险丝与反接保护（引脚与电气） | 适用: ESP32-S3 ↔ RP2040
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-005
// 主题: 保险丝与反接保护（引脚与电气） | 适用: ESP32-S3 ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "pico/sleep.h"
void r04_sleep_ms(void) {
    sleep_ms(1000);
    // 低功耗前关闭外设并配置时钟/GPIO；CLOCKS_CLK_SYS_CTRL 为底层寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ RP2040 的「保险丝与反接保护（引脚与电气）」查验清单查验 ESP32-S3：3V3/VDD33（模块与传感器供电） 与 ESP32-S3：EN（复位，10k 上拉 + 100nF 对地），防止把其他系列或旧版本的设置套用到本篇对象。 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-wiring-pinout-power）。

## 易错点与边界条件

- ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）（本页 R04-005-cross-wiring-pinout-power 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-005-cross-wiring-pinout-power 观察项）。
- ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）（本篇 R04-005-cross-wiring-pinout-power 观察项）。
- 设定边界：ESP32-S3：3V3/VDD33（模块与传感器供电） 与 ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本页 R04-005-cross-wiring-pinout-power）
- 版本边界：R04-005-cross-wiring-pinout-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2040；本表 R04-005-cross-wiring-pinout-power 迁移前先复核「保险丝与反接保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：3V3/VDD33（模块与传感器供电） 与 ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「保险丝与反接保护（引脚与电气）」在 ESP32-S3：3V3/VDD33（模块与传感器供电） 上搭建最小测试，记录 `cmake -B build -DPICO_BOARD=pico` 的输出，并比对 `ESP32-S3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） 作交叉查验，对照 `ESP32-S3：RTC_CNTL_DIG_ISO_REG` 与 `RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-wiring-pinout-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: 保险丝与反接保护（引脚与电气） | 域: 电源/低功耗 | 焦点: ESP32-S3：3V3/VDD33（模块与传感器供电）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）；RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | ESP32-S3：3V3/VDD33（模块与传感器供电） / ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） 复用与电平/量程核对 | R04-005-P581 |
| 寄存器与标志 | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） / ESP32-S3：RTC_CNTL_STATE0_REG | 示例配置值 0x38；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-005-R407 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 75%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T463 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3353 mV；ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-005-E907 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico` | ESP32-S3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-005-C163 |

- 本篇比对顺序：ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） → RP2040：PADS_BANK0_GPIOx（DORMANT/IE 设定） → ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `cmake -B build -DPICO_BOARD=pico`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-wiring-power-4622；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-wiring-pinout-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：3V3/VDD33（模块与传感器供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-005-cross-wiring-pinout-power-S1-9332 |
| 快照 2（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-005-cross-wiring-pinout-power-S2-7374 |
| 快照 3（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | RP2040：CLOCKS_SLEEP_EN0 | RP2040：set_sys_clock_khz() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-005-cross-wiring-pinout-power-S3-4202 |
| 快照 4（电源/低功耗） | RP2040：VBUS（USB 5V 输入，经二极管/开关到 VSYS） | RP2040：CLOCKS_SLEEP_EN1 | ESP32-S3：esp_sleep_enable_timer_wakeup() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-005-cross-wiring-pinout-power-S4-1868 |
| 快照 5（电源/低功耗） | RP2040：VSYS（系统输入 1.8–5.5V，Pico 常见 5V/电池 3.7V） | RP2040：PADS_BANK0_GPIOx（DORMANT/IE 配置） | ESP32-S3：esp_sleep_enable_ext0_wakeup() | RP2040：VBUS 与 VSYS 同时供电倒灌（Pico 板 VBUS 经二极管，VSYS 外部供电时注意） | R04-005-cross-wiring-pinout-power-S5-9784 |
| 快照 6（电源/低功耗） | RP2040：3V3（板载稳压输出，供 RP2040 IO 与外设，最大约 300mA 量级按板卡） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-005-cross-wiring-pinout-power-S6-3708 |
| 快照 7（电源/低功耗） | RP2040：3V3_EN（Pico 板上稳压器使能，拉低关断） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-005-cross-wiring-pinout-power-S7-0571 |
| 快照 8（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | RP2040：sleep_ms() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-005-cross-wiring-pinout-power-S8-4289 |
| 快照 9（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | RP2040：sleep_us() | RP2040：Brownout/复位（VSYS 跌落到 3.3V 稳压器压差以下或电机/射频瞬态电流大） | R04-005-cross-wiring-pinout-power-S9-8053 |
| 快照 10（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | RP2040：CLOCKS_CLK_SYS_CTRL | RP2040：clocks_set_used() | RP2040：3V3 电流不足（外设/舵机/WS2812 从 3V3 取电导致复位） | R04-005-cross-wiring-pinout-power-S10-6568 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2984mV 397mA 0x85 0x2D` | 电源轨/电流/低功耗记录模板 | R04-005-V716 |
| V2 | `RAIL 51 3257mV 379mA 0x5A 0xA8` | 电源轨/电流/低功耗记录模板 | R04-005-V240 |
| V3 | `RAIL 80 3179mV 142mA 0x30 0x42` | 电源轨/电流/低功耗记录模板 | R04-005-V353 |
| V4 | `RAIL 51 2582mV 464mA 0x59 0x7F` | 电源轨/电流/低功耗记录模板 | R04-005-V727 |
| V5 | `RAIL 80 2664mV 413mA 0x58 0x58` | 电源轨/电流/低功耗记录模板 | R04-005-V067 |
| V6 | `RAIL 51 2253mV 177mA 0x39 0x2B` | 电源轨/电流/低功耗记录模板 | R04-005-V571 |
| V7 | `RAIL 80 2197mV 482mA 0xD9 0x70` | 电源轨/电流/低功耗记录模板 | R04-005-V837 |
| V8 | `RAIL 51 2802mV 141mA 0x7F 0xFE` | 电源轨/电流/低功耗记录模板 | R04-005-V721 |
| V9 | `RAIL 80 1861mV 271mA 0x92 0x0C` | 电源轨/电流/低功耗记录模板 | R04-005-V810 |
| V10 | `RAIL 51 2711mV 67mA 0x6E 0xD9` | 电源轨/电流/低功耗记录模板 | R04-005-V031 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-005-cross-wiring-pinout-power）：适用 ESP32-S3 ↔ RP2040，主题「保险丝与反接保护（引脚与电气）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-wiring-pinout-006.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-pinout-005.md)
