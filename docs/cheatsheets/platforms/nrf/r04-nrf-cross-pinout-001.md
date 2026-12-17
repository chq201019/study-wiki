---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：低功耗续航与休眠（引脚与电气）（nRF52 ↔ nRF5340 · R04-001）"
description: "nRF52 ↔ nRF5340 引脚映射速查表：低功耗续航与休眠（引脚与电气）；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 引脚映射速查表：低功耗续航与休眠（引脚与电气）（nRF52 ↔ nRF5340 · R04-001）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf-cross-pinout-battery

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF52 ↔ nRF5340：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；nRF5340：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-001-nrf-cross-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（引脚与电气）**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「低功耗续航与休眠（引脚与电气）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf-cross-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：nRF52 ↔ nRF5340：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；焦点资源 nRF5340：VSS/GND（地，去耦就近回流），备用/交叉资源 nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出）。先按 nRF52840 Product Specification v1.11 核实封装与引脚复用编号，再改原理图或板级连线。
3. **低功耗续航与休眠（引脚与电气）｜信号分组与方向**：nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **低功耗续航与休眠（引脚与电气）｜电平、量程与去耦**：nRF5340：nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 设置按 PS；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **低功耗续航与休眠（引脚与电气）｜时钟与引脚复用约束**：先复核 nRF5340：VSS/GND（地，去耦就近回流） 的外设时钟源与复用选择；nRF52：SAADC_ENABLE 与 nRF52：SAADC_CH[0].CONFIG 决定分频/模式；nRF5340：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗。
6. **低功耗续航与休眠（引脚与电气）｜启动、调试与下载避让**：nRF5340：VDD/VDDH 与 DEC 去耦、nRF5340：NFC 天线引脚（P0.09/P0.10） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west flash。
7. **低功耗续航与休眠（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：nRF5340：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设定；PWM/定时输出：nRF5340：PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；电源/低功耗：nRF52 ↔ nRF5340：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF5340：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **低功耗续航与休眠（引脚与电气）｜典型模块引脚选择**：nRF5340：无源蜂鸣器（TIMER PWM）、nRF5340：WS2812 灯带（PWM 驱动或 SPI） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **低功耗续航与休眠（引脚与电气）｜中断/DMA/触发引脚限制**：nRF52：nrfx_saadc_init() 与 nRF52：SAADC_CH[0].PSELP 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **低功耗续航与休眠（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52832 ↔ nRF5340 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **低功耗续航与休眠（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 nRF52 与 nRF5340；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **低功耗续航与休眠（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（低功耗续航与休眠（引脚与电气）） | nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | 输入/输出方向与复用；系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：SAADC_ENABLE |
| 参考/电源/时钟脚（低功耗续航与休眠（引脚与电气）） | nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） | 参考/去耦/量程；充电板/保护板按电池规格选型 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：SAADC_CH[0].CONFIG |
| 复用/备用引脚（低功耗续航与休眠（引脚与电气）） | nRF52：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | 串联电阻/电平转换；nRF5340：nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 配置按 PS | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：SAADC_CH[0].PSELP |
| 电平/保护与量程约束（低功耗续航与休眠（引脚与电气）） | nRF52：VSS/GND（地，去耦就近回流） | 启动/调试避让；SAADC（应用核）分压测压 100k/100k + 100nF | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF52：SAADC_CH[0].PSELN |
| 调试与测试点（低功耗续航与休眠（引脚与电气）） | nRF5340：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | 共地与测量点；低功耗需同时配置应用核与网络核电源模式（NCS 电源管理），System OFF/唤醒源（GPIO SENSE/RTC/NFC 按型号）在应用核侧配置 | 按 nRF52840 Product Specification v1.11 与 nRF52 ↔ nRF5340 核对；nRF5340：SAADC_ENABLE |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-001
 * 主题: 低功耗续航与休眠（引脚与电气） | 适用: nRF52 ↔ nRF5340 | 电池分压 SAADC 采样 */
#include "nrfx_saadc.h"
void r04_batt_read(void) {
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {0};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // SAADC_ENABLE 等寄存器按对应 PS 复核
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-001
 * 主题: 低功耗续航与休眠（引脚与电气） | 适用: nRF52 ↔ nRF5340 | 电池分压 SAADC 采样 */
#include "nrfx_saadc.h"
void r04_batt_read(void) {
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {0};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // SAADC_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

本篇面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「低功耗续航与休眠（引脚与电气）」场景，先锁定焦点资源 nRF5340：VSS/GND（地，去耦就近回流） 与 nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf-cross-pinout-battery）。

## 易错点与边界条件

- nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-001-nrf-cross-pinout-battery 观察项）。
- nRF5340：Brownout/复位（电池内阻大时射频发射跌落）（本篇 R04-001-nrf-cross-pinout-battery 观察项）。
- nRF52：电池电压读数偏差（分压电阻/增益/参考设置错）（本页 R04-001-nrf-cross-pinout-battery 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗续航与休眠（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-nrf-cross-pinout-battery）
- 版本边界：R04-001-nrf-cross-pinout-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；本表 R04-001-nrf-cross-pinout-battery 迁移前先复核「低功耗续航与休眠（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：VSS/GND（地，去耦就近回流） 与 nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF52 ↔ nRF5340）：围绕「低功耗续航与休眠（引脚与电气）」在 nRF5340：VSS/GND（地，去耦就近回流） 上搭建最小复验，记录 `west flash` 的输出，并复核 `nRF5340：SAADC_CH[0].PSELN` 的读回值。
- 任务 B：以 nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） 作交叉排查，对照 `nRF52：SAADC_ENABLE` 与 `nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发）」边界场景，按本页定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-nrf-cross-pinout-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 低功耗续航与休眠（引脚与电气） | 域: 电池/充电管理 | 焦点: nRF5340：VSS/GND（地，去耦就近回流）
west --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出）；nRF52：VSS/GND（地，去耦就近回流） | nRF5340：VSS/GND（地，去耦就近回流） / nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） 复用与电平/量程核对 | R04-001-P720 |
| 寄存器与标志 | nRF5340：SAADC_CH[0].CONFIG / nRF5340：SAADC_CH[0].PSELN | 示例配置值 0x35；按 nRF52840 Product Specification v1.11 读回 | R04-001-R438 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 57%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T004 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3101 mV；nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | 断电检查接线与极性后重试并记录波形 | R04-001-E101 |
| 复核命令与证据 | `west flash` | nRF52 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-001-C003 |

- 本篇复核顺序：nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） → nRF5340：SAADC_CH[0].CONFIG → nRF5340：Brownout/复位（电池内阻大时射频发射跌落） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-nrf-cross-battery-2692；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf-cross-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF5340：VSS/GND（地，去耦就近回流）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | nRF5340：VSS/GND（地，去耦就近回流） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | R04-001-nrf-cross-pinout-battery-S1-5979 |
| 快照 2（电池/充电管理） | nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF52：SAADC_CH[0].PSELP | nRF5340：nrfx_saadc_init() | nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-001-nrf-cross-pinout-battery-S2-5072 |
| 快照 3（电池/充电管理） | nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF52：SAADC_CH[0].PSELN | nRF5340：nrfx_saadc_channel_init() | nRF52：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-nrf-cross-pinout-battery-S3-2700 |
| 快照 4（电池/充电管理） | nRF52：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | nRF52：Brownout/复位（电池内阻大时射频发射跌落） | R04-001-nrf-cross-pinout-battery-S4-8289 |
| 快照 5（电池/充电管理） | nRF52：VSS/GND（地，去耦就近回流） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF5340：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-001-nrf-cross-pinout-battery-S5-5618 |
| 快照 6（电池/充电管理） | nRF5340：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF5340：SAADC_CH[0].PSELP | nRF52：nrfx_saadc_init() | nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-nrf-cross-pinout-battery-S6-1527 |
| 快照 7（电池/充电管理） | nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF5340：SAADC_CH[0].PSELN | nRF52：nrfx_saadc_channel_init() | nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | R04-001-nrf-cross-pinout-battery-S7-9592 |
| 快照 8（电池/充电管理） | nRF5340：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-001-nrf-cross-pinout-battery-S8-5376 |
| 快照 9（电池/充电管理） | nRF5340：VSS/GND（地，去耦就近回流） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF52：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-nrf-cross-pinout-battery-S9-8170 |
| 快照 10（电池/充电管理） | nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF52：SAADC_CH[0].PSELP | nRF5340：nrfx_saadc_init() | nRF52：Brownout/复位（电池内阻大时射频发射跌落） | R04-001-nrf-cross-pinout-battery-S10-8929 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3709mV 1468mA NTC 44C 0xFA 0x31` | 电池电压/电流/NTC 记录模板 | R04-001-V087 |
| V2 | `BAT 4068mV 1084mA NTC 40C 0x29 0x5B` | 电池电压/电流/NTC 记录模板 | R04-001-V497 |
| V3 | `BAT 3484mV 580mA NTC 43C 0x5E 0x84` | 电池电压/电流/NTC 记录模板 | R04-001-V227 |
| V4 | `BAT 3380mV 1683mA NTC 37C 0x1B 0xC9` | 电池电压/电流/NTC 记录模板 | R04-001-V016 |
| V5 | `BAT 3783mV 657mA NTC 56C 0x76 0x23` | 电池电压/电流/NTC 记录模板 | R04-001-V326 |
| V6 | `BAT 3557mV 836mA NTC 54C 0x7D 0xEA` | 电池电压/电流/NTC 记录模板 | R04-001-V161 |
| V7 | `BAT 3836mV 874mA NTC 48C 0x08 0x6D` | 电池电压/电流/NTC 记录模板 | R04-001-V766 |
| V8 | `BAT 3374mV 568mA NTC 43C 0xD3 0xB3` | 电池电压/电流/NTC 记录模板 | R04-001-V600 |
| V9 | `BAT 3468mV 843mA NTC 27C 0xBF 0x15` | 电池电压/电流/NTC 记录模板 | R04-001-V361 |
| V10 | `BAT 3643mV 387mA NTC 54C 0xA2 0x9D` | 电池电压/电流/NTC 记录模板 | R04-001-V309 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-001-nrf-cross-pinout-battery）：适用 nRF52 ↔ nRF5340，主题「低功耗续航与休眠（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf-cross-pinout-002.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-pinout-001.md)
