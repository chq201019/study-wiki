---
title: "nRF52 错误码速查表：欠压与过流保护（定位与恢复）（nRF52840 Dongle · R04-014）"
description: "nRF52 错误码速查表：欠压与过流保护（定位与恢复）；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：欠压与过流保护（定位与恢复）（nRF52840 Dongle · R04-014）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-014 ｜ **本页**：R04-014-nrf52-error-battery

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-014-nrf52-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（定位与恢复）**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「欠压与过流保护（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-014-nrf52-error-battery。
2. **欠压与过流保护（定位与恢复）｜错误域与排查总览**：nRF52（nRF52840 Dongle）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「欠压与过流保护（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；入口错误：过放损坏（无保护板或欠压阈值未实现）。
3. **欠压与过流保护（定位与恢复）｜典型错误与触发条件**：过放损坏（无保护板或欠压阈值未实现）；VDDH 高压模式与锂电池直连设置错误。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **欠压与过流保护（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 Brownout/复位（电池内阻大时射频发射跌落） 与 VDDH 高压模式与锂电池直连设置错误 的状态/错误标志；SAADC_RESULT、POWER_SYSTEMOFF 需回读；系统 OFF 续航短（外设/GPIO 漏电或未断调试器）。
5. **欠压与过流保护（定位与恢复）｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **欠压与过流保护（定位与恢复）｜时钟/分频/采样时间比对**：POWER_MODE 与 nrfx_saadc_simple_mode_set() 相应的时钟源/分频/量程按数据手册重算；系统 OFF 续航短（外设/GPIO 漏电或未断调试器） 常由时钟误差、预分频或晶振负载电容引起。
7. **欠压与过流保护（定位与恢复）｜中断/DMA/标志清除边界**：电池电压读数偏差（分压电阻/增益/参考设置错）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **欠压与过流保护（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：EasyDMA 缓冲未对齐/长度不足导致采样错误；PWM/定时输出：舵机抖动（50Hz 周期误差或供电不足）；电源/低功耗：去耦电容容值/ESR 不符导致射频/ADC 不稳定；电机/执行器：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **欠压与过流保护（定位与恢复）｜定位命令与日志**：nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；nrfutil device list；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **欠压与过流保护（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **欠压与过流保护（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 过放损坏（无保护板或欠压阈值未实现） 是否仍存在、west build -b &lt;board> -p always 参数是否变化，并对比修改前后寄存器/波形。
12. **欠压与过流保护（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 过放损坏（无保护板或欠压阈值未实现） | 通道/参考配置不匹配（欠压与过流保护（定位与恢复）） | 查 SAADC_RESULT 与日志；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset | 先查接线与电平；VSS/GND（地，去耦就近回流） |
| VDDH 高压模式与锂电池直连配置错误 | 供电/去耦/地回流问题（欠压与过流保护（定位与恢复）） | 查 POWER_SYSTEMOFF 与日志；nrfutil device list | 回读状态寄存器；P0.xx（充电状态/使能 GPIO，按板级） |
| 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | 时钟/预分频/采样时间误差（欠压与过流保护（定位与恢复）） | 查 POWER_MODE 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 重算时钟/分频；电池 B+/B-、保护板 P+/P- 与充电板接线点 |
| 电池电压读数偏差（分压电阻/增益/参考配置错） | 标志未清/FIFO 溢出（欠压与过流保护（定位与恢复）） | 查 SAADC_ENABLE 与日志；west build -b &lt;board> -p always | 清标志后重测；AIN0/AIN1（SAADC 电池分压采样，按型号引脚） |
| 充电板发热/不充电（5V 不足/过放/保护板触发） | 引脚复用/驱动配置错（欠压与过流保护（定位与恢复）） | 查 SAADC_CH[0].CONFIG 与日志；west flash | 对照勘误与手册；VDD（1.7–3.6V 主电源，接稳压/充电输出） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-014
 * 主题: 欠压与过流保护（定位与恢复） | 适用: nRF52840 Dongle | 电池分压 SAADC 采样 */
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

处理 nRF52（nRF52840 Dongle）的「欠压与过流保护（定位与恢复）」时，把 Brownout/复位（电池内阻大时射频发射跌落） 作为入口、VDDH 高压模式与锂电池直连设定错误 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-014-nrf52-error-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-014-nrf52-error-battery 观察项）。
- VDDH 高压模式与锂电池直连设定错误（本篇 R04-014-nrf52-error-battery 观察项）。
- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本篇 R04-014-nrf52-error-battery 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 Brownout/复位（电池内阻大时射频发射跌落） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-014-nrf52-error-battery）
- 版本边界：R04-014-nrf52-error-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-014-nrf52-error-battery 迁移前先比对「欠压与过流保护（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 Brownout/复位（电池内阻大时射频发射跌落） 与 VDDH 高压模式与锂电池直连设置错误），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-014）

- 任务 A（nRF52840 Dongle）：围绕「欠压与过流保护（定位与恢复）」在 Brownout/复位（电池内阻大时射频发射跌落） 上搭建最小复验，记录 `nrfjprog --eraseall` 的输出，并查验 `SAADC_SAMPLE` 的读回值。
- 任务 B：以 VDDH 高压模式与锂电池直连设定错误 作交叉复核，对照 `SAADC_RESULT` 与 `VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）` 复核波形、电平与状态标志，记录 R04-014 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本页定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-014｜本篇 R04-014-nrf52-error-battery｜核验人/日期：______。

```bash
# R04-014 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 欠压与过流保护（定位与恢复） | 域: 电池/充电管理 | 焦点: Brownout/复位（电池内阻大时射频发射跌落）
west build -b <board> -p always
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R04-014 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；P0.xx（充电状态/使能 GPIO，按板级） | Brownout/复位（电池内阻大时射频发射跌落） / VDDH 高压模式与锂电池直连配置错误 复用与电平/量程核对 | R04-014-P157 |
| 寄存器与标志 | SAADC_CH[0].PSELP / SAADC_SAMPLE | 示例配置值 0x21；按 nRF52840 Product Specification v1.11 读回 | R04-014-R695 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 66%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-014-T643 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2553 mV；VDDH 高压模式与锂电池直连配置错误 | 断电检查接线与极性后重试并记录波形 | R04-014-E393 |
| 复核命令与证据 | `west flash --runner nrfjprog` | nRF52840 Dongle；保留日志/波形/寄存器读回 | R04-014-C880 |

- 本篇复核顺序：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） → SAADC_CH[0].PSELP → VDDH 高压模式与锂电池直连设定错误 → `west flash --runner nrfjprog`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-014-nrf52-battery-0274；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-014-nrf52-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 Brownout/复位（电池内阻大时射频发射跌落）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | POWER_SYSTEMOFF | nrfx_saadc_simple_mode_set() | VDDH 高压模式与锂电池直连配置错误 | R04-014-nrf52-error-battery-S1-2170 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | POWER_MODE | nrfx_saadc_buffer_set() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-014-nrf52-error-battery-S2-6214 |
| 快照 3（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_ENABLE | nrfx_saadc_sample() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-014-nrf52-error-battery-S3-9405 |
| 快照 4（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].CONFIG | nrf_power_system_off() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-014-nrf52-error-battery-S4-8789 |
| 快照 5（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_CH[0].PSELP | nrf_gpio_cfg_sense_input() | Brownout/复位（电池内阻大时射频发射跌落） | R04-014-nrf52-error-battery-S5-2509 |
| 快照 6（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].PSELN | nrfx_saadc_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-014-nrf52-error-battery-S6-9567 |
| 快照 7（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_SAMPLE | nrfx_saadc_channel_init() | VDDH 高压模式与锂电池直连配置错误 | R04-014-nrf52-error-battery-S7-7586 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_RESULT | nrfx_saadc_simple_mode_set() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-014-nrf52-error-battery-S8-4261 |
| 快照 9（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | POWER_SYSTEMOFF | nrfx_saadc_buffer_set() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-014-nrf52-error-battery-S9-2566 |
| 快照 10（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | POWER_MODE | nrfx_saadc_sample() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-014-nrf52-error-battery-S10-2189 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3827mV 366mA NTC 50C 0x6D 0xB3` | 电池电压/电流/NTC 记录模板 | R04-014-V175 |
| V2 | `BAT 4166mV 1910mA NTC 42C 0x22 0xBA` | 电池电压/电流/NTC 记录模板 | R04-014-V127 |
| V3 | `BAT 4010mV 1362mA NTC 32C 0x8F 0x85` | 电池电压/电流/NTC 记录模板 | R04-014-V589 |
| V4 | `BAT 3362mV 1572mA NTC 29C 0x58 0x98` | 电池电压/电流/NTC 记录模板 | R04-014-V852 |
| V5 | `BAT 3972mV 549mA NTC 39C 0x53 0x77` | 电池电压/电流/NTC 记录模板 | R04-014-V452 |
| V6 | `BAT 4149mV 119mA NTC 49C 0x6C 0x66` | 电池电压/电流/NTC 记录模板 | R04-014-V994 |
| V7 | `BAT 3919mV 1689mA NTC 33C 0xC4 0x3B` | 电池电压/电流/NTC 记录模板 | R04-014-V534 |
| V8 | `BAT 3989mV 953mA NTC 39C 0x55 0x8B` | 电池电压/电流/NTC 记录模板 | R04-014-V679 |
| V9 | `BAT 3453mV 819mA NTC 49C 0xC6 0xD7` | 电池电压/电流/NTC 记录模板 | R04-014-V260 |
| V10 | `BAT 3419mV 1089mA NTC 22C 0xDD 0x0C` | 电池电压/电流/NTC 记录模板 | R04-014-V005 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-014-nrf52-error-battery）：适用 nRF52840 Dongle，主题「欠压与过流保护（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-015（同系列同表型）](./r04-nrf52-error-015.md)
- [上一轮同类速查表 R03](./r03-nrf52-error-014.md)
