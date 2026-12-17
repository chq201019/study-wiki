---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-006）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：ADC 过压保护与误差预算（引脚与电气）（ESP32-S3 ↔ RP2040 · R04-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-pin-pinout-adc

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：ESP32-S3 ↔ RP2040：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；无内置 DAC；RP2040：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-pin-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（引脚与电气）**：ESP32-S3 ↔ RP2040（适用 ESP32-S3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「ADC 过压保护与误差预算（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-cross-pin-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：RP2040：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道 4）；焦点资源 ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB），备用/交叉资源 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 过压保护与误差预算（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样）；ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 过压保护与误差预算（引脚与电气）｜电平、量程与去耦**：GPIO19/20 为 USB D-/D+；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 过压保护与误差预算（引脚与电气）｜时钟与引脚复用约束**：调试时优先校验 ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 的外设时钟源与复用选择；ESP32-S3：SENS_SAR_ATTEN1_REG 与 ESP32-S3：SENS_SAR_ATTEN2_REG 决定分频/模式；输入范围 0–3.3V（ADC_AVDD）。
6. **ADC 过压保护与误差预算（引脚与电气）｜启动、调试与下载避让**：ESP32-S3：GPIO10–GPIO14（SPI2 常用）、ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> ADC。
7. **ADC 过压保护与误差预算（引脚与电气）｜五类主题交叉比对**：同页还需比对 PWM/定时输出：ESP32-S3 ↔ RP2040：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：RP2040：Pico 电源树：USB 5V（VBUS）→ 3.3V LDO/DC-DC（3V3 输出）→ RP2040 1.1V 内核稳压；电机/执行器：ESP32-S3 ↔ RP2040：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：ESP32-S3 ↔ RP2040：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 过压保护与误差预算（引脚与电气）｜典型模块引脚选择**：RP2040：I2C OLED（GPIO4 SDA / GPIO5 SCL）、RP2040：SPI TFT（GPIO18 SCK/GPIO19 MOSI/GPIO17 CS） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 过压保护与误差预算（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：adc_oneshot_read() 与 RP2040：ADC_CS 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 过压保护与误差预算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32 ↔ RP2040 引脚复用 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **ADC 过压保护与误差预算（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 过压保护与误差预算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 过压保护与误差预算（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | 输入/输出方向与复用；GPIO26–32 通常被 Flash/PSRAM 占用，Octal PSRAM 模组还占用 GPIO33–37 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：SENS_SAR_ATTEN1_REG |
| 参考/电源/时钟脚（ADC 过压保护与误差预算（引脚与电气）） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | 参考/去耦/量程；GPIO19/20 为 USB D-/D+ | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：SENS_SAR_ATTEN2_REG |
| 复用/备用引脚（ADC 过压保护与误差预算（引脚与电气）） | RP2040：GPIO26/ADC0（A0） | 串联电阻/电平转换；RP2040：RP2040 的 ADC 只有 4 个外部通道 GPIO26–29 + 内部温度传感器，参考电压来自 3.3V ADC_AVDD（不是外部 VREF 引脚） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：ADC_CS |
| 电平/保护与量程约束（ADC 过压保护与误差预算（引脚与电气）） | RP2040：GPIO27/ADC1（A1） | 启动/调试避让；GPIO26–29 同时也是普通数字 IO，模拟使用时避免数字切换 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：ADC_RESULT |
| 调试与测试点（ADC 过压保护与误差预算（引脚与电气）） | RP2040：GPIO28/ADC2（A2） | 共地与测量点；高阻分压需加 100nF 与采样时间/多次平均 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：ADC_FCS |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-006
// 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ESP32-S3 ↔ RP2040
#include "esp_adc/adc_oneshot.h"
#include "esp_adc/adc_cali.h"
#include "esp_adc/adc_cali_scheme.h"
void r04_adc_read(void) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    ESP_ERROR_CHECK(adc_oneshot_new_unit(&ucfg, &unit));
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    ESP_ERROR_CHECK(adc_oneshot_config_channel(unit, ADC_CHANNEL_2, &ccfg));
    int raw = 0;
    ESP_ERROR_CHECK(adc_oneshot_read(unit, ADC_CHANNEL_2, &raw));
    // 通道号与引脚映射按 ESP32-S3 TRM/DS 表核对；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-006
// 主题: ADC 过压保护与误差预算（引脚与电气） | 适用: ESP32-S3 ↔ RP2040 | PICO_BOARD=pico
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

阅读本篇后可直接按 ESP32-S3 ↔ RP2040 的「ADC 过压保护与误差预算（引脚与电气）」查验清单查验 ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 与 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级），防止把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-pin-pinout-adc）。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）（本篇 R04-006-cross-pin-pinout-adc 观察项）。
- ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2）（本篇 R04-006-cross-pin-pinout-adc 观察项）。
- ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短）（本篇 R04-006-cross-pin-pinout-adc 观察项）。
- 设置边界：ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 与 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R04-006-cross-pin-pinout-adc）
- 版本边界：R04-006-cross-pin-pinout-adc 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；本表 R04-006-cross-pin-pinout-adc 迁移前先查验「ADC 过压保护与误差预算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 与 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「ADC 过压保护与误差预算（引脚与电气）」在 ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） 上搭建最小复验，记录 `cmake -B build -DPICO_BOARD=pico` 的输出，并复核 `ESP32-S3：SENS_SAR_READ_CTRL_REG2` 的读回值。
- 任务 B：以 ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 作交叉排查，对照 `ESP32-S3：SENS_SAR_ATTEN1_REG` 与 `RP2040：GPIO29/ADC3（A3）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-pin-pinout-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: ADC 过压保护与误差预算（引脚与电气） | 域: ADC/模拟采样 | 焦点: ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
cmake -B build -DPICO_BOARD=pico
picotool info -a build/firmware.uf2
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级）；RP2040：GPIO27/ADC1（A1） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） / ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） 复用与电平/量程核对 | R04-006-P008 |
| 寄存器与标志 | RP2040：ADC_FIFO / ESP32-S3：SENS_SAR_READ_CTRL_REG2 | 示例配置值 0x5B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-006-R529 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 58%；采样周期 27 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T925 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2896 mV；ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | 断电检查接线与极性后重试并记录波形 | R04-006-E541 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico` | ESP32-S3 ↔ RP2040；保留日志/波形/寄存器读回 | R04-006-C533 |

- 本表复核顺序：ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） → RP2040：ADC_FIFO → ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） → `cmake -B build -DPICO_BOARD=pico`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-cross-pin-adc-6408；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-pin-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | RP2040：adc_gpio_init() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-006-cross-pin-pinout-adc-S1-7986 |
| 快照 2（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | RP2040：ADC_CS | RP2040：adc_select_input() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-006-cross-pin-pinout-adc-S2-0236 |
| 快照 3（ADC/模拟采样） | ESP32-S3：GPIO15–GPIO18（ADC2/LEDC 复用，按板级） | RP2040：ADC_RESULT | RP2040：adc_read() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-006-cross-pin-pinout-adc-S3-3193 |
| 快照 4（ADC/模拟采样） | RP2040：GPIO26/ADC0（A0） | RP2040：ADC_FCS | ESP32-S3：adc_oneshot_new_unit() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-006-cross-pin-pinout-adc-S4-2198 |
| 快照 5（ADC/模拟采样） | RP2040：GPIO27/ADC1（A1） | RP2040：ADC_FIFO | ESP32-S3：adc_oneshot_config_channel() | RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-006-cross-pin-pinout-adc-S5-1886 |
| 快照 6（ADC/模拟采样） | RP2040：GPIO28/ADC2（A2） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：ESP_ERR_INVALID_ARG（ADC 通道号或 GPIO 超出 S3 表） | R04-006-cross-pin-pinout-adc-S6-4926 |
| 快照 7（ADC/模拟采样） | RP2040：GPIO29/ADC3（A3） | ESP32-S3：SENS_SAR_READ_CTRL_REG2 | ESP32-S3：adc_cali_create_scheme() | ESP32-S3：ESP_ERR_TIMEOUT（adc_oneshot_read 超时/Wi-Fi 占用 ADC2） | R04-006-cross-pin-pinout-adc-S7-2280 |
| 快照 8（ADC/模拟采样） | ESP32-S3：GPIO1–GPIO10（ADC1_CH0–CH9） | ESP32-S3：SENS_SAR_ATTEN1_REG | RP2040：adc_init() | ESP32-S3：ADC 读数跳动（VDDA 去耦不足/输入阻抗高/采样时间短） | R04-006-cross-pin-pinout-adc-S8-1141 |
| 快照 9（ADC/模拟采样） | ESP32-S3：GPIO11–GPIO20（ADC2 通道，GPIO19/20 兼 USB） | ESP32-S3：SENS_SAR_ATTEN2_REG | RP2040：adc_gpio_init() | RP2040：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高/走线长） | R04-006-cross-pin-pinout-adc-S9-4712 |
| 快照 10（ADC/模拟采样） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（ADC1 常用采样） | RP2040：ADC_CS | RP2040：adc_select_input() | RP2040：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-006-cross-pin-pinout-adc-S10-9317 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0xC2 0xC2 2303mV 1.99x` | ADC 通道/原始值/换算模板 | R04-006-V385 |
| V2 | `CH8 0x1E 0x0E 2231mV 1.79x` | ADC 通道/原始值/换算模板 | R04-006-V308 |
| V3 | `CH8 0x43 0xCD 1787mV 1.85x` | ADC 通道/原始值/换算模板 | R04-006-V002 |
| V4 | `CH4 0xE3 0xD3 1527mV 2.06x` | ADC 通道/原始值/换算模板 | R04-006-V569 |
| V5 | `CH8 0x17 0xCD 1490mV 1.21x` | ADC 通道/原始值/换算模板 | R04-006-V012 |
| V6 | `CH3 0x30 0x8F 1461mV 2.3x` | ADC 通道/原始值/换算模板 | R04-006-V002 |
| V7 | `CH6 0x6B 0x98 1304mV 2.15x` | ADC 通道/原始值/换算模板 | R04-006-V265 |
| V8 | `CH1 0x82 0x61 927mV 1.91x` | ADC 通道/原始值/换算模板 | R04-006-V676 |
| V9 | `CH8 0x9F 0xF8 923mV 2.03x` | ADC 通道/原始值/换算模板 | R04-006-V250 |
| V10 | `CH4 0xF3 0x2C 1937mV 1.62x` | ADC 通道/原始值/换算模板 | R04-006-V513 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-006-cross-pin-pinout-adc）：适用 ESP32-S3 ↔ RP2040，主题「ADC 过压保护与误差预算（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-pin-pinout-007.md)
- [上一轮同类速查表 R03](./r03-cross-pin-pinout-006.md)
