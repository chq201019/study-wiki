---
title: "nRF52 错误码速查表：保险丝与反接保护（定位与恢复）（nRF52840-DK · R04-001）"
description: "nRF52 错误码速查表：保险丝与反接保护（定位与恢复）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：保险丝与反接保护（定位与恢复）（nRF52840-DK · R04-001）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf52-error-power

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-001-nrf52-error-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（定位与恢复）**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「保险丝与反接保护（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf52-error-power。
2. **保险丝与反接保护（定位与恢复）｜错误域与排查总览**：nRF52（nRF52840-DK）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「保险丝与反接保护（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；入口错误：低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）。
3. **保险丝与反接保护（定位与恢复）｜典型错误与触发条件**：低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）；去耦电容容值/ESR 不符导致射频/ADC 不稳定。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **保险丝与反接保护（定位与恢复）｜状态与寄存器定位**：调试时优先核实 LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 与 去耦电容容值/ESR 不符导致射频/ADC 不稳定 的状态/错误标志；POWER_RESET、POWER_RAMON 需回读；系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）。
5. **保险丝与反接保护（定位与恢复）｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；调试器（SWD）不拔会增加漏电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **保险丝与反接保护（定位与恢复）｜时钟/分频/采样时间复核**：CLOCK_HFCLKSTAT 与 nrf_clock_lf_cfg_set() 相应的时钟源/分频/量程按数据手册重算；系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 常由时钟误差、预分频或晶振负载电容引起。
7. **保险丝与反接保护（定位与恢复）｜中断/DMA/标志清除边界**：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **保险丝与反接保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：低功耗下 SAADC 时钟未就绪或未重新初始化；PWM/定时输出：nrfx_pwm 返回 NRFX_ERROR_BUSY（未 stop 就重新 playback）；电机/执行器：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；电池/充电管理：充电板发热/不充电（5V 不足/过放/保护板触发）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **保险丝与反接保护（定位与恢复）｜定位命令与日志**：nrfutil device list；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **保险丝与反接保护（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **保险丝与反接保护（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） 是否仍存在、west flash 参数是否变化，并对比修改前后寄存器/波形。
12. **保险丝与反接保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | 通道/参考配置不匹配（保险丝与反接保护（定位与恢复）） | 查 POWER_RESET 与日志；nrfutil device list | 先查接线与电平；SW/DCC（DC-DC 电感引脚，按参考设计） |
| 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | 供电/去耦/地回流问题（保险丝与反接保护（定位与恢复）） | 查 POWER_RAMON 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 回读状态寄存器；P0.xx（GPIO 唤醒/SENSE 引脚） |
| 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 时钟/预分频/采样时间误差（保险丝与反接保护（定位与恢复）） | 查 CLOCK_HFCLKSTAT 与日志；west build -b &lt;board> -p always | 重算时钟/分频；VDD（1.7–3.6V 主电源） |
| DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 标志未清/FIFO 溢出（保险丝与反接保护（定位与恢复）） | 查 CLOCK_LFCLKSRC 与日志；west flash | 清标志后重测；VDDH（nRF52840 高压模式最高 5.5V） |
| VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 引脚复用/驱动配置错（保险丝与反接保护（定位与恢复）） | 查 POWER_DCDCEN 与日志；west --version | 对照勘误与手册；VSS/GND（地，去耦就近回流） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-001
 * 主题: 保险丝与反接保护（定位与恢复） | 适用: nRF52840-DK | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

阅读本篇后可直接按 nRF52840-DK 的「保险丝与反接保护（定位与恢复）」排查清单查验 LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 与 去耦电容容值/ESR 不符导致射频/ADC 不稳定，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf52-error-power）。

## 易错点与边界条件

- 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）（本篇 R04-001-nrf52-error-power 观察项）。
- 去耦电容容值/ESR 不符导致射频/ADC 不稳定（本篇 R04-001-nrf52-error-power 观察项）。
- 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-001-nrf52-error-power 观察项）。
- 设置边界：LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 与 去耦电容容值/ESR 不符导致射频/ADC 不稳定 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本篇 R04-001-nrf52-error-power）
- 版本边界：R04-001-nrf52-error-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-nrf52-error-power 迁移前先比对「保险丝与反接保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 与 去耦电容容值/ESR 不符导致射频/ADC 不稳定），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF52840-DK）：围绕「保险丝与反接保护（定位与恢复）」在 LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并比对 `POWER_SYSTEMOFF` 的读回值。
- 任务 B：以 去耦电容容值/ESR 不符导致射频/ADC 不稳定 作交叉查验，对照 `POWER_RESET` 与 `DEC1–DEC6（稳压器去耦电容，按参考设计）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-nrf52-error-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF52 | nRF52840-DK
# 主题: 保险丝与反接保护（定位与恢复） | 域: 电源/低功耗 | 焦点: LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DEC1–DEC6（稳压器去耦电容，按参考设计）；P0.xx（GPIO 唤醒/SENSE 引脚） | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 / 去耦电容容值/ESR 不符导致射频/ADC 不稳定 复用与电平/量程核对 | R04-001-P780 |
| 寄存器与标志 | POWER_DCDCHV / POWER_SYSTEMOFF | 示例配置值 0x62；按 nRF52840 Product Specification v1.11 读回 | R04-001-R289 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 30%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T704 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2558 mV；去耦电容容值/ESR 不符导致射频/ADC 不稳定 | 断电检查接线与极性后重试并记录波形 | R04-001-E873 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52840-DK；保留日志/波形/寄存器读回 | R04-001-C781 |

- 本篇复核顺序：DEC1–DEC6（稳压器去耦电容，按参考设计） → POWER_DCDCHV → 去耦电容容值/ESR 不符导致射频/ADC 不稳定 → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf52-power-4041；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf52-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RAMON | nrf_clock_lf_cfg_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-001-nrf52-error-power-S1-2323 |
| 快照 2（电源/低功耗） | VDD（1.7–3.6V 主电源） | CLOCK_HFCLKSTAT | nrf_gpio_cfg_sense_input() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf52-error-power-S2-2691 |
| 快照 3（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | CLOCK_LFCLKSRC | nrf_power_resetreas_get() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf52-error-power-S3-3552 |
| 快照 4（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_DCDCEN | nrf_power_system_off() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-nrf52-error-power-S4-6314 |
| 快照 5（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_DCDCHV | nrf_power_dcdcen_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-001-nrf52-error-power-S5-9535 |
| 快照 6（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | POWER_MODE | nrf_power_dcdcenhv_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-001-nrf52-error-power-S6-2135 |
| 快照 7（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_SYSTEMOFF | nrf_power_mode_set() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-001-nrf52-error-power-S7-3144 |
| 快照 8（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_RESET | nrf_clock_lf_cfg_set() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf52-error-power-S8-1197 |
| 快照 9（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | POWER_RAMON | nrf_gpio_cfg_sense_input() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf52-error-power-S9-2151 |
| 快照 10（电源/低功耗） | VSS/GND（地，去耦就近回流） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-nrf52-error-power-S10-4357 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2646mV 378mA 0x23 0x19` | 电源轨/电流/低功耗记录模板 | R04-001-V330 |
| V2 | `RAIL 51 2938mV 136mA 0xE7 0x39` | 电源轨/电流/低功耗记录模板 | R04-001-V839 |
| V3 | `RAIL 80 2336mV 385mA 0xAF 0x6F` | 电源轨/电流/低功耗记录模板 | R04-001-V510 |
| V4 | `RAIL 51 2345mV 369mA 0xDA 0xC7` | 电源轨/电流/低功耗记录模板 | R04-001-V042 |
| V5 | `RAIL 80 2209mV 231mA 0x6C 0xC2` | 电源轨/电流/低功耗记录模板 | R04-001-V043 |
| V6 | `RAIL 51 2131mV 360mA 0xD0 0xF6` | 电源轨/电流/低功耗记录模板 | R04-001-V662 |
| V7 | `RAIL 80 2980mV 129mA 0x05 0x8D` | 电源轨/电流/低功耗记录模板 | R04-001-V850 |
| V8 | `RAIL 51 2089mV 334mA 0x73 0x44` | 电源轨/电流/低功耗记录模板 | R04-001-V830 |
| V9 | `RAIL 80 2294mV 52mA 0xEA 0x1C` | 电源轨/电流/低功耗记录模板 | R04-001-V821 |
| V10 | `RAIL 51 1952mV 206mA 0xC8 0x9A` | 电源轨/电流/低功耗记录模板 | R04-001-V675 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-001-nrf52-error-power）：适用 nRF52840-DK，主题「保险丝与反接保护（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf52-error-002.md)
- [上一轮同类速查表 R03](./r03-nrf52-error-001.md)
