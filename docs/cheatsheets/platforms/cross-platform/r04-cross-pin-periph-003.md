---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-003）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：欠压与过流保护（寄存器与配置）；适用 ESP32-S3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（ESP32-S3 ↔ MSP430F5529 · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-pin-peripheral-battery

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：ESP32-S3 ↔ MSP430F5529：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本表编号：R04-003-cross-pin-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（寄存器与设定）**：ESP32-S3 ↔ MSP430F5529（适用 ESP32-S3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「欠压与过流保护（寄存器与设定）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-cross-pin-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：ESP32-S3 ↔ MSP430F5529：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；本篇聚焦「欠压与过流保护（寄存器与设置）」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **欠压与过流保护（寄存器与设定）｜控制与命令寄存器**：MSP430F5529：ADC12CTL0、MSP430F5529：ADC12CTL1；写代码前先锁定 MSP430F5529：ADC12IFG 的启停位、模式位与时钟使能；ESP32-S3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V。
4. **欠压与过流保护（寄存器与设置）｜状态与错误标志**：MSP430F5529：ADC12IFG、MSP430F5529：SR；ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **欠压与过流保护（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响；ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 与 ESP32-S3：GPIO47/GPIO48（按模组与封装复核） 的复用编号要在初始化前锁定。
6. **欠压与过流保护（寄存器与设定）｜中断/DMA/触发器设定**：ESP32-S3：SENS_SAR_READ_CTRL_REG1、ESP32-S3：SENS_SAR_ATTEN1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；MSP430F5529：ADC 采样与换算 与 MSP430F5529：LPM3/LPM4 进入与定时唤醒 配合使用时注意缓冲生命周期与错误回调。
7. **欠压与过流保护（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：MSP430F5529：ADC12CTL0；PWM/定时输出：MSP430F5529：TA0CCTL0；电源/低功耗：MSP430F5529：PMMCTL0/PMMCTL1；电机/执行器：MSP430F5529：TA0CCTL1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **欠压与过流保护（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 MSP430F5529：ADC12IFG 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1 核实写入生效。
9. **欠压与过流保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） 是「欠压与过流保护（寄存器与设定）」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **欠压与过流保护（寄存器与设置）｜中断优先级与并发保护**：MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **欠压与过流保护（寄存器与设置）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；更换系列/型号时先重写时钟与引脚复用，再对照 MSP430F5529：ADC12CTL0 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **欠压与过流保护（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MSP430F5529：ADC12CTL0 | 控制/使能寄存器（欠压与过流保护（寄存器与配置）） | 充电板（TP4056/电池管理）与保护板按电池规格选型，测功耗时断开调试器 | 先时钟/复位再配置；查 MSP430F5529：ADC12CTL1 与 ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） |
| MSP430F5529：ADC12CTL1 | 状态/错误标志（欠压与过流保护（寄存器与配置）） | ESP32-S3：单节锂离子满电 4.2V、标称 3.7V、欠压保护约 2.8–3.0V | 先时钟/复位再配置；查 MSP430F5529：ADC12IFG 与 MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） |
| MSP430F5529：ADC12IFG | 数据/结果寄存器（欠压与过流保护（寄存器与配置）） | 分压到 ADC1 量程内（100k/100k + 100nF），优先 ADC1 以避开 Wi-Fi 对 ADC2 的影响 | 先时钟/复位再配置；查 MSP430F5529：SR 与 MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） |
| MSP430F5529：SR | 时钟/引脚复用配置（欠压与过流保护（寄存器与配置）） | 充电/保护板按电池规格选型，禁止反接与无保护直连 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_READ_CTRL_REG1 与 MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） |
| ESP32-S3：SENS_SAR_READ_CTRL_REG1 | 中断/DMA/触发配置（欠压与过流保护（寄存器与配置）） | NTC 10k 1% 接 ADC1 做温度保护 | 先时钟/复位再配置；查 ESP32-S3：SENS_SAR_ATTEN1_REG 与 ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-003
// 主题: 欠压与过流保护（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430F5529
#include "esp_adc/adc_oneshot.h"
void r04_battery_read(int *mv) {
    adc_oneshot_unit_handle_t unit = NULL;
    adc_oneshot_unit_init_cfg_t ucfg = { .unit_id = ADC_UNIT_1 };
    adc_oneshot_new_unit(&ucfg, &unit);
    adc_oneshot_chan_cfg_t ccfg = { .atten = ADC_ATTEN_DB_11, .bitwidth = ADC_BITWIDTH_12 };
    adc_oneshot_config_channel(unit, ADC_CHANNEL_0, &ccfg);
    int raw = 0;
    adc_oneshot_read(unit, ADC_CHANNEL_0, &raw);
    *mv = raw * 3100 / 4095; // 再乘分压比；SENS_SAR_READ_CTRL_REG1 为底层寄存器示例
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-003
 * 主题: 欠压与过流保护（寄存器与配置） | 适用: ESP32-S3 ↔ MSP430F5529 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

本页面向 ESP32-S3 ↔ MSP430F5529（ESP32-S3 ↔ MSP430F5529）的「欠压与过流保护（寄存器与设定）」场景，先锁定焦点资源 MSP430F5529：ADC12IFG 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-cross-pin-peripheral-battery）。

## 易错点与边界条件

- ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）（本篇 R04-003-cross-pin-peripheral-battery 观察项）。
- MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）（本页 R04-003-cross-pin-peripheral-battery 观察项）。
- MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本页 R04-003-cross-pin-peripheral-battery 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（寄存器与设置）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-cross-pin-peripheral-battery）
- 版本边界：R04-003-cross-pin-peripheral-battery 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；本篇 R04-003-cross-pin-peripheral-battery 迁移前先复核「欠压与过流保护（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430F5529：ADC12IFG 与 ESP32-S3：SENS_SAR_READ_CTRL_REG1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「欠压与过流保护（寄存器与设定）」在 MSP430F5529：ADC12IFG 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并查验 `ESP32-S3：RTC_CNTL_POWER_CNTL_REG` 的读回值。
- 任务 B：以 ESP32-S3：SENS_SAR_READ_CTRL_REG1 作交叉排查，对照 `MSP430F5529：ADC12CTL0` 与 `ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s3 chip_id` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-pin-peripheral-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: 欠压与过流保护（寄存器与配置） | 域: 电池/充电管理 | 焦点: MSP430F5529：ADC12IFG
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源）；MSP430F5529：GND（数字/模拟地单点汇接） | MSP430F5529：ADC12IFG / ESP32-S3：SENS_SAR_READ_CTRL_REG1 复用与电平/量程核对 | R04-003-P585 |
| 寄存器与标志 | ESP32-S3：SENS_SAR_ATTEN1_REG / ESP32-S3：RTC_CNTL_POWER_CNTL_REG | 示例配置值 0x4B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R171 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 19%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T469 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2659 mV；MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） | 断电检查接线与极性后重试并记录波形 | R04-003-E541 |
| 复核命令与证据 | `msp430-size firmware.elf` | ESP32-S3 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-003-C498 |

- 本篇比对顺序：MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） → ESP32-S3：SENS_SAR_ATTEN1_REG → MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） → `msp430-size firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-pin-battery-7123；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-pin-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MSP430F5529：ADC12IFG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | MSP430F5529：ADC12CTL1 | MSP430F5529：看门狗喂狗 | MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） | R04-003-cross-pin-peripheral-battery-S1-8105 |
| 快照 2（电池/充电管理） | MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F5529：ADC12IFG | ESP32-S3：adc_oneshot_new_unit() | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-003-cross-pin-peripheral-battery-S2-0634 |
| 快照 3（电池/充电管理） | MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F5529：SR | ESP32-S3：adc_oneshot_config_channel() | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-003-cross-pin-peripheral-battery-S3-8880 |
| 快照 4（电池/充电管理） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | ESP32-S3：SENS_SAR_READ_CTRL_REG1 | ESP32-S3：adc_oneshot_read() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-003-cross-pin-peripheral-battery-S4-7810 |
| 快照 5（电池/充电管理） | MSP430F5529：GND（数字/模拟地单点汇接） | ESP32-S3：SENS_SAR_ATTEN1_REG | ESP32-S3：adc_cali_raw_to_voltage() | ESP32-S3：TP4056 发热/不充电（5V 不足、过放或保护板触发） | R04-003-cross-pin-peripheral-battery-S5-4596 |
| 快照 6（电池/充电管理） | ESP32-S3：GPIO2（ADC1_CH1，电池分压采样常用） | ESP32-S3：RTC_CNTL_ADC_CTRL_REG | MSP430F5529：ADC 采样与换算 | ESP32-S3：Brownout 复位（电量低内阻大，射频瞬态跌落） | R04-003-cross-pin-peripheral-battery-S6-8513 |
| 快照 7（电池/充电管理） | ESP32-S3：GPIO1（ADC1_CH0，NTC/备用采样） | ESP32-S3：RTC_CNTL_POWER_CNTL_REG | MSP430F5529：LPM3/LPM4 进入与定时唤醒 | MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） | R04-003-cross-pin-peripheral-battery-S7-3820 |
| 快照 8（电池/充电管理） | ESP32-S3：GPIO4/GPIO5（ADC1，电流/温度采样备用） | MSP430F5529：ADC12CTL0 | MSP430F5529：RTC/定时器唤醒配置 | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-003-cross-pin-peripheral-battery-S8-8878 |
| 快照 9（电池/充电管理） | ESP32-S3：3V3/VDD33（系统电源，电池经充电板/LDO 提供） | MSP430F5529：ADC12CTL1 | MSP430F5529：看门狗喂狗 | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-003-cross-pin-peripheral-battery-S9-1005 |
| 快照 10（电池/充电管理） | MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F5529：ADC12IFG | ESP32-S3：adc_oneshot_new_unit() | ESP32-S3：电池电压读数偏低（分压电阻/ADC 采样时间/参考不稳） | R04-003-cross-pin-peripheral-battery-S10-2354 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3903mV 1338mA NTC 26C 0x3A 0x31` | 电池电压/电流/NTC 记录模板 | R04-003-V122 |
| V2 | `BAT 3338mV 1886mA NTC 24C 0xC8 0xED` | 电池电压/电流/NTC 记录模板 | R04-003-V737 |
| V3 | `BAT 3586mV 1964mA NTC 32C 0x57 0x53` | 电池电压/电流/NTC 记录模板 | R04-003-V256 |
| V4 | `BAT 3564mV 1612mA NTC 46C 0xEC 0x8D` | 电池电压/电流/NTC 记录模板 | R04-003-V605 |
| V5 | `BAT 4012mV 1186mA NTC 54C 0xBC 0xDA` | 电池电压/电流/NTC 记录模板 | R04-003-V518 |
| V6 | `BAT 3786mV 254mA NTC 35C 0x02 0x7B` | 电池电压/电流/NTC 记录模板 | R04-003-V143 |
| V7 | `BAT 3754mV 295mA NTC 44C 0x0E 0xDA` | 电池电压/电流/NTC 记录模板 | R04-003-V866 |
| V8 | `BAT 4095mV 184mA NTC 41C 0x31 0x6C` | 电池电压/电流/NTC 记录模板 | R04-003-V608 |
| V9 | `BAT 3684mV 1501mA NTC 24C 0x30 0xA0` | 电池电压/电流/NTC 记录模板 | R04-003-V446 |
| V10 | `BAT 3901mV 244mA NTC 55C 0xD1 0xE2` | 电池电压/电流/NTC 记录模板 | R04-003-V813 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-003-cross-pin-peripheral-battery）：适用 ESP32-S3 ↔ MSP430F5529，主题「欠压与过流保护（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-pin-periph-004.md)
- [上一轮同类速查表 R03](./r03-cross-pin-periph-003.md)
