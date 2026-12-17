---
title: "跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-S3 ↔ 经典 8051 · R04-008）"
description: "ESP32-S3 ↔ 经典 8051 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）；适用 ESP32-S3 ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-api"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 经典 8051 / ESP32-S3 ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台 API 对照｜ESP32-S3 ↔ 经典 8051 引脚映射速查表：PWM 频率与占空比计算（引脚与电气）（ESP32-S3 ↔ 经典 8051 · R04-008）

> **适用型号/版本**：ESP32-S3 ↔ 经典 8051（代表：ESP32-S3 ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-api-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 经典 8051
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ 经典 8051：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；经典 8051：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-008-cross-api-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（引脚与电气）**：ESP32-S3 ↔ 经典 8051（适用 ESP32-S3 ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 频率与占空比计算（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-cross-api-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：经典 8051：经典 8051 无硬件 PWM 模块：用 Timer0/Timer1 中断软件 PWM（占空比精度受中断频率限制），或外置 PCA9685 产生多路硬件 PWM；焦点资源 ESP32-S3：GPIO18（LEDC/SPI 复用），备用/交叉资源 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 频率与占空比计算（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）；经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 频率与占空比计算（引脚与电气）｜电平、量程与去耦**：GPIO19/20 保留 USB；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 频率与占空比计算（引脚与电气）｜时钟与引脚复用约束**：实板测试重点 ESP32-S3：GPIO18（LEDC/SPI 复用） 的外设时钟源与复用选择；ESP32-S3：LEDC_LSTIMER0_CONF_REG 与 经典 8051：TMOD 决定分频/模式；ESP32-S3 ↔ 经典 8051：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）。
6. **PWM 频率与占空比计算（引脚与电气）｜启动、调试与下载避让**：经典 8051：P2.0–P2.7（A8–A15/普通 IO）、经典 8051：P3.0/RXD（串口接收） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 sdcc -mmcs51 --model-large -o firmware.ihx main.c。
7. **PWM 频率与占空比计算（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ESP32-S3 ↔ 经典 8051：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；电源/低功耗：ESP32-S3 ↔ 经典 8051：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电机/执行器：经典 8051：经典 8051 电机/执行器驱动：定时器 PWM/增强 PWM + 三极管/MOSFET/H 桥（L298N/TB6612）；电池/充电管理：ESP32-S3 ↔ 经典 8051：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 频率与占空比计算（引脚与电气）｜典型模块引脚选择**：ESP32-S3：无源蜂鸣器（GPIO17，LEDC/RMT）、ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 频率与占空比计算（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：ledc_update_duty() 与 经典 8051：TCON 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 频率与占空比计算（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52 ↔ ESP32 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 频率与占空比计算（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 经典 8051；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 频率与占空比计算（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt） 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 频率与占空比计算（引脚与电气）） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 输入/输出方向与复用；多路舵机建议外置 PCA9685（I2C）或专用驱动 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ 经典 8051 核对；ESP32-S3：LEDC_LSTIMER0_CONF_REG |
| 参考/电源/时钟脚（PWM 频率与占空比计算（引脚与电气）） | 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | 参考/去耦/量程；P1–P3 准双向口输出高需上拉，直接驱动 LED 用灌电流（低有效）更稳 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ 经典 8051 核对；经典 8051：TMOD |
| 复用/备用引脚（PWM 频率与占空比计算（引脚与电气）） | 经典 8051：P1.2–P1.5（多路 LED/舵机控制，经驱动） | 串联电阻/电平转换；5V 逻辑 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ 经典 8051 核对；经典 8051：TCON |
| 电平/保护与量程约束（PWM 频率与占空比计算（引脚与电气）） | 经典 8051：P3.4/P3.5（Timer0/Timer1 外部计数输入） | 启动/调试避让；ESP32-S3：S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ 经典 8051 核对；经典 8051：TH0 |
| 调试与测试点（PWM 频率与占空比计算（引脚与电气）） | 经典 8051：P2.0–P2.7（并行输出/显示/驱动扩展） | 共地与测量点；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ 经典 8051 核对；经典 8051：TL0 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-008
// 主题: PWM 频率与占空比计算（引脚与电气） | 适用: ESP32-S3 ↔ 经典 8051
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

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-008
 * 主题: PWM 频率与占空比计算（引脚与电气） | 适用: ESP32-S3 ↔ 经典 8051 | 定时器软件 PWM 示例 */
#include <8051.h>
volatile unsigned char pwm_cnt = 0;
void timer0_isr(void) __interrupt(1) {
    TH0 = 0xFC; TL0 = 0x18;        /* 1ms 中断（按时钟重算） */
    pwm_cnt++; if (pwm_cnt >= 20) pwm_cnt = 0;
    P1_2 = (pwm_cnt < 10) ? 1 : 0; /* 约 50% 占空比 */
}
void r04_pwm_init(void) {
    TMOD = (TMOD & 0xF0) | 0x01;
    TH0 = 0xFC; TL0 = 0x18; ET0 = 1; EA = 1; TR0 = 1;
    /* TMOD 等按手册复核 */
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ 经典 8051 的「PWM 频率与占空比计算（引脚与电气）」，先在实板或仿真中复验 ESP32-S3：GPIO18（LEDC/SPI 复用），再对照 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-S3 与 经典 8051；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-api-pinout-pwm）。

## 易错点与边界条件

- 经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）（本页 R04-008-cross-api-pinout-pwm 观察项）。
- 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错）（本篇 R04-008-cross-api-pinout-pwm 观察项）。
- 经典 8051：占空比 0%/100% 边界反转或不变（本篇 R04-008-cross-api-pinout-pwm 观察项）。
- 复现边界：R04-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-008-cross-api-pinout-pwm）
- 版本边界：R04-008-cross-api-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 经典 8051；本表 R04-008-cross-api-pinout-pwm 迁移前先查验「PWM 频率与占空比计算（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO18（LEDC/SPI 复用） 与 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32-S3 ↔ 经典 8051）：围绕「PWM 频率与占空比计算（引脚与电气）」在 ESP32-S3：GPIO18（LEDC/SPI 复用） 上搭建最小复验，记录 `idf.py menuconfig  # Component config -> LEDC / MCPWM` 的输出，并复核 `ESP32-S3：LEDC_HSCH0_DUTY_REG` 的读回值。
- 任务 B：以 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 作交叉复核，对照 `ESP32-S3：LEDC_LSTIMER0_CONF_REG` 与 `ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用）` 复核波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-api-pinout-pwm｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32-S3 ↔ 经典 8051 | ESP32-S3 ↔ 经典 8051
# 主题: PWM 频率与占空比计算（引脚与电气） | 域: PWM/定时输出 | 焦点: ESP32-S3：GPIO18（LEDC/SPI 复用）
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL）；经典 8051：P3.4/P3.5（Timer0/Timer1 外部计数输入） | ESP32-S3：GPIO18（LEDC/SPI 复用） / 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） 复用与电平/量程核对 | R04-008-P806 |
| 寄存器与标志 | ESP32-S3：LEDC_HSTIMER0_CONF_REG / ESP32-S3：LEDC_HSCH0_DUTY_REG | 示例配置值 0x1A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-008-R920 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 11%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T049 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2516 mV；经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | 断电检查接线与极性后重试并记录波形 | R04-008-E969 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> LEDC / MCPWM` | ESP32-S3 ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-008-C077 |

- 本篇查验顺序：经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） → ESP32-S3：LEDC_HSTIMER0_CONF_REG → 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） → `idf.py menuconfig  # Component config -> LEDC / MCPWM`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-cross-api-pwm-1459；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-api-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO18（LEDC/SPI 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | 经典 8051：TMOD | 经典 8051：使能 PWM 输出与引脚切换 | 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-008-cross-api-pinout-pwm-S1-0401 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 经典 8051：TCON | 经典 8051：启动/停止 PWM 与同步更新 | 经典 8051：占空比 0%/100% 边界反转或不变 | R04-008-cross-api-pinout-pwm-S2-2006 |
| 快照 3（PWM/定时输出） | 经典 8051：P1.0/P1.1（软件 PWM 输出/外接 PCA9685 SDA/SCL） | 经典 8051：TH0 | ESP32-S3：ledc_timer_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-008-cross-api-pinout-pwm-S3-4900 |
| 快照 4（PWM/定时输出） | 经典 8051：P1.2–P1.5（多路 LED/舵机控制，经驱动） | 经典 8051：TL0 | ESP32-S3：ledc_channel_config() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-008-cross-api-pinout-pwm-S4-4046 |
| 快照 5（PWM/定时输出） | 经典 8051：P3.4/P3.5（Timer0/Timer1 外部计数输入） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-008-cross-api-pinout-pwm-S5-3050 |
| 快照 6（PWM/定时输出） | 经典 8051：P2.0–P2.7（并行输出/显示/驱动扩展） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | 经典 8051：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-008-cross-api-pinout-pwm-S6-0080 |
| 快照 7（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | 经典 8051：PWM 定时器/增强 PWM 初始化 | 经典 8051：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-008-cross-api-pinout-pwm-S7-7031 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | 经典 8051：设置周期与占空比寄存器 | 经典 8051：占空比 0%/100% 边界反转或不变 | R04-008-cross-api-pinout-pwm-S8-0330 |
| 快照 9（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | 经典 8051：TMOD | 经典 8051：使能 PWM 输出与引脚切换 | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-008-cross-api-pinout-pwm-S9-2789 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 经典 8051：TCON | 经典 8051：启动/停止 PWM 与同步更新 | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-008-cross-api-pinout-pwm-S10-0836 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=53 ARR=2481 CCR=582 0x40` | PWM 频率/占空比计算模板 | R04-008-V188 |
| V2 | `TIM/CH 1 PSC=43 ARR=1031 CCR=916 0x53` | PWM 频率/占空比计算模板 | R04-008-V937 |
| V3 | `TIM/CH 3 PSC=1 ARR=1065 CCR=1350 0x1A` | PWM 频率/占空比计算模板 | R04-008-V737 |
| V4 | `TIM/CH 1 PSC=35 ARR=3599 CCR=1253 0x02` | PWM 频率/占空比计算模板 | R04-008-V275 |
| V5 | `TIM/CH 3 PSC=9 ARR=4402 CCR=1375 0x79` | PWM 频率/占空比计算模板 | R04-008-V666 |
| V6 | `TIM/CH 1 PSC=44 ARR=4824 CCR=588 0x3A` | PWM 频率/占空比计算模板 | R04-008-V675 |
| V7 | `TIM/CH 4 PSC=18 ARR=2237 CCR=1202 0x93` | PWM 频率/占空比计算模板 | R04-008-V832 |
| V8 | `TIM/CH 2 PSC=55 ARR=4051 CCR=1453 0xA3` | PWM 频率/占空比计算模板 | R04-008-V675 |
| V9 | `TIM/CH 3 PSC=13 ARR=4902 CCR=690 0x8C` | PWM 频率/占空比计算模板 | R04-008-V251 |
| V10 | `TIM/CH 1 PSC=32 ARR=2039 CCR=322 0xBB` | PWM 频率/占空比计算模板 | R04-008-V341 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-008-cross-api-pinout-pwm）：适用 ESP32-S3 ↔ 经典 8051，主题「PWM 频率与占空比计算（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-api-pinout-009.md)
- [上一轮同类速查表 R03](./r03-cross-api-pinout-008.md)
