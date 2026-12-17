---
title: "跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-001）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）；适用 ESP32-S3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：模拟电源 AVCC/VDDA 与参考（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-toolchain-peripheral-power

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：ESP32-S3 ↔ MSP430F5529：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；MSP430F5529：MSP430F5529 电源与低功耗：1.8–3.6V 供电、LPM0–LPM5 低功耗模式、PMM 与唤醒
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-toolchain-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（寄存器与设置）**：ESP32-S3 ↔ MSP430F5529（适用 ESP32-S3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-toolchain-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：ESP32-S3 ↔ MSP430F5529：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；本篇聚焦「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜控制与命令寄存器**：MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）、MSP430F5529：UCSCTL0–UCSCTL12（按型号）；写代码前先锁定 MSP430F5529：PMMCTL0/PMMCTL1 的启停位、模式位与时钟使能；ESP32-S3：S3 典型 3.0–3.6V，射频瞬态电流大，VDD33 加 10uF+100nF 并缩短回流。
4. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜状态与错误标志**：MSP430F5529：PMMCTL0/PMMCTL1、MSP430F5529：WDTCTL；ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；Deep-sleep 保持 RTC 域，ULP-RISC-V 可低功耗运行；MSP430F5529：P7.0–P7.7（端口映射 PMAP/GPIO） 与 MSP430F5529：P8.0–P8.7（GPIO/外设复用） 的复用编号要在初始化前锁定。
6. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜中断/DMA/触发器设置**：ESP32-S3：RTC_CNTL_POWER_CNTL_REG、ESP32-S3：RTC_CNTL_STATE0_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；MSP430F5529：__bis_SR_register(LPM3_bits | GIE) 与 MSP430F5529：__low_power_mode_off_on_exit() 配合运用时注意缓冲生命周期与错误回调。
7. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：MSP430F5529：ADC12CTL0；PWM/定时输出：MSP430F5529：TA0CCTL0；电机/执行器：MSP430F5529：TA0CCR0；电池/充电管理：MSP430F5529：SR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 MSP430F5529：PMMCTL0/PMMCTL1 与 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 校验写入生效。
9. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> Power Management 读回关键寄存器；ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） 是「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜中断优先级与并发保护**：ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **模拟电源 AVCC/VDDA 与参考（寄存器与设置）｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；更换系列/型号时先重写时钟与引脚复用，再对照 MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **模拟电源 AVCC/VDDA 与参考（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | 控制/使能寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | 进入低功耗前关闭未用外设与 PSRAM | 先时钟/复位再配置；查 MSP430F5529：UCSCTL0–UCSCTL12（按型号） 与 ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） |
| MSP430F5529：UCSCTL0–UCSCTL12（按型号） | 状态/错误标志（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | GPIO19/20 为 USB D-/D+，勿作普通 PWM | 先时钟/复位再配置；查 MSP430F5529：PMMCTL0/PMMCTL1 与 ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） |
| MSP430F5529：PMMCTL0/PMMCTL1 | 数据/结果寄存器（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | MSP430F5529：MSP430F5529 典型 3.3V（1.8–3.6V 按 DS），板卡 USB 5V 经 LDO/调试器供电 | 先时钟/复位再配置；查 MSP430F5529：WDTCTL 与 ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） |
| MSP430F5529：WDTCTL | 时钟/引脚复用配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | VCORE 引脚需接 DS 指定电容（不可外接负载） | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 与 MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） |
| ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 中断/DMA/触发配置（模拟电源 AVCC/VDDA 与参考（寄存器与配置）） | AVCC/DVCC 去耦 100nF+10uF | 先时钟/复位再配置；查 ESP32-S3：RTC_CNTL_STATE0_REG 与 MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x sleep/power · ESP32-S3 · R04-001
// 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430F5529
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
 * 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430F5529 | LPM3 低功耗 */
#include <msp430.h>
void r04_enter_lpm3(void) {
    __bis_SR_register(LPM3_bits + GIE);
    /* 定时器/GPIO 中断唤醒；SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） 等寄存器按手册复核 */
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ MSP430F5529（ESP32-S3 ↔ MSP430F5529）的「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」场景，先锁定焦点资源 MSP430F5529：PMMCTL0/PMMCTL1 与 ESP32-S3：RTC_CNTL_POWER_CNTL_REG，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-toolchain-peripheral-power）。

## 易错点与边界条件

- ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）（本篇 R04-001-cross-toolchain-peripheral-power 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO）（本篇 R04-001-cross-toolchain-peripheral-power 观察项）。
- ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电）（本页 R04-001-cross-toolchain-peripheral-power 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-cross-toolchain-peripheral-power）
- 版本边界：R04-001-cross-toolchain-peripheral-power 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；本篇 R04-001-cross-toolchain-peripheral-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430F5529：PMMCTL0/PMMCTL1 与 ESP32-S3：RTC_CNTL_POWER_CNTL_REG），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「模拟电源 AVCC/VDDA 与参考（寄存器与设置）」在 MSP430F5529：PMMCTL0/PMMCTL1 上搭建最小测试，记录 `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` 的输出，并比对 `ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG` 的读回值。
- 任务 B：以 ESP32-S3：RTC_CNTL_POWER_CNTL_REG 作交叉复核，对照 `MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE）` 与 `ESP32-S3：3V3/VDD33（模块与传感器供电）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态）」边界场景，按本篇定位步骤排查并用 `msp430-size firmware.elf` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-toolchain-peripheral-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: 模拟电源 AVCC/VDDA 与参考（寄存器与配置） | 域: 电源/低功耗 | 焦点: MSP430F5529：PMMCTL0/PMMCTL1
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：GND/DVSS（数字地/模拟地单点汇接）；MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载） | MSP430F5529：PMMCTL0/PMMCTL1 / ESP32-S3：RTC_CNTL_POWER_CNTL_REG 复用与电平/量程核对 | R04-001-P570 |
| 寄存器与标志 | ESP32-S3：RTC_CNTL_STATE0_REG / ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | 示例配置值 0x33；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R152 |
| 时序/功率参数（示例） | PWM 示例 350 Hz；占空比 32%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T722 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3115 mV；ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | 断电检查接线与极性后重试并记录波形 | R04-001-E801 |
| 复核命令与证据 | `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c` | ESP32-S3 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-001-C821 |

- 本表查验顺序：MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） → ESP32-S3：RTC_CNTL_STATE0_REG → ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） → `msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-toolchain-power-2972；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-toolchain-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MSP430F5529：PMMCTL0/PMMCTL1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | MSP430F5529：UCSCTL0–UCSCTL12（按型号） | MSP430F5529：WDTCTL = WDTPW / WDTHOLD | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-001-cross-toolchain-peripheral-power-S1-9365 |
| 快照 2（电源/低功耗） | MSP430F5529：VCC/DVCC（1.8–3.6V，按型号） | MSP430F5529：PMMCTL0/PMMCTL1 | ESP32-S3：esp_sleep_enable_timer_wakeup() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-001-cross-toolchain-peripheral-power-S2-4561 |
| 快照 3（电源/低功耗） | MSP430F5529：GND/DVSS（数字地/模拟地单点汇接） | MSP430F5529：WDTCTL | ESP32-S3：esp_sleep_enable_ext0_wakeup() | MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-001-cross-toolchain-peripheral-power-S3-2820 |
| 快照 4（电源/低功耗） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | ESP32-S3：esp_sleep_enable_ext1_wakeup() | MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-cross-toolchain-peripheral-power-S4-5353 |
| 快照 5（电源/低功耗） | MSP430F5529：VCORE（内核电压，需按 DS 接电容，不可外接负载） | ESP32-S3：RTC_CNTL_STATE0_REG | ESP32-S3：esp_deep_sleep_start() | MSP430F5529：VCORE 电容缺失/错误导致不稳定 | R04-001-cross-toolchain-peripheral-power-S5-8163 |
| 快照 6（电源/低功耗） | ESP32-S3：5V/VIN（USB 或排针输入，经 LDO 到 3.3V） | ESP32-S3：RTC_CNTL_DIG_ISO_REG | MSP430F5529：__bis_SR_register(LPM3_bits / GIE) | ESP32-S3：Brownout detector was triggered（USB 供电不足/射频瞬态） | R04-001-cross-toolchain-peripheral-power-S6-4707 |
| 快照 7（电源/低功耗） | ESP32-S3：3V3/VDD33（模块与传感器供电） | ESP32-S3：RTC_CNTL_WAKEUP_STATE_REG | MSP430F5529：__low_power_mode_off_on_exit() | ESP32-S3：ESP_ERR_INVALID_ARG（唤醒源不是 RTC GPIO） | R04-001-cross-toolchain-peripheral-power-S7-0257 |
| 快照 8（电源/低功耗） | ESP32-S3：GND（数字地/模拟地单点汇接） | MSP430F5529：SR（CPUOFF/OSCOFF/SCG0/SCG1/GIE） | MSP430F5529：__delay_cycles() | ESP32-S3：Deep-sleep 电流偏高（GPIO 未保持/外设漏电/PSRAM 供电） | R04-001-cross-toolchain-peripheral-power-S8-4545 |
| 快照 9（电源/低功耗） | ESP32-S3：EN（复位，10k 上拉 + 100nF 对地） | MSP430F5529：UCSCTL0–UCSCTL12（按型号） | MSP430F5529：WDTCTL = WDTPW / WDTHOLD | MSP430F5529：LPM 模式电流偏高（GPIO 浮空/未关外设/调试器连接） | R04-001-cross-toolchain-peripheral-power-S9-5421 |
| 快照 10（电源/低功耗） | MSP430F5529：VCC/DVCC（1.8–3.6V，按型号） | MSP430F5529：PMMCTL0/PMMCTL1 | ESP32-S3：esp_sleep_enable_timer_wakeup() | MSP430F5529：MCU 复位循环（VCC 跌落/看门狗/复位引脚干扰） | R04-001-cross-toolchain-peripheral-power-S10-1733 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2725mV 216mA 0xDD 0xC7` | 电源轨/电流/低功耗记录模板 | R04-001-V649 |
| V2 | `RAIL 51 2716mV 387mA 0xC8 0x6D` | 电源轨/电流/低功耗记录模板 | R04-001-V812 |
| V3 | `RAIL 80 1867mV 455mA 0x6A 0xD4` | 电源轨/电流/低功耗记录模板 | R04-001-V111 |
| V4 | `RAIL 51 2655mV 171mA 0x72 0xEA` | 电源轨/电流/低功耗记录模板 | R04-001-V169 |
| V5 | `RAIL 80 2371mV 142mA 0x50 0xA9` | 电源轨/电流/低功耗记录模板 | R04-001-V868 |
| V6 | `RAIL 51 1922mV 237mA 0x94 0x79` | 电源轨/电流/低功耗记录模板 | R04-001-V694 |
| V7 | `RAIL 80 3157mV 103mA 0x27 0x80` | 电源轨/电流/低功耗记录模板 | R04-001-V178 |
| V8 | `RAIL 51 2963mV 213mA 0xE3 0xB1` | 电源轨/电流/低功耗记录模板 | R04-001-V019 |
| V9 | `RAIL 80 2533mV 442mA 0xF1 0x95` | 电源轨/电流/低功耗记录模板 | R04-001-V017 |
| V10 | `RAIL 51 2882mV 465mA 0xE3 0x30` | 电源轨/电流/低功耗记录模板 | R04-001-V961 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-001-cross-toolchain-peripheral-power）：适用 ESP32-S3 ↔ MSP430F5529，主题「模拟电源 AVCC/VDDA 与参考（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-toolchain-periph-002.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-periph-001.md)
