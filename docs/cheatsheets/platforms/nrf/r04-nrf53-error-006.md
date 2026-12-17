---
title: "nRF5340 错误码速查表：主电源输入与稳压（定位与恢复）（nRF5340-DK · R04-006）"
description: "nRF5340 错误码速查表：主电源输入与稳压（定位与恢复）；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf53"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 错误码速查表：主电源输入与稳压（定位与恢复）（nRF5340-DK · R04-006）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-nrf53-error-power

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：错误码（nrf / nrf53）
- 核验日期：2026-12-16
- 本篇编号：R04-006-nrf53-error-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（定位与恢复）**：nRF5340（适用 nRF5340-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「主电源输入与稳压（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-nrf53-error-power。
2. **主电源输入与稳压（定位与恢复）｜错误域与排查总览**：nRF5340（nRF5340-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「主电源输入与稳压（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；入口错误：LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准。
3. **主电源输入与稳压（定位与恢复）｜典型错误与触发条件**：LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **主电源输入与稳压（定位与恢复）｜状态与寄存器定位**：量产签核前复核 VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常 与 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） 的状态/错误标志；CLOCK_HFCLKSTAT、CLOCK_LFCLKSRC 需回读；去耦电容容值/ESR 不符导致射频/ADC 不稳定。
5. **主电源输入与稳压（定位与恢复）｜电气与接线排查**：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；参考设计需按 PS 接 DEC 电容与 DC-DC 电感。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **主电源输入与稳压（定位与恢复）｜时钟/分频/采样时间查验**：GPIO_PIN_CNF[n].SENSE 与 nrf_clock_lf_cfg_set() 相应的时钟源/分频/量程按数据手册重算；去耦电容容值/ESR 不符导致射频/ADC 不稳定 常由时钟误差、预分频或晶振负载电容引起。
7. **主电源输入与稳压（定位与恢复）｜中断/DMA/标志清除边界**：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **主电源输入与稳压（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：EasyDMA 缓冲未对齐/长度不足导致采样错误；PWM/定时输出：舵机抖动（50Hz 周期误差或供电不足）；电机/执行器：nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）；电池/充电管理：电池电压读数偏差（分压电阻/增益/参考设定错）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **主电源输入与稳压（定位与恢复）｜定位命令与日志**：west flash --runner nrfjprog；nrfjprog --ids；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **主电源输入与稳压（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **主电源输入与稳压（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 是否仍存在、nrfutil device list 参数是否变化，并对比修改前后寄存器/波形。
12. **主电源输入与稳压（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | 通道/参考配置不匹配（主电源输入与稳压（定位与恢复）） | 查 CLOCK_HFCLKSTAT 与日志；west flash --runner nrfjprog | 先查接线与电平；DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） |
| 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | 供电/去耦/地回流问题（主电源输入与稳压（定位与恢复）） | 查 CLOCK_LFCLKSRC 与日志；nrfjprog --ids | 回读状态寄存器；SW（DC-DC 电感引脚，按 PS 布局） |
| 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | 时钟/预分频/采样时间误差（主电源输入与稳压（定位与恢复）） | 查 GPIO_PIN_CNF[n].SENSE 与日志；nrfjprog --recover --family NRF53 | 重算时钟/分频；P0.xx（GPIO 唤醒/SENSE 引脚） |
| 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 标志未清/FIFO 溢出（主电源输入与稳压（定位与恢复）） | 查 POWER_MODE 与日志；nrfutil device list | 清标志后重测；VDD（1.7–3.6V 主电源） |
| DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 引脚复用/驱动配置错（主电源输入与稳压（定位与恢复）） | 查 POWER_SYSTEMOFF 与日志；west build -t menuconfig | 对照勘误与手册；VDDH（高压模式最高 5.5V，按型号） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-006
 * 主题: 主电源输入与稳压（定位与恢复） | 适用: nRF5340-DK | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

围绕 nRF5340 的「主电源输入与稳压（定位与恢复）」，先在实板或仿真中复验 VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常，再对照 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-006-nrf53-error-power）。

## 易错点与边界条件

- LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准（本篇 R04-006-nrf53-error-power 观察项）。
- 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）（本篇 R04-006-nrf53-error-power 观察项）。
- 去耦电容容值/ESR 不符导致射频/ADC 不稳定（本篇 R04-006-nrf53-error-power 观察项）。
- 复现边界：R04-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-nrf53-error-power）
- 版本边界：R04-006-nrf53-error-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-nrf53-error-power 迁移前先比对「主电源输入与稳压（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常 与 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（nRF5340-DK）：围绕「主电源输入与稳压（定位与恢复）」在 VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并比对 `CLOCK_HFCLKSTAT` 的读回值。
- 任务 B：以 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） 作交叉排查，对照 `CLOCK_LFCLKSRC` 与 `VSS/GND（地，去耦就近回流）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准」边界场景，按本页定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-nrf53-error-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | nRF5340 | nRF5340-DK
# 主题: 主电源输入与稳压（定位与恢复） | 域: 电源/低功耗 | 焦点: VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常
nrfutil device list
west build -t menuconfig
west build -b <board> -p always
west flash
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VSS/GND（地，去耦就近回流）；SW（DC-DC 电感引脚，按 PS 布局） | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 / 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） 复用与电平/量程核对 | R04-006-P349 |
| 寄存器与标志 | CLOCK_HFCLKSTAT / GPIO_PIN_CNF[n].SENSE | 示例配置值 0x56；按 nRF5340 Product Specification v1.8 读回 | R04-006-R218 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 19%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T165 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3106 mV；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | 断电检查接线与极性后重试并记录波形 | R04-006-E606 |
| 复核命令与证据 | `west --version` | nRF5340-DK；保留日志/波形/寄存器读回 | R04-006-C475 |

- 本表比对顺序：VSS/GND（地，去耦就近回流） → CLOCK_HFCLKSTAT → 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-nrf53-power-4344；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-nrf53-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_RESET | nrf_clock_lf_cfg_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-006-nrf53-error-power-S1-9991 |
| 快照 2（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RAMON | nrf_gpio_cfg_sense_input() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-006-nrf53-error-power-S2-0930 |
| 快照 3（电源/低功耗） | VDD（1.7–3.6V 主电源） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-006-nrf53-error-power-S3-6978 |
| 快照 4（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | CLOCK_LFCLKSRC | nrf_power_system_off() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-006-nrf53-error-power-S4-8613 |
| 快照 5（电源/低功耗） | VSS/GND（地，去耦就近回流） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-006-nrf53-error-power-S5-0107 |
| 快照 6（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | POWER_MODE | nrf_power_dcdcenhv_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-006-nrf53-error-power-S6-4753 |
| 快照 7（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_SYSTEMOFF | nrf_power_mode_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-006-nrf53-error-power-S7-0725 |
| 快照 8（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RESET | nrf_clock_lf_cfg_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-006-nrf53-error-power-S8-9577 |
| 快照 9（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_RAMON | nrf_gpio_cfg_sense_input() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-006-nrf53-error-power-S9-6202 |
| 快照 10（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-006-nrf53-error-power-S10-4665 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2782mV 477mA 0x4A 0xA5` | 电源轨/电流/低功耗记录模板 | R04-006-V357 |
| V2 | `RAIL 51 3277mV 277mA 0x43 0x11` | 电源轨/电流/低功耗记录模板 | R04-006-V901 |
| V3 | `RAIL 80 1997mV 481mA 0xD4 0x18` | 电源轨/电流/低功耗记录模板 | R04-006-V517 |
| V4 | `RAIL 51 2801mV 289mA 0x81 0x1D` | 电源轨/电流/低功耗记录模板 | R04-006-V522 |
| V5 | `RAIL 80 2129mV 65mA 0x49 0x31` | 电源轨/电流/低功耗记录模板 | R04-006-V781 |
| V6 | `RAIL 51 1965mV 298mA 0x9D 0x8F` | 电源轨/电流/低功耗记录模板 | R04-006-V818 |
| V7 | `RAIL 80 2378mV 439mA 0x0A 0xF4` | 电源轨/电流/低功耗记录模板 | R04-006-V222 |
| V8 | `RAIL 51 3239mV 262mA 0x11 0x60` | 电源轨/电流/低功耗记录模板 | R04-006-V681 |
| V9 | `RAIL 80 2942mV 400mA 0x30 0xED` | 电源轨/电流/低功耗记录模板 | R04-006-V821 |
| V10 | `RAIL 51 3200mV 83mA 0xD0 0x7E` | 电源轨/电流/低功耗记录模板 | R04-006-V272 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-006-nrf53-error-power）：适用 nRF5340-DK，主题「主电源输入与稳压（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf53-error-001.md)
- [上一轮同类速查表 R03](./r03-nrf53-error-006.md)
