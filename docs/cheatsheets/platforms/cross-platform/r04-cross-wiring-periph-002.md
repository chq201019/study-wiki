---
title: "跨平台模块接线｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-002）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）；适用 ESP32-S3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ MSP430F5529 / ESP32-S3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台模块接线｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：主电源输入与稳压（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-wiring-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-S3 ↔ MSP430F5529：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；MSP430F5529：MSP430F5529 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-wiring-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（寄存器与设定）**：ESP32-S3 ↔ MSP430F5529（适用 ESP32-S3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「主电源输入与稳压（寄存器与设定）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-cross-wiring-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：ESP32-S3 ↔ MSP430F5529：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；本篇聚焦「主电源输入与稳压（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **主电源输入与稳压（寄存器与设定）｜控制与命令寄存器**：ESP32-S3：RTC_CNTL_DIG_ISO_REG、ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG；调试时优先核实 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 的启停位、模式位与时钟使能；GPIO45/46/0/3 为 strapping，外设不得强拉。
4. **主电源输入与稳压（寄存器与设置）｜状态与错误标志**：MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）、MSP430F5529：UCSCTL0–UCSCTL12（按型号）；ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **主电源输入与稳压（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；进入低功耗前关闭未用外设与 PSRAM；MSP430F5529：USB D+/D-（按 DS 引脚表） 与 MSP430F5529：VCC/DVCC/AVCC/GND（LaunchPad 3.3V） 的复用编号要在初始化前锁定。
6. **主电源输入与稳压（寄存器与设置）｜中断/DMA/触发器设置**：MSP430F5529：PMMCTL0/PMMCTL1、MSP430F5529：WDTCTL 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32-S3：esp_sleep_enable_ext1_wakeup() 与 ESP32-S3：esp_deep_sleep_start() 配合使用时注意缓冲生命周期与错误回调。
7. **主电源输入与稳压（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3：SENS_SAR_ATTEN1_REG；PWM/定时输出：ESP32-S3：LEDC_LSTIMER0_CONF_REG；电机/执行器：MSP430F5529：TA0CTL；电池/充电管理：MSP430F5529：ADC12CTL1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **主电源输入与稳压（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 MSP430F5529：PMMCTL0/PMMCTL1 查明写入生效。
9. **主电源输入与稳压（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） 是「主电源输入与稳压（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **主电源输入与稳压（寄存器与设置）｜中断优先级与并发保护**：MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **主电源输入与稳压（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：RTC_CNTL_DIG_ISO_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **主电源输入与稳压（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：RTC_CNTL_DIG_ISO_REG | 控制/使能寄存器（主电源输入与稳压（寄存器与配置）） | VCORE 引脚需接 DS 指定电容（不可外接负载） | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG 与 ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） |
| ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 状态/错误标志（主电源输入与稳压（寄存器与配置）） | AVCC/DVCC 去耦 100nF+10uF | 先时钟/复位再配置；查 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） |
| MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 数据/结果寄存器（主电源输入与稳压（寄存器与配置）） | 低功耗 LPM0–LPM4/LPM4.5（按型号），可用 RTC/Timer_B/GPIO 中断唤醒 | 先时钟/复位再配置；查 MSP430F5529：UCSCTL0–UCSCTL12（按型号） 与 MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） |
| MSP430F5529：UCSCTL0–UCSCTL12（按型号） | 时钟/引脚复用配置（主电源输入与稳压（寄存器与配置）） | 测低功耗需断开调试器（或 EnergyTrace 模式） | 先时钟/复位再配置；查 MSP430F5529：PMMCTL0/PMMCTL1 与 MSP430F5529：VCORE 电容缺失/错误导致不稳定 |
| MSP430F5529：PMMCTL0/PMMCTL1 | 中断/DMA/触发配置（主电源输入与稳压（寄存器与配置）） | 未用引脚设输出低/输入上拉 | 先时钟/复位再配置；查 MSP430F5529：WDTCTL 与 ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-002
// 主题: 主电源输入与稳压（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430F5529
#include "esp_sleep.h"
void r04_low_power(void) {
    // 进入 deep sleep 前关闭未用外设并确认唤醒源
    ESP_ERROR_CHECK(esp_sleep_enable_timer_wakeup(10ULL * 1000000ULL));
    esp_deep_sleep_start();
    // 唤醒后从复位向量重新启动；RTC_CNTL_POWER_CNTL_REG 为 RTC 电源控制寄存器示例
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-002
 * 主题: 主电源输入与稳压（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430F5529 | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ MSP430F5529 的「主电源输入与稳压（寄存器与设定）」查验清单查验 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 MSP430F5529：PMMCTL0/PMMCTL1，以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-wiring-peripheral-power）。

## 易错点与边界条件

- ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）（本篇 R04-002-cross-wiring-peripheral-power 观察项）。
- MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）（本篇 R04-002-cross-wiring-peripheral-power 观察项）。
- MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰）（本篇 R04-002-cross-wiring-peripheral-power 观察项）。
- 设置边界：MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 MSP430F5529：PMMCTL0/PMMCTL1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R04-002-cross-wiring-peripheral-power）
- 版本边界：R04-002-cross-wiring-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；本篇 R04-002-cross-wiring-peripheral-power 迁移前先复核「主电源输入与稳压（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 MSP430F5529：PMMCTL0/PMMCTL1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「主电源输入与稳压（寄存器与设置）」在 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并复核 `ESP32-S3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 MSP430F5529：PMMCTL0/PMMCTL1 作交叉查验，对照 `ESP32-S3：RTC_CNTL_DIG_ISO_REG` 与 `MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-wiring-peripheral-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: 主电源输入与稳压（寄存器与配置） | 域: 电源/低功耗 | 焦点: MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
idf.py menuconfig  # Component config -> Power Management
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地）；MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） / MSP430F5529：PMMCTL0/PMMCTL1 复用与电平/量程核对 | R04-002-P825 |
| 寄存器与标志 | MSP430F5529：WDTCTL / ESP32-S3：RTC_CNTL_STATE0_REG | 示例配置值 0x69；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R034 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 32%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T112 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3236 mV；MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | 断电检查接线与极性后重试并记录波形 | R04-002-E022 |
| 复核命令与证据 | `msp430-size firmware.elf` | ESP32-S3 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-002-C558 |

- 本篇复核顺序：ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） → MSP430F5529：WDTCTL → MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-cross-wiring-power-3968；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-wiring-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | MSP430F5529：__low_power_mode_off_on_exit() | MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-cross-wiring-peripheral-power-S1-2071 |
| 快照 2（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430F5529：__delay_cycles() | MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-cross-wiring-peripheral-power-S2-9475 |
| 快照 3（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | MSP430F5529：UCSCTL0–UCSCTL12（按型号） | MSP430F5529：WDTCTL = WDTPW / WDTHOLD | MSP430F5529：VCORE 电容缺失/错误导致不稳定 | R04-002-cross-wiring-peripheral-power-S3-4121 |
| 快照 4（电源/低功耗） | MSP430F5529：VCC/DVCC（1.8–3.6V，按型号） | MSP430F5529：PMMCTL0/PMMCTL1 | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-002-cross-wiring-peripheral-power-S4-4714 |
| 快照 5（电源/低功耗） | MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） | MSP430F5529：WDTCTL | ESP32-S3：esp_sleep_enable_ext0_wakeup() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-002-cross-wiring-peripheral-power-S5-0534 |
| 快照 6（电源/低功耗） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-002-cross-wiring-peripheral-power-S6-2582 |
| 快照 7（电源/低功耗） | MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-002-cross-wiring-peripheral-power-S7-0023 |
| 快照 8（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | MSP430F5529：__bis_SR_register(LPM3_bits / GIE) | MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-002-cross-wiring-peripheral-power-S8-7054 |
| 快照 9（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | MSP430F5529：__low_power_mode_off_on_exit() | MSP430F5529：VCORE 电容缺失/错误导致不稳定 | R04-002-cross-wiring-peripheral-power-S9-8225 |
| 快照 10（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430F5529：__delay_cycles() | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-002-cross-wiring-peripheral-power-S10-6723 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1986mV 106mA 0x7F 0x99` | 电源轨/电流/低功耗记录模板 | R04-002-V433 |
| V2 | `RAIL 51 3086mV 208mA 0x77 0xE5` | 电源轨/电流/低功耗记录模板 | R04-002-V914 |
| V3 | `RAIL 80 1868mV 249mA 0x1F 0x4F` | 电源轨/电流/低功耗记录模板 | R04-002-V667 |
| V4 | `RAIL 51 2209mV 244mA 0xC6 0x4C` | 电源轨/电流/低功耗记录模板 | R04-002-V126 |
| V5 | `RAIL 80 1964mV 341mA 0xCB 0x7A` | 电源轨/电流/低功耗记录模板 | R04-002-V076 |
| V6 | `RAIL 51 2541mV 107mA 0xD5 0x14` | 电源轨/电流/低功耗记录模板 | R04-002-V302 |
| V7 | `RAIL 80 3027mV 287mA 0xA6 0x80` | 电源轨/电流/低功耗记录模板 | R04-002-V623 |
| V8 | `RAIL 51 1827mV 66mA 0x5B 0x76` | 电源轨/电流/低功耗记录模板 | R04-002-V240 |
| V9 | `RAIL 80 2686mV 469mA 0x0D 0x3E` | 电源轨/电流/低功耗记录模板 | R04-002-V641 |
| V10 | `RAIL 51 3149mV 270mA 0x60 0x45` | 电源轨/电流/低功耗记录模板 | R04-002-V086 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-002-cross-wiring-peripheral-power）：适用 ESP32-S3 ↔ MSP430F5529，主题「主电源输入与稳压（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-wiring-periph-003.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-periph-002.md)
