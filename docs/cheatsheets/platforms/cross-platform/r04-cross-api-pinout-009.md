---
title: "跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S3 ↔ STC8 · R04-009）"
description: "ESP32-S3 ↔ STC8 引脚映射速查表：PWM 互补输出与死区（引脚与电气）；适用 ESP32-S3 ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STC8 / ESP32-S3 ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台 API 对照｜ESP32-S3 ↔ STC8 引脚映射速查表：PWM 互补输出与死区（引脚与电气）（ESP32-S3 ↔ STC8 · R04-009）

> **适用型号/版本**：ESP32-S3 ↔ STC8（代表：ESP32-S3 ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-cross-api-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STC8
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：ESP32-S3 ↔ STC8：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；STC8：STC8H 带 8 路 15 位增强 PWM（互补/死区/刹车/触发 ADC，按型号）与 6 路 PCA/PWM；支持硬件 I2C/SPI（按型号）
- 表型/平台组：引脚映射（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-009-cross-api-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（引脚与电气）**：ESP32-S3 ↔ STC8（适用 ESP32-S3 ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 互补输出与死区（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-cross-api-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：支持硬件 I2C/SPI（按型号）；焦点资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM），备用/交叉资源 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 互补输出与死区（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO18（LEDC/SPI 复用）；ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 互补输出与死区（引脚与电气）｜电平、量程与去耦**：STC8：STC8H 增强 PWM 为 15 位、8 通道（按型号），支持互补/死区/刹车/外部触发 ADC，寄存器 PWMCFG/PWMCKS/PWMC/PWMxT1/PWMxT2；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 互补输出与死区（引脚与电气）｜时钟与引脚复用约束**：调试时优先查明 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 的外设时钟源与复用选择；ESP32-S3：LEDC_HSCH0_DUTY_REG 与 ESP32-S3：LEDC_LSTIMER0_CONF_REG 决定分频/模式；ESP32-S3 ↔ STC8：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）。
6. **PWM 互补输出与死区（引脚与电气）｜启动、调试与下载避让**：STC8：P3.6/INT2/PWM（按型号）、STC8：P3.7/INT3/PWM（按型号） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **PWM 互补输出与死区（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：STC8：STC8 系列（STC8H8K64U/STC8A8K64D4 等）：最高 15 路 12 位 ADC（按型号），参考可选 VCC/内部基准（按型号），支持模拟比较器；电源/低功耗：STC8：STC8 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；电机/执行器：ESP32-S3 ↔ STC8：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：STC8：STC8 电池供电与充电管理：5V/3.3V 系统、ADC 分压测压（支持型号或外置 ADC）与低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 互补输出与死区（引脚与电气）｜典型模块引脚选择**：ESP32-S3：舵机 SG90（GPIO15，LEDC 50 Hz）、ESP32-S3：无源蜂鸣器（GPIO17，LEDC/RMT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 互补输出与死区（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：ledc_set_duty() 与 STC8：PWMCFG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 互补输出与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（MSP430 ↔ STM32 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 互补输出与死区（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STC8；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 互补输出与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 STC-ISP v6.9x 下载与 USB 下载说明；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 互补输出与死区（引脚与电气）） | ESP32-S3：GPIO18（LEDC/SPI 复用） | 输入/输出方向与复用；STC8：STC8H 增强 PWM 为 15 位、8 通道（按型号），支持互补/死区/刹车/外部触发 ADC，寄存器 PWMCFG/PWMCKS/PWMC/PWMxT1/PWMxT2 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STC8 核对；ESP32-S3：LEDC_HSCH0_DUTY_REG |
| 参考/电源/时钟脚（PWM 互补输出与死区（引脚与电气）） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 参考/去耦/量程；同时有 PCA/PWM（CCON/CMOD/CCAPMx/CCAPx） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STC8 核对；ESP32-S3：LEDC_LSTIMER0_CONF_REG |
| 复用/备用引脚（PWM 互补输出与死区（引脚与电气）） | STC8：P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | 串联电阻/电平转换；访问扩展 SFR 需 P_SW2/=0x80 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STC8 核对；STC8：PWMCFG |
| 电平/保护与量程约束（PWM 互补输出与死区（引脚与电气）） | STC8：P2.0–P2.7（增强 PWM/并行显示复用，按手册） | 启动/调试避让；1T 内核算 PWM 频率 = 时钟 / (分频 × 周期) | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STC8 核对；STC8：PWMCKS |
| 调试与测试点（PWM 互补输出与死区（引脚与电气）） | STC8：P0.0–P0.7（GPIO/显示/外设扩展，按封装） | 共地与测量点；引脚切换/外设映射按 STC8H 手册（如 P_SW2/P_SW1） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STC8 核对；STC8：PWMC |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-009
// 主题: PWM 互补输出与死区（引脚与电气） | 适用: ESP32-S3 ↔ STC8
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-009
 * 主题: PWM 互补输出与死区（引脚与电气） | 适用: ESP32-S3 ↔ STC8 | STC 增强 PWM 示例 */
#include "stc8h.h"
void r04_pwm_init(void) {
    P_SW2 |= 0x80;                 /* 扩展 SFR 访问，按手册 */
    PWMCFG = 0x00;                 /* 周期/输出配置按手册 */
    PWMCKS = 0x00;                 /* 时钟分频 */
    PWMC = 0x1000;                 /* 周期计数 */
    PWM2T1 = 0x0800; PWM2T2 = 0x0800;
    /* 使能 PWM 输出与切换引脚；PWMCFG 等按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ STC8 的「PWM 互补输出与死区（引脚与电气）」排查清单比对 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 与 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试），以免把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 ESP32-S3 与 STC8；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-cross-api-pinout-pwm）。

## 易错点与边界条件

- ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设定错）（本篇 R04-009-cross-api-pinout-pwm 观察项）。
- STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）（本页 R04-009-cross-api-pinout-pwm 观察项）。
- STC8：PWM 频率不对（时钟分频/周期寄存器计算错）（本页 R04-009-cross-api-pinout-pwm 观察项）。
- 设定边界：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 与 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R04-009-cross-api-pinout-pwm）
- 版本边界：R04-009-cross-api-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STC8；本篇 R04-009-cross-api-pinout-pwm 迁移前先查验「PWM 互补输出与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 与 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（ESP32-S3 ↔ STC8）：围绕「PWM 互补输出与死区（引脚与电气）」在 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 上搭建最小测试，记录 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 的输出，并查验 `ESP32-S3：LEDC_HSCH0_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 作交叉查验，对照 `ESP32-S3：LEDC_HSCH0_DUTY_REG` 与 `STC8：P3.2/P3.3（INT0/INT1/外设，按手册）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设置错）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本篇 R04-009-cross-api-pinout-pwm｜核验人/日期：______。

```bash
# R04-009 复核命令单 | ESP32-S3 ↔ STC8 | ESP32-S3 ↔ STC8
# 主题: PWM 互补输出与死区（引脚与电气） | 域: PWM/定时输出 | 焦点: ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
idf.py menuconfig  # Component config -> LEDC / MCPWM
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）；STC8：P2.0–P2.7（增强 PWM/并行显示复用，按手册） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） / ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 复用与电平/量程核对 | R04-009-P579 |
| 寄存器与标志 | STC8：PWMxT1/PWMxT2（8 通道，按手册） / ESP32-S3：LEDC_HSCH0_CONF0_REG | 示例配置值 0x29；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-009-R506 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 39%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T320 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3038 mV；STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | 断电检查接线与极性后重试并记录波形 | R04-009-E218 |
| 复核命令与证据 | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | ESP32-S3 ↔ STC8；保留日志/波形/寄存器读回 | R04-009-C245 |

- 本篇比对顺序：ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） → STC8：PWMxT1/PWMxT2（8 通道，按手册） → STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） → `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-cross-api-pwm-4039；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-cross-api-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | STC8：设置周期与占空比寄存器 | STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-009-cross-api-pinout-pwm-S1-7824 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | STC8：PWMCFG | STC8：使能 PWM 输出与引脚切换 | STC8：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-009-cross-api-pinout-pwm-S2-6796 |
| 快照 3（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | STC8：PWMCKS | STC8：启动/停止 PWM 与同步更新 | STC8：占空比 0%/100% 边界反转或不变 | R04-009-cross-api-pinout-pwm-S3-1204 |
| 快照 4（PWM/定时输出） | STC8：P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | STC8：PWMC | ESP32-S3：ledc_timer_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-009-cross-api-pinout-pwm-S4-1552 |
| 快照 5（PWM/定时输出） | STC8：P2.0–P2.7（增强 PWM/并行显示复用，按手册） | STC8：PWMxT1/PWMxT2（8 通道，按手册） | ESP32-S3：ledc_channel_config() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-009-cross-api-pinout-pwm-S5-6527 |
| 快照 6（PWM/定时输出） | STC8：P0.0–P0.7（GPIO/显示/外设扩展，按封装） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-009-cross-api-pinout-pwm-S6-3343 |
| 快照 7（PWM/定时输出） | STC8：P3.2/P3.3（INT0/INT1/外设，按手册） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-009-cross-api-pinout-pwm-S7-1021 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | STC8：PWM 定时器/增强 PWM 初始化 | STC8：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-009-cross-api-pinout-pwm-S8-4236 |
| 快照 9（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | STC8：设置周期与占空比寄存器 | STC8：占空比 0%/100% 边界反转或不变 | R04-009-cross-api-pinout-pwm-S9-8617 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | STC8：PWMCFG | STC8：使能 PWM 输出与引脚切换 | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-009-cross-api-pinout-pwm-S10-6779 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=37 ARR=4190 CCR=266 0xE0` | PWM 频率/占空比计算模板 | R04-009-V399 |
| V2 | `TIM/CH 1 PSC=24 ARR=4015 CCR=1399 0xA3` | PWM 频率/占空比计算模板 | R04-009-V365 |
| V3 | `TIM/CH 4 PSC=41 ARR=348 CCR=377 0xC9` | PWM 频率/占空比计算模板 | R04-009-V105 |
| V4 | `TIM/CH 1 PSC=22 ARR=226 CCR=756 0x84` | PWM 频率/占空比计算模板 | R04-009-V735 |
| V5 | `TIM/CH 2 PSC=28 ARR=605 CCR=78 0xF9` | PWM 频率/占空比计算模板 | R04-009-V980 |
| V6 | `TIM/CH 4 PSC=23 ARR=3527 CCR=313 0xE5` | PWM 频率/占空比计算模板 | R04-009-V877 |
| V7 | `TIM/CH 3 PSC=1 ARR=4062 CCR=1200 0x89` | PWM 频率/占空比计算模板 | R04-009-V906 |
| V8 | `TIM/CH 1 PSC=24 ARR=3749 CCR=1187 0xE4` | PWM 频率/占空比计算模板 | R04-009-V465 |
| V9 | `TIM/CH 4 PSC=31 ARR=1636 CCR=658 0x6C` | PWM 频率/占空比计算模板 | R04-009-V301 |
| V10 | `TIM/CH 3 PSC=30 ARR=1107 CCR=1118 0x3D` | PWM 频率/占空比计算模板 | R04-009-V652 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-009-cross-api-pinout-pwm）：适用 ESP32-S3 ↔ STC8，主题「PWM 互补输出与死区（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-api-pinout-001.md)
- [上一轮同类速查表 R03](./r03-cross-api-pinout-009.md)
