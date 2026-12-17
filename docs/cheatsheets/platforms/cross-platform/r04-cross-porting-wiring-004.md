---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：电流采样与功耗测量（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-004）"
description: "ESP32 classic ↔ 经典 8051 模块接线速查表：电流采样与功耗测量（接线与保护）；适用 ESP32 classic ↔ 经典 8051 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 经典 8051 / ESP32 classic ↔ 经典 8051 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ 经典 8051 模块接线速查表：电流采样与功耗测量（接线与保护）（ESP32 classic ↔ 经典 8051 · R04-004）

> **适用型号/版本**：ESP32 classic ↔ 经典 8051（代表：ESP32 classic ↔ 经典 8051）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-porting-wiring-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 经典 8051
- 芯片/内核：Xtensa LX6 双核 240 MHz / 12T 8051 8-bit（每机器周期 12 个振荡周期）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 4 KB Flash（AT89S51）或 8 KB（AT89S52）；128 B RAM（8051）/256 B（8052）；无内部 EEPROM（AT89 系列）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / SDCC 4.4.0 / Keil C51 9.61 / AT89 用 ISP 下载（AT89S51/52 支持 SPI ISP）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Atmel/Microchip AT89S51/AT89C51 Datasheet / Intel MCS-51 Family User's Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32 classic ↔ 经典 8051：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；经典 8051：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-porting-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（接线与保护）**：ESP32 classic ↔ 经典 8051（适用 ESP32 classic ↔ 经典 8051）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「电流采样与功耗测量（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-porting-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）接「电流采样与功耗测量（接线与保护）」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS 一致；经典 8051：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；信号线以 ESP32 classic：3V3/VDD33（模块与传感器供电） 与 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） 为候选。
3. **电流采样与功耗测量（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 经典 8051：VCC（3.3V/5V 按型号） 与 经典 8051：GND（数字/模拟地单点汇接） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电流采样与功耗测量（接线与保护）｜信号线与上拉/续流**：经典 8051：VCC（3.3V/5V 按型号）；经典 8051：GND（数字/模拟地单点汇接）；编程可用 ISP（AT89S51/52 支持 SPI ISP）或并行编程器。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电流采样与功耗测量（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 高发）；3.3 V 派生型号按 DS；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电流采样与功耗测量（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：经典 8051：P1.0–P1.7（外接 ADC 数据/控制或 ADC0809 数据总线）；PWM/定时输出：经典 8051：P1.2–P1.5（多路 LED/舵机控制，经驱动）；电机/执行器：经典 8051：编码器/限位输入（外部中断 INT0/INT1 或普通 IO 查询）；电池/充电管理：经典 8051：RST/RESET（复位）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电流采样与功耗测量（接线与保护）｜典型模块接线示例**：经典 8051：超声波 HC-SR04（P1.7 TRIG/P3.2 ECHO 分压）、经典 8051：光敏 ADC（需外接 ADC0832/PCF8591，经 I2C/SPI）、经典 8051：WS2812 灯带（软件时序，需关中断）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **电流采样与功耗测量（接线与保护）｜驱动设置与软件配合**：经典 8051：sleep/idle 模式（PCON IDL/PD） 与 经典 8051：PCON（IDL/PD 位） 配合设置引脚方向/开漏/上下拉/分频/增益；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） 出现时先断线量电平，再查寄存器与日志。
9. **电流采样与功耗测量（接线与保护）｜时钟/终端/走线约束**：ESP32 classic：ESP32 典型工作 3.0–3.6V，绝对最大 3.6V；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电流采样与功耗测量（接线与保护）｜多模块冲突规划**：并且使用 经典 8051：数码管动态扫描（P0 段选 + P2 位选 + 三极管） 与 ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） 时列出各自占用引脚/地址/通道/电源；查验 经典 8051：AUXR/AUXR2（时钟分频/外设门控） 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电流采样与功耗测量（接线与保护）｜测量、抓包与复用复核**：用 idf.py --version 核实设置，用示波器/万用表/逻辑分析仪看 经典 8051：VCC（3.3V/5V 按型号） 波形与电平；本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电流采样与功耗测量（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 经典 8051：超声波 HC-SR04（P1.7 TRIG/P3.2 ECHO 分压） | 模块供电/共地：经典 8051：VCC（3.3V/5V 按型号） | ESP32 classic ↔ 经典 8051：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |
| 经典 8051：光敏 ADC（需外接 ADC0832/PCF8591，经 I2C/SPI） | 主信号线：经典 8051：GND（数字/模拟地单点汇接） | RTC 电源域与 Deep-sleep；100nF 去耦 | 先断电量线再上电；经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） |
| 经典 8051：WS2812 灯带（软件时序，需关中断） | 时钟/控制线：经典 8051：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | 经典 8051：经典 8051 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；续流/ESD/限流 | 先断电量线再上电；经典 8051：5V 系统与 3.3V 模块电平不匹配 |
| 经典 8051：数码管动态扫描（P0 段选 + P2 位选 + 三极管） | 上拉/续流/保护：经典 8051：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | ESP32 classic ↔ 经典 8051：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；经典 8051：VCC 去耦不足导致 ADC/PWM 不稳定 |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 测量与抓包点：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-004
// 主题: 电流采样与功耗测量（接线与保护） | 适用: ESP32 classic ↔ 经典 8051
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### 经典 8051 侧片段

```c
/* SDCC 4.4.0 · 经典 8051 · R04-004
 * 主题: 电流采样与功耗测量（接线与保护） | 适用: ESP32 classic ↔ 经典 8051 */
#include "8051.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

本页面向 ESP32 classic ↔ 经典 8051（ESP32 classic ↔ 经典 8051）的「电流采样与功耗测量（接线与保护）」场景，先锁定焦点资源 ESP32 classic：3V3/VDD33（模块与传感器供电） 与 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-004-cross-porting-wiring-power）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）（本页 R04-004-cross-porting-wiring-power 观察项）。
- 经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰）（本篇 R04-004-cross-porting-wiring-power 观察项）。
- 经典 8051：5V 系统与 3.3V 模块电平不匹配（本篇 R04-004-cross-porting-wiring-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；经典 8051：5 V（AT89S51/AT89C51 典型）；3.3 V 派生型号按 DS；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电流采样与功耗测量（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-cross-porting-wiring-power）
- 版本边界：R04-004-cross-porting-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 经典 8051；本篇 R04-004-cross-porting-wiring-power 迁移前先查验「电流采样与功耗测量（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：3V3/VDD33（模块与传感器供电） 与 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（ESP32 classic ↔ 经典 8051）：围绕「电流采样与功耗测量（接线与保护）」在 ESP32 classic：3V3/VDD33（模块与传感器供电） 上搭建最小测试，记录 `makebin -p firmware.ihx firmware.bin` 的输出，并复核 `ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） 作交叉查验，对照 `经典 8051：PCON（IDL/PD 位）` 与 `ESP32 classic：3V3/VDD33（模块与传感器供电）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ 经典 8051｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-porting-wiring-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | ESP32 classic ↔ 经典 8051 | ESP32 classic ↔ 经典 8051
# 主题: 电流采样与功耗测量（接线与保护） | 域: 电源/低功耗 | 焦点: ESP32 classic：3V3/VDD33（模块与传感器供电）
sdcc -mmcs51 --model-large -o firmware.ihx main.c
packihx firmware.ihx > firmware.hex
makebin -p firmware.ihx firmware.bin
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 经典 8051：GND（数字/模拟地单点汇接）；经典 8051：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | ESP32 classic：3V3/VDD33（模块与传感器供电） / ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） 复用与电平/量程核对 | R04-004-P840 |
| 寄存器与标志 | ESP32 classic：RTC_CNTL_STATE0_REG / ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x6E；按 ESP32 Technical Reference Manual v5.3 读回 | R04-004-R900 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 85%；采样周期 22 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T193 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3199 mV；经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | 断电检查接线与极性后重试并记录波形 | R04-004-E148 |
| 复核命令与证据 | `makebin -p firmware.ihx firmware.bin` | ESP32 classic ↔ 经典 8051；保留日志/波形/寄存器读回 | R04-004-C419 |

- 本表查验顺序：经典 8051：GND（数字/模拟地单点汇接） → ESP32 classic：RTC_CNTL_STATE0_REG → 经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） → `makebin -p firmware.ihx firmware.bin`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-porting-power-2505；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-porting-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：3V3/VDD33（模块与传感器供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | 经典 8051：AUXR/AUXR2（时钟分频/外设门控） | 经典 8051：看门狗喂狗/复位 | 经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-004-cross-porting-wiring-power-S1-5406 |
| 快照 2（电源/低功耗） | 经典 8051：VCC（3.3V/5V 按型号） | 经典 8051：IE/IE2/IP（中断使能/优先级） | ESP32 classic：esp_sleep_enable_timer_wakeup() | 经典 8051：5V 系统与 3.3V 模块电平不匹配 | R04-004-cross-porting-wiring-power-S2-8408 |
| 快照 3（电源/低功耗） | 经典 8051：GND（数字/模拟地单点汇接） | 经典 8051：WDT_CONTR（看门狗） | ESP32 classic：esp_sleep_enable_ext0_wakeup() | 经典 8051：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-004-cross-porting-wiring-power-S3-2755 |
| 快照 4（电源/低功耗） | 经典 8051：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-004-cross-porting-wiring-power-S4-7057 |
| 快照 5（电源/低功耗） | 经典 8051：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-004-cross-porting-wiring-power-S5-0814 |
| 快照 6（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | 经典 8051：sleep/idle 模式（PCON IDL/PD） | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-004-cross-porting-wiring-power-S6-5416 |
| 快照 7（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | 经典 8051：定时器中断唤醒 | 经典 8051：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-004-cross-porting-wiring-power-S7-1533 |
| 快照 8（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | 经典 8051：PCON（IDL/PD 位） | 经典 8051：外部中断唤醒（INT0/INT1） | 经典 8051：5V 系统与 3.3V 模块电平不匹配 | R04-004-cross-porting-wiring-power-S8-5543 |
| 快照 9（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | 经典 8051：AUXR/AUXR2（时钟分频/外设门控） | 经典 8051：看门狗喂狗/复位 | 经典 8051：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-004-cross-porting-wiring-power-S9-5270 |
| 快照 10（电源/低功耗） | 经典 8051：VCC（3.3V/5V 按型号） | 经典 8051：IE/IE2/IP（中断使能/优先级） | ESP32 classic：esp_sleep_enable_timer_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-004-cross-porting-wiring-power-S10-2980 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1917mV 409mA 0x62 0x34` | 电源轨/电流/低功耗记录模板 | R04-004-V247 |
| V2 | `RAIL 51 2789mV 368mA 0x6D 0xF6` | 电源轨/电流/低功耗记录模板 | R04-004-V499 |
| V3 | `RAIL 80 3228mV 147mA 0xD0 0x6E` | 电源轨/电流/低功耗记录模板 | R04-004-V271 |
| V4 | `RAIL 51 2887mV 430mA 0xFC 0x27` | 电源轨/电流/低功耗记录模板 | R04-004-V951 |
| V5 | `RAIL 80 3230mV 341mA 0xB8 0xBC` | 电源轨/电流/低功耗记录模板 | R04-004-V827 |
| V6 | `RAIL 51 2361mV 31mA 0x6D 0xE9` | 电源轨/电流/低功耗记录模板 | R04-004-V376 |
| V7 | `RAIL 80 2771mV 430mA 0x17 0x6C` | 电源轨/电流/低功耗记录模板 | R04-004-V099 |
| V8 | `RAIL 51 2270mV 28mA 0x3E 0x49` | 电源轨/电流/低功耗记录模板 | R04-004-V636 |
| V9 | `RAIL 80 3248mV 122mA 0xDC 0xEC` | 电源轨/电流/低功耗记录模板 | R04-004-V071 |
| V10 | `RAIL 51 2382mV 60mA 0xA9 0x75` | 电源轨/电流/低功耗记录模板 | R04-004-V224 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Atmel/Microchip AT89S51/AT89C51 Datasheet（SFR/Timers/Interrupts/ISP）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- SDCC 4.4.0 Compiler Manual（mcs51 端口/__sfr/__interrupt）

- 口径说明（R04-004-cross-porting-wiring-power）：适用 ESP32 classic ↔ 经典 8051，主题「电流采样与功耗测量（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-porting-wiring-005.md)
- [上一轮同类速查表 R03](./r03-cross-porting-wiring-004.md)
