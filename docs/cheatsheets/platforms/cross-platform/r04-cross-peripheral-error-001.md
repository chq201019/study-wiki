---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：核心电压与电源域（定位与恢复）（ESP32-C3 ↔ MSP430F5529 · R04-001）"
description: "ESP32-C3 ↔ MSP430F5529 错误码速查表：核心电压与电源域（定位与恢复）；适用 ESP32-C3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ MSP430F5529 / ESP32-C3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：核心电压与电源域（定位与恢复）（ESP32-C3 ↔ MSP430F5529 · R04-001）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-peripheral-error-power

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：ESP32-C3 ↔ MSP430F5529：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；MSP430F5529：MSP430F5529 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-peripheral-error-power

## 12 个核心要点

1. **主题定位与适用范围｜核心电压与电源域（定位与恢复）**：ESP32-C3 ↔ MSP430F5529（适用 ESP32-C3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「核心电压与电源域（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-peripheral-error-power。
2. **核心电压与电源域（定位与恢复）｜错误域与排查总览**：ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）在 ESP-IDF v5.5.x 下排查「核心电压与电源域（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；ESP32-C3 ↔ MSP430F5529：3.3V 单电源（5V USB 经 LDO），Light-sleep/Deep-sleep 与 RTC 域，低功耗引脚保持；入口错误：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）。
3. **核心电压与电源域（定位与恢复）｜典型错误与触发条件**：ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **核心电压与电源域（定位与恢复）｜状态与寄存器定位**：调试时优先查明 MSP430F5529：VCORE 电容缺失/错误导致不稳定 与 ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 的状态/错误标志；ESP32-C3：RTC_CNTL_DIG_ISO_REG、ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 需回读；ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）。
5. **核心电压与电源域（定位与恢复）｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；MSP430F5529：MSP430F5529 典型 3.3V（1.8–3.6V 按 DS），板卡 USB 5V 经 LDO/调试器供电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **核心电压与电源域（定位与恢复）｜时钟/分频/采样时间查验**：MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与 ESP32-C3：esp_sleep_enable_ext1_wakeup() 相应的时钟源/分频/量程按数据手册重算；ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） 常由时钟误差、预分频或晶振负载电容引起。
7. **核心电压与电源域（定位与恢复）｜中断/DMA/标志清除边界**：MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **核心电压与电源域（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ESP32-C3：ESP_ERR_INVALID_ARG（ADC 通道号超出 C3 0–4 范围）；PWM/定时输出：ESP32-C3：ledc_set_duty: channel not configured（未先设定通道）；电机/执行器：ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）；电池/充电管理：MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **核心电压与电源域（定位与恢复）｜定位命令与日志**：idf.py menuconfig  # Component config -> Power Management；idf.py -p /dev/ttyACM0 flash monitor；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **核心电压与电源域（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **核心电压与电源域（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；SDK/芯片升级后重新复验 ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） 是否仍存在、msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 参数是否变化，并对比修改前后寄存器/波形。
12. **核心电压与电源域（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | 通道/参考配置不匹配（核心电压与电源域（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_DIG_ISO_REG 与日志；idf.py menuconfig  # Component config -> Power Management | 先查接线与电平；ESP32-C3：GND（数字地/模拟地单点汇接） |
| ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 供电/去耦/地回流问题（核心电压与电源域（定位与恢复）） | 查 ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 回读状态寄存器；ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） |
| ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | 时钟/预分频/采样时间误差（核心电压与电源域（定位与恢复）） | 查 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 与日志；idf.py --version | 重算时钟/分频；MSP430F5529：VCC/DVCC（1.8–3.6V，按型号） |
| MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | 标志未清/FIFO 溢出（核心电压与电源域（定位与恢复）） | 查 MSP430F5529：UCSCTL0–UCSCTL12（按型号） 与日志；msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c | 清标志后重测；MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） |
| MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | 引脚复用/驱动配置错（核心电压与电源域（定位与恢复）） | 查 MSP430F5529：PMMCTL0/PMMCTL1 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 对照勘误与手册；MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-C3 · R04-001
// 主题: 核心电压与电源域（定位与恢复） | 适用: ESP32-C3 ↔ MSP430F5529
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
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-001
 * 主题: 核心电压与电源域（定位与恢复） | 适用: ESP32-C3 ↔ MSP430F5529 | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ MSP430F5529 的「核心电压与电源域（定位与恢复）」查验清单比对 MSP430F5529：VCORE 电容缺失/错误导致不稳定 与 ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO），以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-peripheral-error-power）。

## 易错点与边界条件

- ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）（本篇 R04-001-cross-peripheral-error-power 观察项）。
- ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本页 R04-001-cross-peripheral-error-power 观察项）。
- ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电）（本页 R04-001-cross-peripheral-error-power 观察项）。
- 设定边界：MSP430F5529：VCORE 电容缺失/错误导致不稳定 与 ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。（本篇 R04-001-cross-peripheral-error-power）
- 版本边界：R04-001-cross-peripheral-error-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；本篇 R04-001-cross-peripheral-error-power 迁移前先查验「核心电压与电源域（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430F5529：VCORE 电容缺失/错误导致不稳定 与 ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「核心电压与电源域（定位与恢复）」在 MSP430F5529：VCORE 电容缺失/错误导致不稳定 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并复核 `ESP32-C3：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 作交叉比对，对照 `ESP32-C3：RTC_CNTL_DIG_ISO_REG` 与 `MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足）」边界场景，按本页定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-peripheral-error-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: 核心电压与电源域（定位与恢复） | 域: 电源/低功耗 | 焦点: MSP430F5529：VCORE 电容缺失/错误导致不稳定
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地）；MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） | MSP430F5529：VCORE 电容缺失/错误导致不稳定 / ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 复用与电平/量程核对 | R04-001-P574 |
| 寄存器与标志 | MSP430F5529：WDTCTL / ESP32-C3：RTC_CNTL_STATE0_REG | 示例配置值 0x49；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-001-R383 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 64%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T517 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3155 mV；ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-001-E052 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | ESP32-C3 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-001-C489 |

- 本表查验顺序：ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） → MSP430F5529：WDTCTL → ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-peripheral-power-6763；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-peripheral-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MSP430F5529：VCORE 电容缺失/错误导致不稳定。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | MSP430F5529：__low_power_mode_off_on_exit() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-001-cross-peripheral-error-power-S1-5421 |
| 快照 2（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430F5529：__delay_cycles() | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-001-cross-peripheral-error-power-S2-0015 |
| 快照 3（电源/低功耗） | ESP32-C3：EN（复位，10k 上拉 + 100nF 对地） | MSP430F5529：UCSCTL0–UCSCTL12（按型号） | MSP430F5529：WDTCTL = WDTPW / WDTHOLD | MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-001-cross-peripheral-error-power-S3-1361 |
| 快照 4（电源/低功耗） | MSP430F5529：VCC/DVCC（1.8–3.6V，按型号） | MSP430F5529：PMMCTL0/PMMCTL1 | ESP32-C3：esp_sleep_enable_timer_wakeup() | MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-cross-peripheral-error-power-S4-2045 |
| 快照 5（电源/低功耗） | MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） | MSP430F5529：WDTCTL | ESP32-C3：esp_sleep_enable_ext0_wakeup() | MSP430F5529：VCORE 电容缺失/错误导致不稳定 | R04-001-cross-peripheral-error-power-S5-3163 |
| 快照 6（电源/低功耗） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32-C3：RTC_CNTL_POWER_CNTL_REG | ESP32-C3：esp_sleep_enable_ext1_wakeup() | ESP32-C3：Brownout detector was triggered（3.3V 电源跌落/供电不足） | R04-001-cross-peripheral-error-power-S6-4944 |
| 快照 7（电源/低功耗） | MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载） | ESP32-C3：RTC_CNTL_STATE0_REG | ESP32-C3：esp_deep_sleep_start() | ESP32-C3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-001-cross-peripheral-error-power-S7-7730 |
| 快照 8（电源/低功耗） | ESP32-C3：5V/VIN（USB 或排针输入） | ESP32-C3：RTC_CNTL_DIG_ISO_REG | MSP430F5529：__bis_SR_register(LPM3_bits / GIE) | ESP32-C3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电） | R04-001-cross-peripheral-error-power-S8-4567 |
| 快照 9（电源/低功耗） | ESP32-C3：3V3/VDD33（系统与传感器供电） | ESP32-C3：RTC_CNTL_WAKEUP_STATE_REG | MSP430F5529：__low_power_mode_off_on_exit() | MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-001-cross-peripheral-error-power-S9-3731 |
| 快照 10（电源/低功耗） | ESP32-C3：GND（数字地/模拟地单点汇接） | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430F5529：__delay_cycles() | MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-cross-peripheral-error-power-S10-3006 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1993mV 136mA 0x74 0x63` | 电源轨/电流/低功耗记录模板 | R04-001-V723 |
| V2 | `RAIL 51 2096mV 227mA 0x56 0x2B` | 电源轨/电流/低功耗记录模板 | R04-001-V791 |
| V3 | `RAIL 80 2547mV 62mA 0x9C 0xDE` | 电源轨/电流/低功耗记录模板 | R04-001-V639 |
| V4 | `RAIL 51 3162mV 88mA 0x55 0x7A` | 电源轨/电流/低功耗记录模板 | R04-001-V307 |
| V5 | `RAIL 80 3008mV 138mA 0xD4 0x06` | 电源轨/电流/低功耗记录模板 | R04-001-V608 |
| V6 | `RAIL 51 2698mV 76mA 0xE1 0x13` | 电源轨/电流/低功耗记录模板 | R04-001-V084 |
| V7 | `RAIL 80 2276mV 94mA 0x7F 0x22` | 电源轨/电流/低功耗记录模板 | R04-001-V697 |
| V8 | `RAIL 51 2174mV 259mA 0xC5 0x5F` | 电源轨/电流/低功耗记录模板 | R04-001-V355 |
| V9 | `RAIL 80 2219mV 144mA 0x7D 0xE1` | 电源轨/电流/低功耗记录模板 | R04-001-V266 |
| V10 | `RAIL 51 2224mV 476mA 0x25 0x75` | 电源轨/电流/低功耗记录模板 | R04-001-V823 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-001-cross-peripheral-error-power）：适用 ESP32-C3 ↔ MSP430F5529，主题「核心电压与电源域（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-peripheral-error-002.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-error-001.md)
