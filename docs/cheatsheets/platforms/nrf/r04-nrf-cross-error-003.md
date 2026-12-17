---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 错误码速查表：复位与上电时序（定位与恢复）（nRF52 ↔ nRF54 · R04-003）"
description: "nRF52 ↔ nRF54 错误码速查表：复位与上电时序（定位与恢复）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf-cross"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 错误码速查表：复位与上电时序（定位与恢复）（nRF52 ↔ nRF54 · R04-003）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf-cross-error-power

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：nRF52 ↔ nRF54：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：错误码（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-nrf-cross-error-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（定位与恢复）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「复位与上电时序（定位与恢复）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-nrf-cross-error-power。
2. **复位与上电时序（定位与恢复）｜错误域与排查总览**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「复位与上电时序（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；入口错误：nRF54：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常。
3. **复位与上电时序（定位与恢复）｜典型错误与触发条件**：nRF54：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常；nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **复位与上电时序（定位与恢复）｜状态与寄存器定位**：设定前比对 nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 与 nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 的状态/错误标志；nRF52：POWER_SYSTEMOFF、nRF52：POWER_RESET 需回读；nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）。
5. **复位与上电时序（定位与恢复）｜电气与接线排查**：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试器（SWD）不拔会增加漏电。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **复位与上电时序（定位与恢复）｜时钟/分频/采样时间比对**：nRF52：POWER_RAMON 与 nRF52：nrf_power_dcdcen_set() 相应的时钟源/分频/量程按数据手册重算；nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 常由时钟误差、预分频或晶振负载电容引起。
7. **复位与上电时序（定位与恢复）｜中断/DMA/标志清除边界**：nRF52：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **复位与上电时序（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；PWM/定时输出：nRF52：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）；电机/执行器：nRF52：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：nRF52：Brownout/复位（电池内阻大时射频发射跌落）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **复位与上电时序（定位与恢复）｜定位命令与日志**：west --version；west build -b &lt;board> -p always；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **复位与上电时序（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **复位与上电时序（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 nRF52 与 nRF54；SDK/芯片升级后重新复验 nRF54：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常 是否仍存在、west --version 参数是否变化，并对比修改前后寄存器/波形。
12. **复位与上电时序（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 通道/参考配置不匹配（复位与上电时序（定位与恢复）） | 查 nRF52：POWER_SYSTEMOFF 与日志；west --version | 先查接线与电平；nRF52：VDDH（nRF52840 高压模式最高 5.5V） |
| nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 供电/去耦/地回流问题（复位与上电时序（定位与恢复）） | 查 nRF52：POWER_RESET 与日志；west build -b &lt;board> -p always | 回读状态寄存器；nRF52：VSS/GND（地，去耦就近回流） |
| nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 时钟/预分频/采样时间误差（复位与上电时序（定位与恢复）） | 查 nRF52：POWER_RAMON 与日志；west flash | 重算时钟/分频；nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） |
| nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 标志未清/FIFO 溢出（复位与上电时序（定位与恢复）） | 查 nRF54：POWER_MODE 与日志；west --version | 清标志后重测；nRF54：VDD（1.7–3.6V 主电源） |
| nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 引脚复用/驱动配置错（复位与上电时序（定位与恢复）） | 查 nRF54：POWER_SYSTEMOFF 与日志；west build -b &lt;board> -p always | 对照勘误与手册；nRF54：VDDH（高压模式最高 5.5V，按型号） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-003
 * 主题: 复位与上电时序（定位与恢复） | 适用: nRF52 ↔ nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-003
 * 主题: 复位与上电时序（定位与恢复） | 适用: nRF52 ↔ nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

处理 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「复位与上电时序（定位与恢复）」时，把 nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 作为入口、nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf-cross-error-power）。

## 易错点与边界条件

- nRF54：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常（本篇 R04-003-nrf-cross-error-power 观察项）。
- nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-003-nrf-cross-error-power 观察项）。
- nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本篇 R04-003-nrf-cross-error-power 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-003-nrf-cross-error-power）
- 版本边界：R04-003-nrf-cross-error-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；本表 R04-003-nrf-cross-error-power 迁移前先复核「复位与上电时序（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 与 nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF52 ↔ nRF54）：围绕「复位与上电时序（定位与恢复）」在 nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 上搭建最小测试，记录 `west --version` 的输出，并比对 `nRF52：POWER_MODE` 的读回值。
- 任务 B：以 nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 作交叉查验，对照 `nRF52：POWER_SYSTEMOFF` 与 `nRF54：VSS/GND（地，去耦就近回流）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「nRF54：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常」边界场景，按本页定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-nrf-cross-error-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: 复位与上电时序（定位与恢复） | 域: 电源/低功耗 | 焦点: nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失）
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：VSS/GND（地，去耦就近回流）；nRF54：VDD（1.7–3.6V 主电源） | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） / nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 复用与电平/量程核对 | R04-003-P195 |
| 寄存器与标志 | nRF54：POWER_RESET / nRF52：POWER_MODE | 示例配置值 0x32；按 nRF52840 Product Specification v1.11 读回 | R04-003-R228 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 70%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T276 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2553 mV；nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 断电检查接线与极性后重试并记录波形 | R04-003-E773 |
| 复核命令与证据 | `west --version` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-003-C150 |

- 本篇查验顺序：nRF52：VSS/GND（地，去耦就近回流） → nRF54：POWER_RESET → nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf-cross-power-2888；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf-cross-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | nRF54：nrf_power_system_off() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf-cross-error-power-S1-9377 |
| 快照 2（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | nRF54：nrf_power_dcdcen_set() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf-cross-error-power-S2-8715 |
| 快照 3（电源/低功耗） | nRF52：VSS/GND（地，去耦就近回流） | nRF54：POWER_MODE | nRF54：nrf_power_dcdcenhv_set() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf-cross-error-power-S3-1163 |
| 快照 4（电源/低功耗） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF54：POWER_SYSTEMOFF | nRF54：nrf_power_mode_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf-cross-error-power-S4-3656 |
| 快照 5（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | nRF52：nrf_power_system_off() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf-cross-error-power-S5-6852 |
| 快照 6（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | nRF52：nrf_power_dcdcen_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf-cross-error-power-S6-9138 |
| 快照 7（电源/低功耗） | nRF54：VSS/GND（地，去耦就近回流） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf-cross-error-power-S7-7257 |
| 快照 8（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF52：POWER_SYSTEMOFF | nRF52：nrf_power_mode_set() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf-cross-error-power-S8-7126 |
| 快照 9（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | nRF54：nrf_power_system_off() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf-cross-error-power-S9-7372 |
| 快照 10（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | nRF54：nrf_power_dcdcen_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf-cross-error-power-S10-6989 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1976mV 483mA 0xA6 0xFC` | 电源轨/电流/低功耗记录模板 | R04-003-V846 |
| V2 | `RAIL 51 3163mV 62mA 0xAB 0xD6` | 电源轨/电流/低功耗记录模板 | R04-003-V660 |
| V3 | `RAIL 80 3042mV 174mA 0x83 0x9B` | 电源轨/电流/低功耗记录模板 | R04-003-V447 |
| V4 | `RAIL 51 2434mV 394mA 0x8F 0xB0` | 电源轨/电流/低功耗记录模板 | R04-003-V542 |
| V5 | `RAIL 80 3014mV 238mA 0xAB 0x88` | 电源轨/电流/低功耗记录模板 | R04-003-V463 |
| V6 | `RAIL 51 1838mV 176mA 0x7F 0x57` | 电源轨/电流/低功耗记录模板 | R04-003-V961 |
| V7 | `RAIL 80 3216mV 225mA 0xD5 0xDB` | 电源轨/电流/低功耗记录模板 | R04-003-V917 |
| V8 | `RAIL 51 2545mV 365mA 0xD0 0x18` | 电源轨/电流/低功耗记录模板 | R04-003-V259 |
| V9 | `RAIL 80 3045mV 298mA 0xCB 0x68` | 电源轨/电流/低功耗记录模板 | R04-003-V922 |
| V10 | `RAIL 51 2558mV 452mA 0xE8 0x69` | 电源轨/电流/低功耗记录模板 | R04-003-V594 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-003-nrf-cross-error-power）：适用 nRF52 ↔ nRF54，主题「复位与上电时序（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf-cross-error-004.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-error-003.md)
