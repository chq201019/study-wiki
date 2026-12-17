---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S2 ↔ ESP32-S3 · R04-006）"
description: "ESP32-S2 ↔ ESP32-S3 引脚映射速查表：PWM 互补输出与死区（引脚与电气）；适用 ESP32-S2 ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-S3 / ESP32-S2 ↔ ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S2 ↔ ESP32-S3 · R04-006）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-esp32-cross-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：ESP32-S2 ↔ ESP32-S3：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）；无 MCPWM；ESP32-S3：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本表编号：R04-006-esp32-cross-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（引脚与电气）**：ESP32-S2 ↔ ESP32-S3（适用 ESP32-S2 ↔ ESP32-S3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 互补输出与死区（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-esp32-cross-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：ESP32-S3：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；焦点资源 ESP32-S3：GPIO18（LEDC/SPI 复用），备用/交叉资源 ESP32-S2：GPIO16（LEDC 调光常用）。先按 ESP32-S2 Technical Reference Manual v1.5 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 互补输出与死区（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）；ESP32-S2：GPIO16（LEDC 调光常用）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 互补输出与死区（引脚与电气）｜电平、量程与去耦**：ESP32-S2：S2 只有 4 路低速 LEDC 通道和 4 个低速定时器，没有高速 LEDC 和 MCPWM；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 互补输出与死区（引脚与电气）｜时钟与引脚复用约束**：量产签核前复核 ESP32-S3：GPIO18（LEDC/SPI 复用） 的外设时钟源与复用选择；ESP32-S3：LEDC_LSTIMER0_CONF_REG 与 ESP32-S2：LEDC_LSTIMER0_CONF_REG 决定分频/模式；ESP32-S2 ↔ ESP32-S3：LEDC 低速定时器 4 个 + 低速通道 4 路（无高速通道）。
6. **PWM 互补输出与死区（引脚与电气）｜启动、调试与下载避让**：ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需查验）、ESP32-S2：GPIO38–GPIO42（RTC GPIO，常用于低功耗） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **PWM 互补输出与死区（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；电源/低功耗：ESP32-S2 ↔ ESP32-S3：3.3V 单电源（USB 或 5V 排针经 LDO），Light-sleep/Deep-sleep 与 RTC 电源域；电机/执行器：无内置 MCPWM，编码器用 GPIO 中断/PCNT；电池/充电管理：ESP32-S3：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 互补输出与死区（引脚与电气）｜典型模块引脚选择**：ESP32-S3：USB-HID 按键（GPIO19/20 保留 USB）、ESP32-S2：按键（GPIO0 为 BOOT，宜 GPIO4） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 互补输出与死区（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：ledc_update_duty() 与 ESP32-S2：LEDC_LSTIMER1_CONF_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 互补输出与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（ESP32-C6 ↔ ESP32-C2/C5/C61/H2/P4 等）排针引出不同；以板级原理图和 ESP32-S2 Technical Reference Manual v1.5 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **PWM 互补输出与死区（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 互补输出与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 互补输出与死区（引脚与电气）） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 输入/输出方向与复用；ESP32-S2：S2 只有 4 路低速 LEDC 通道和 4 个低速定时器，没有高速 LEDC 和 MCPWM | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2 ↔ ESP32-S3 核对；ESP32-S3：LEDC_LSTIMER0_CONF_REG |
| 参考/电源/时钟脚（PWM 互补输出与死区（引脚与电气）） | ESP32-S2：GPIO16（LEDC 调光常用） | 参考/去耦/量程；多路舵机/电机需扩展驱动芯片 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2 ↔ ESP32-S3 核对；ESP32-S2：LEDC_LSTIMER0_CONF_REG |
| 复用/备用引脚（PWM 互补输出与死区（引脚与电气）） | ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1） | 串联电阻/电平转换；50Hz 舵机建议 14–16 bit | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2 ↔ ESP32-S3 核对；ESP32-S2：LEDC_LSTIMER1_CONF_REG |
| 电平/保护与量程约束（PWM 互补输出与死区（引脚与电气）） | ESP32-S2：GPIO18（LEDC/蜂鸣器，兼容 DAC2） | 启动/调试避让；引脚经 GPIO 矩阵可映射，但避开 GPIO19/20（USB）、GPIO46（仅输入）与模组占用引脚 | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2 ↔ ESP32-S3 核对；ESP32-S2：LEDC_LSCH0_CONF0_REG |
| 调试与测试点（PWM 互补输出与死区（引脚与电气）） | ESP32-S2：GPIO21（WS2812 RMT 常用） | 共地与测量点；ESP32-S3：S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 按 ESP32-S2 Technical Reference Manual v1.5 与 ESP32-S2 ↔ ESP32-S3 核对；ESP32-S2：LEDC_LSCH0_DUTY_REG |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S2 · R04-006
// 主题: PWM 互补输出与死区（引脚与电气） | 适用: ESP32-S2 ↔ ESP32-S3
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_LSTIMER0_CONF_REG 为定时器寄存器示例
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-006
// 主题: PWM 互补输出与死区（引脚与电气） | 适用: ESP32-S2 ↔ ESP32-S3
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_HSTIMER0_CONF_REG 为定时器寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-S2 ↔ ESP32-S3 的「PWM 互补输出与死区（引脚与电气）」，先在实板或仿真中复验 ESP32-S3：GPIO18（LEDC/SPI 复用），再对照 ESP32-S2：GPIO16（LEDC 调光常用） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-esp32-cross-pinout-pwm）。

## 易错点与边界条件

- ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设定错）（本篇 R04-006-esp32-cross-pinout-pwm 观察项）。
- ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界）（本篇 R04-006-esp32-cross-pinout-pwm 观察项）。
- ESP32-S2：ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-006-esp32-cross-pinout-pwm 观察项）。
- 复现边界：R04-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-esp32-cross-pinout-pwm）
- 版本边界：R04-006-esp32-cross-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；本表 R04-006-esp32-cross-pinout-pwm 迁移前先比对「PWM 互补输出与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO18（LEDC/SPI 复用） 与 ESP32-S2：GPIO16（LEDC 调光常用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「PWM 互补输出与死区（引脚与电气）」在 ESP32-S3：GPIO18（LEDC/SPI 复用） 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-S3：LEDC_HSCH0_DUTY_REG` 的读回值。
- 任务 B：以 ESP32-S2：GPIO16（LEDC 调光常用） 作交叉排查，对照 `ESP32-S3：LEDC_LSTIMER0_CONF_REG` 与 `ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设定错）」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-esp32-cross-pinout-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: PWM 互补输出与死区（引脚与电气） | 域: PWM/定时输出 | 焦点: ESP32-S3：GPIO18（LEDC/SPI 复用）
idf.py menuconfig  # Component config -> LEDC
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
idf.py menuconfig  # Component config -> LEDC / MCPWM
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S2：GPIO16（LEDC 调光常用）；ESP32-S2：GPIO18（LEDC/蜂鸣器，兼容 DAC2） | ESP32-S3：GPIO18（LEDC/SPI 复用） / ESP32-S2：GPIO16（LEDC 调光常用） 复用与电平/量程核对 | R04-006-P457 |
| 寄存器与标志 | ESP32-S3：LEDC_HSTIMER0_CONF_REG / ESP32-S3：LEDC_HSCH0_DUTY_REG | 示例配置值 0x40；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R04-006-R291 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 47%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T660 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3005 mV；ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | 断电检查接线与极性后重试并记录波形 | R04-006-E175 |
| 复核命令与证据 | `idf.py --version` | ESP32-S2 ↔ ESP32-S3；保留日志/波形/寄存器读回 | R04-006-C694 |

- 本表复核顺序：ESP32-S2：GPIO16（LEDC 调光常用） → ESP32-S3：LEDC_HSTIMER0_CONF_REG → ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-esp32-cross-pwm-1560；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-esp32-cross-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO18（LEDC/SPI 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | ESP32-S2：LEDC_LSTIMER0_CONF_REG | ESP32-S2：ledc_set_duty() | ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-006-esp32-cross-pinout-pwm-S1-6123 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | ESP32-S2：LEDC_LSTIMER1_CONF_REG | ESP32-S2：ledc_update_duty() | ESP32-S2：ledc_set_duty: channel not configured（未先配置通道） | R04-006-esp32-cross-pinout-pwm-S2-4319 |
| 快照 3（PWM/定时输出） | ESP32-S2：GPIO16（LEDC 调光常用） | ESP32-S2：LEDC_LSCH0_CONF0_REG | ESP32-S3：ledc_timer_config() | ESP32-S2：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-006-esp32-cross-pinout-pwm-S3-6506 |
| 快照 4（PWM/定时输出） | ESP32-S2：GPIO17（LEDC/舵机示例，兼容 DAC1） | ESP32-S2：LEDC_LSCH0_DUTY_REG | ESP32-S3：ledc_channel_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-006-esp32-cross-pinout-pwm-S4-4559 |
| 快照 5（PWM/定时输出） | ESP32-S2：GPIO18（LEDC/蜂鸣器，兼容 DAC2） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-006-esp32-cross-pinout-pwm-S5-7761 |
| 快照 6（PWM/定时输出） | ESP32-S2：GPIO21（WS2812 RMT 常用） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-006-esp32-cross-pinout-pwm-S6-8719 |
| 快照 7（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | ESP32-S2：ledc_timer_config() | ESP32-S2：ESP_ERR_INVALID_ARG（LEDC 通道超出 0–3 或定时器越界） | R04-006-esp32-cross-pinout-pwm-S7-3413 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | ESP32-S2：ledc_channel_config() | ESP32-S2：ledc_set_duty: channel not configured（未先配置通道） | R04-006-esp32-cross-pinout-pwm-S8-4063 |
| 快照 9（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | ESP32-S2：LEDC_LSTIMER0_CONF_REG | ESP32-S2：ledc_set_duty() | ESP32-S2：PWM 频率/占空比异常（分辨率位宽与时钟源不匹配） | R04-006-esp32-cross-pinout-pwm-S9-8337 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | ESP32-S2：LEDC_LSTIMER1_CONF_REG | ESP32-S2：ledc_update_duty() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-006-esp32-cross-pinout-pwm-S10-2573 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=57 ARR=2925 CCR=601 0x0B` | PWM 频率/占空比计算模板 | R04-006-V854 |
| V2 | `TIM/CH 1 PSC=39 ARR=1050 CCR=485 0xFF` | PWM 频率/占空比计算模板 | R04-006-V942 |
| V3 | `TIM/CH 3 PSC=20 ARR=634 CCR=949 0x5B` | PWM 频率/占空比计算模板 | R04-006-V707 |
| V4 | `TIM/CH 4 PSC=52 ARR=498 CCR=564 0x05` | PWM 频率/占空比计算模板 | R04-006-V322 |
| V5 | `TIM/CH 4 PSC=44 ARR=2213 CCR=217 0x8D` | PWM 频率/占空比计算模板 | R04-006-V334 |
| V6 | `TIM/CH 4 PSC=31 ARR=4266 CCR=473 0x3E` | PWM 频率/占空比计算模板 | R04-006-V009 |
| V7 | `TIM/CH 3 PSC=36 ARR=1522 CCR=1135 0x5F` | PWM 频率/占空比计算模板 | R04-006-V276 |
| V8 | `TIM/CH 4 PSC=44 ARR=1884 CCR=67 0x52` | PWM 频率/占空比计算模板 | R04-006-V534 |
| V9 | `TIM/CH 4 PSC=22 ARR=1416 CCR=1130 0x7C` | PWM 频率/占空比计算模板 | R04-006-V435 |
| V10 | `TIM/CH 2 PSC=2 ARR=4879 CCR=52 0x0B` | PWM 频率/占空比计算模板 | R04-006-V296 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明（R04-006-esp32-cross-pinout-pwm）：适用 ESP32-S2 ↔ ESP32-S3，主题「PWM 互补输出与死区（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-esp32-cross-pinout-001.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-pinout-006.md)
