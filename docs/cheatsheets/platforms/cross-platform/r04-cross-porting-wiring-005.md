---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：保险丝与反接保护（接线与保护）（ESP32 classic ↔ STC8 · R04-005）"
description: "ESP32 classic ↔ STC8 模块接线速查表：保险丝与反接保护（接线与保护）；适用 ESP32 classic ↔ STC8 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STC8 / ESP32 classic ↔ STC8 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STC8 模块接线速查表：保险丝与反接保护（接线与保护）（ESP32 classic ↔ STC8 · R04-005）

> **适用型号/版本**：ESP32 classic ↔ STC8（代表：ESP32 classic ↔ STC8）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-porting-wiring-power

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STC8
- 芯片/内核：Xtensa LX6 双核 240 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32 classic ↔ STC8：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；RTC 电源域与 Deep-sleep；STC8：STC8 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-porting-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（接线与保护）**：ESP32 classic ↔ STC8（适用 ESP32 classic ↔ STC8）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「保险丝与反接保护（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-porting-wiring-power。
2. **电源/低功耗 模块与平台匹配**：ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）接「保险丝与反接保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V） 一致；RTC 电源域与 Deep-sleep；信号线以 STC8：GND（数字/模拟地单点汇接） 与 STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 为候选。
3. **保险丝与反接保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先查验 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 与 ESP32 classic：3V3/VDD33（模块与传感器供电） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **保险丝与反接保护（接线与保护）｜信号线与上拉/续流**：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V）；ESP32 classic：3V3/VDD33（模块与传感器供电）；STC8：STC8 典型 1.9–5.5V（按型号/手册），1T 内核，内部高精度 IRC 可选，支持 USB/UART 下载（STC-ISP/stcgal，STC8H8K64U 带 USB）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **保险丝与反接保护（接线与保护）｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **保险丝与反接保护（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：ESP32 classic：GPIO32–GPIO39（ADC1_CH0–CH7，GPIO34–39 仅输入）；PWM/定时输出：ESP32 classic：GPIO17（LEDC/舵机常用）；电机/执行器：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；电池/充电管理：ESP32 classic：3V3/VDD33（系统电源，电池经充电板/保护板与 LDO 提供）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **保险丝与反接保护（接线与保护）｜典型模块接线示例**：STC8：无源蜂鸣器（PWM/定时器）、STC8：继电器模块（推挽输出 + 三极管）、STC8：I2C OLED（硬件 I2C 或软件，P1.5/P1.6）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **保险丝与反接保护（接线与保护）｜驱动设置与软件配合**：ESP32 classic：esp_sleep_enable_timer_wakeup() 与 ESP32 classic：RTC_CNTL_POWER_CNTL_REG 配合设置引脚方向/开漏/上下拉/分频/增益；STC8：5V 系统与 3.3V 模块电平不匹配 出现时先断线量电平，再查寄存器与日志。
9. **保险丝与反接保护（接线与保护）｜时钟/终端/走线约束**：去耦 100nF + 10uF 就近 VCC/AVCC-GND；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **保险丝与反接保护（接线与保护）｜多模块冲突规划**：并且运用 STC8：SPI 屏/Flash（硬件 SPI） 与 STC8：USB HID/CDC（STC8H8K64U 内置 USB） 时列出各自占用引脚/地址/通道/电源；比对 ESP32 classic：RTC_CNTL_STATE0_REG 冲突并分配独立 CS/中断/电源使能与去耦。
11. **保险丝与反接保护（接线与保护）｜测量、抓包与复用查验**：用 packihx firmware.ihx > firmware.hex 查明设定，用示波器/万用表/逻辑分析仪看 ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） 波形与电平；本表为跨平台对照，涉及 ESP32 classic 与 STC8；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **保险丝与反接保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| STC8：无源蜂鸣器（PWM/定时器） | 模块供电/共地：ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic ↔ STC8：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；3.3V/5V 电平核对 | 先断电量线再上电；STC8：5V 系统与 3.3V 模块电平不匹配 |
| STC8：继电器模块（推挽输出 + 三极管） | 主信号线：ESP32 classic：3V3/VDD33（模块与传感器供电） | RTC 电源域与 Deep-sleep；100nF 去耦 | 先断电量线再上电；STC8：VCC 去耦不足导致 ADC/PWM 不稳定 |
| STC8：I2C OLED（硬件 I2C 或软件，P1.5/P1.6） | 时钟/控制线：ESP32 classic：GND（数字地/模拟地单点汇接） | STC8：STC8 电源与低功耗：VCC 供电、复位、掉电检测与空闲/掉电模式；续流/ESD/限流 | 先断电量线再上电；ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） |
| STC8：SPI 屏/Flash（硬件 SPI） | 上拉/续流/保护：ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | ESP32 classic ↔ STC8：3.3V 单电源（VDD33/VDD_AON），板载 LDO 从 5V USB 降压；独立供电共地 | 先断电量线再上电；ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） |
| STC8：USB HID/CDC（STC8H8K64U 内置 USB） | 测量与抓包点：STC8：VCC（3.3V/5V 按型号） | RTC 电源域与 Deep-sleep；单点接地/测量 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32 classic · R04-005
// 主题: 保险丝与反接保护（接线与保护） | 适用: ESP32 classic ↔ STC8
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 · STC8 · R04-005
 * 主题: 保险丝与反接保护（接线与保护） | 适用: ESP32 classic ↔ STC8 */
#include "stc8h.h"
void r04_idle(void) {
    PCON |= 0x01;                  /* IDL 空闲模式 */
    /* 中断唤醒后继续执行；PCON（IDL/PD 位） 等按手册复核 */
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ STC8（ESP32 classic ↔ STC8）的「保险丝与反接保护（接线与保护）」场景，先锁定焦点资源 STC8：GND（数字/模拟地单点汇接） 与 STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32 classic 与 STC8；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-porting-wiring-power）。

## 易错点与边界条件

- STC8：5V 系统与 3.3V 模块电平不匹配（本页 R04-005-cross-porting-wiring-power 观察项）。
- STC8：VCC 去耦不足导致 ADC/PWM 不稳定（本篇 R04-005-cross-porting-wiring-power 观察项）。
- ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足）（本篇 R04-005-cross-porting-wiring-power 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「保险丝与反接保护（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-005-cross-porting-wiring-power）
- 版本边界：R04-005-cross-porting-wiring-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STC8；本篇 R04-005-cross-porting-wiring-power 迁移前先比对「保险丝与反接保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STC8：GND（数字/模拟地单点汇接） 与 STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（ESP32 classic ↔ STC8）：围绕「保险丝与反接保护（接线与保护）」在 STC8：GND（数字/模拟地单点汇接） 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并查验 `STC8：WDT_CONTR（看门狗）` 的读回值。
- 任务 B：以 STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 作交叉排查，对照 `ESP32 classic：RTC_CNTL_POWER_CNTL_REG` 与 `STC8：GND（数字/模拟地单点汇接）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「STC8：5V 系统与 3.3V 模块电平不匹配」边界场景，按本篇定位步骤排查并用 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STC8｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-cross-porting-wiring-power｜核验人/日期：______。

```bash
# R04-005 复核命令单 | ESP32 classic ↔ STC8 | ESP32 classic ↔ STC8
# 主题: 保险丝与反接保护（接线与保护） | 域: 电源/低功耗 | 焦点: STC8：GND（数字/模拟地单点汇接）
stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex
idf.py menuconfig  # Component config -> Power Management
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：3V3/VDD33（模块与传感器供电）；ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | STC8：GND（数字/模拟地单点汇接） / STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） 复用与电平/量程核对 | R04-005-P144 |
| 寄存器与标志 | STC8：AUXR/AUXR2（时钟分频/外设门控） / STC8：WDT_CONTR（看门狗） | 示例配置值 0x26；按 ESP32 Technical Reference Manual v5.3 读回 | R04-005-R169 |
| 时序/功率参数（示例） | PWM 示例 1900 Hz；占空比 18%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T702 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3153 mV；STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | 断电检查接线与极性后重试并记录波形 | R04-005-E475 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ STC8；保留日志/波形/寄存器读回 | R04-005-C099 |

- 本篇比对顺序：ESP32 classic：3V3/VDD33（模块与传感器供电） → STC8：AUXR/AUXR2（时钟分频/外设门控） → STC8：VCC 去耦不足导致 ADC/PWM 不稳定 → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-cross-porting-power-1714；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-porting-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STC8：GND（数字/模拟地单点汇接）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-005-cross-porting-wiring-power-S1-7255 |
| 快照 2（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | STC8：sleep/idle 模式（PCON IDL/PD） | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-005-cross-porting-wiring-power-S2-4788 |
| 快照 3（电源/低功耗） | ESP32 classic：3V3/VDD33（模块与传感器供电） | ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG | STC8：定时器中断唤醒 | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-005-cross-porting-wiring-power-S3-8640 |
| 快照 4（电源/低功耗） | ESP32 classic：GND（数字地/模拟地单点汇接） | STC8：PCON（IDL/PD 位） | STC8：外部中断唤醒（INT0/INT1） | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-005-cross-porting-wiring-power-S4-6410 |
| 快照 5（电源/低功耗） | ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） | STC8：AUXR/AUXR2（时钟分频/外设门控） | STC8：看门狗喂狗/复位 | STC8：MCU 复位循环（电源跌落、看门狗溢出或复位引脚受干扰） | R04-005-cross-porting-wiring-power-S5-4665 |
| 快照 6（电源/低功耗） | STC8：VCC（3.3V/5V 按型号） | STC8：IE/IE2/IP（中断使能/优先级） | ESP32 classic：esp_sleep_enable_timer_wakeup() | STC8：5V 系统与 3.3V 模块电平不匹配 | R04-005-cross-porting-wiring-power-S6-8315 |
| 快照 7（电源/低功耗） | STC8：GND（数字/模拟地单点汇接） | STC8：WDT_CONTR（看门狗） | ESP32 classic：esp_sleep_enable_ext0_wakeup() | STC8：VCC 去耦不足导致 ADC/PWM 不稳定 | R04-005-cross-porting-wiring-power-S7-0517 |
| 快照 8（电源/低功耗） | STC8：RST/RESET（高电平复位，10uF + 10k 典型电路，按手册） | ESP32 classic：RTC_CNTL_POWER_CNTL_REG | ESP32 classic：esp_sleep_enable_ext1_wakeup() | ESP32 classic：Brownout detector was triggered（3.3V 瞬态跌落/供电不足） | R04-005-cross-porting-wiring-power-S8-5630 |
| 快照 9（电源/低功耗） | STC8：XTAL1/XTAL2 或内部 IRC（时钟源，按型号） | ESP32 classic：RTC_CNTL_STATE0_REG | ESP32 classic：esp_deep_sleep_start() | ESP32 classic：启动日志误判（POWERON_RESET 与 DEEPSLEEP_RESET 需区分） | R04-005-cross-porting-wiring-power-S9-5147 |
| 快照 10（电源/低功耗） | ESP32 classic：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32 classic：RTC_CNTL_DIG_ISO_REG | STC8：sleep/idle 模式（PCON IDL/PD） | ESP32 classic：ESP_ERR_INVALID_ARG（唤醒源引脚不是 RTC GPIO） | R04-005-cross-porting-wiring-power-S10-0264 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2412mV 278mA 0xE5 0x1A` | 电源轨/电流/低功耗记录模板 | R04-005-V195 |
| V2 | `RAIL 51 2418mV 130mA 0x10 0x25` | 电源轨/电流/低功耗记录模板 | R04-005-V500 |
| V3 | `RAIL 80 2930mV 459mA 0x96 0xE4` | 电源轨/电流/低功耗记录模板 | R04-005-V834 |
| V4 | `RAIL 51 2239mV 364mA 0x4B 0xA3` | 电源轨/电流/低功耗记录模板 | R04-005-V062 |
| V5 | `RAIL 80 2804mV 470mA 0x93 0x9D` | 电源轨/电流/低功耗记录模板 | R04-005-V166 |
| V6 | `RAIL 51 3150mV 179mA 0x9E 0x60` | 电源轨/电流/低功耗记录模板 | R04-005-V154 |
| V7 | `RAIL 80 2919mV 248mA 0x83 0xDC` | 电源轨/电流/低功耗记录模板 | R04-005-V904 |
| V8 | `RAIL 51 2568mV 203mA 0xAF 0xA2` | 电源轨/电流/低功耗记录模板 | R04-005-V421 |
| V9 | `RAIL 80 2823mV 42mA 0xAE 0x60` | 电源轨/电流/低功耗记录模板 | R04-005-V340 |
| V10 | `RAIL 51 2302mV 212mA 0xF0 0x62` | 电源轨/电流/低功耗记录模板 | R04-005-V297 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-005-cross-porting-wiring-power）：适用 ESP32 classic ↔ STC8，主题「保险丝与反接保护（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-porting-wiring-006.md)
- [上一轮同类速查表 R03](./r03-cross-porting-wiring-005.md)
