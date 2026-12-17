---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（nRF5340 ↔ nRF54 · R04-004）"
description: "nRF5340 ↔ nRF54 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：模拟电源 AVCC/VDDA 与参考（定位与恢复）（nRF5340 ↔ nRF54 · R04-004）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-nrf-cross-error-power

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF5340 ↔ nRF54：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：错误码（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-004-nrf-cross-error-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（定位与恢复）**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（定位与恢复）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-nrf-cross-error-power。
2. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜错误域与排查总览**：nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「模拟电源 AVCC/VDDA 与参考（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF5340 ↔ nRF54：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；入口错误：nRF5340：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常。
3. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜典型错误与触发条件**：nRF5340：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常；nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜状态与寄存器定位**：先复核 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 与 nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 的状态/错误标志；nRF5340：POWER_MODE、nRF5340：POWER_SYSTEMOFF 需回读；nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）。
5. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜电气与接线排查**：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；调试器与未用外设会影响低功耗电流。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜时钟/分频/采样时间复核**：nRF5340：POWER_RESET 与 nRF5340：nrf_power_system_off() 相应的时钟源/分频/量程按数据手册重算；nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 常由时钟误差、预分频或晶振负载电容引起。
7. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜中断/DMA/标志清除边界**：nRF54：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；PWM/定时输出：nRF54：nrfx_pwm 返回 NRFX_ERROR_INVALID_STATE（未初始化/播放中）；电机/执行器：nRF54：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：nRF54：Brownout/复位（电池内阻大时射频发射跌落）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜定位命令与日志**：west --version；west build -b &lt;board> -p always；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜迁移/升级后的回归**：本表为跨平台对照，涉及 nRF5340 与 nRF54；SDK/芯片升级后重新测试 nRF5340：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常 是否仍存在、west --version 参数是否变化，并对比修改前后寄存器/波形。
12. **模拟电源 AVCC/VDDA 与参考（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF5340：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 通道/参考配置不匹配（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 nRF5340：POWER_MODE 与日志；west --version | 先查接线与电平；nRF5340：VDD（1.7–3.6V 主电源） |
| nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 供电/去耦/地回流问题（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 nRF5340：POWER_SYSTEMOFF 与日志；west build -b &lt;board> -p always | 回读状态寄存器；nRF5340：VDDH（高压模式最高 5.5V，按型号） |
| nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 时钟/预分频/采样时间误差（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 nRF5340：POWER_RESET 与日志；west flash | 重算时钟/分频；nRF5340：VSS/GND（地，去耦就近回流） |
| nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 标志未清/FIFO 溢出（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 nRF5340：POWER_RAMON 与日志；west --version | 清标志后重测；nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） |
| nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 引脚复用/驱动配置错（模拟电源 AVCC/VDDA 与参考（定位与恢复）） | 查 nRF54：POWER_MODE 与日志；west build -b &lt;board> -p always | 对照勘误与手册；nRF54：VDD（1.7–3.6V 主电源） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-004
 * 主题: 模拟电源 AVCC/VDDA 与参考（定位与恢复） | 适用: nRF5340 ↔ nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-004
 * 主题: 模拟电源 AVCC/VDDA 与参考（定位与恢复） | 适用: nRF5340 ↔ nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

本篇面向 nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）的「模拟电源 AVCC/VDDA 与参考（定位与恢复）」场景，先锁定焦点资源 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 与 nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号），再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 nRF5340 与 nRF54；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-nrf-cross-error-power）。

## 易错点与边界条件

- nRF5340：VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常（本页 R04-004-nrf-cross-error-power 观察项）。
- nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本页 R04-004-nrf-cross-error-power 观察项）。
- nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）（本页 R04-004-nrf-cross-error-power 观察项）。
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「模拟电源 AVCC/VDDA 与参考（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-004-nrf-cross-error-power）
- 版本边界：R04-004-nrf-cross-error-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF5340 与 nRF54；本表 R04-004-nrf-cross-error-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 与 nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（nRF5340 ↔ nRF54）：围绕「模拟电源 AVCC/VDDA 与参考（定位与恢复）」在 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） 上搭建最小复验，记录 `west --version` 的输出，并比对 `nRF54：POWER_RAMON` 的读回值。
- 任务 B：以 nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 作交叉排查，对照 `nRF5340：POWER_MODE` 与 `nRF54：VDDH（高压模式最高 5.5V，按型号）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「nRF5340：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-nrf-cross-error-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: 模拟电源 AVCC/VDDA 与参考（定位与恢复） | 域: 电源/低功耗 | 焦点: nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失）
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：VDDH（高压模式最高 5.5V，按型号）；nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） / nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） 复用与电平/量程核对 | R04-004-P831 |
| 寄存器与标志 | nRF54：POWER_SYSTEMOFF / nRF54：POWER_RAMON | 示例配置值 0x19；按 nRF5340 Product Specification v1.8 读回 | R04-004-R794 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 58%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T126 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2609 mV；nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | 断电检查接线与极性后重试并记录波形 | R04-004-E988 |
| 复核命令与证据 | `west --version` | nRF5340 ↔ nRF54；保留日志/波形/寄存器读回 | R04-004-C802 |

- 本篇查验顺序：nRF5340：VDDH（高压模式最高 5.5V，按型号） → nRF54：POWER_SYSTEMOFF → nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-nrf-cross-power-6079；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-nrf-cross-error-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF5340：POWER_SYSTEMOFF | nRF5340：nrf_power_mode_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-004-nrf-cross-error-power-S1-4402 |
| 快照 2（电源/低功耗） | nRF5340：VDD（1.7–3.6V 主电源） | nRF5340：POWER_RESET | nRF54：nrf_power_system_off() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-004-nrf-cross-error-power-S2-3311 |
| 快照 3（电源/低功耗） | nRF5340：VDDH（高压模式最高 5.5V，按型号） | nRF5340：POWER_RAMON | nRF54：nrf_power_dcdcen_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-004-nrf-cross-error-power-S3-0197 |
| 快照 4（电源/低功耗） | nRF5340：VSS/GND（地，去耦就近回流） | nRF54：POWER_MODE | nRF54：nrf_power_dcdcenhv_set() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-004-nrf-cross-error-power-S4-4849 |
| 快照 5（电源/低功耗） | nRF5340：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF54：POWER_SYSTEMOFF | nRF54：nrf_power_mode_set() | nRF5340：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-004-nrf-cross-error-power-S5-5220 |
| 快照 6（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | nRF5340：nrf_power_system_off() | nRF5340：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-004-nrf-cross-error-power-S6-4986 |
| 快照 7（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | nRF5340：nrf_power_dcdcen_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-004-nrf-cross-error-power-S7-6350 |
| 快照 8（电源/低功耗） | nRF54：VSS/GND（地，去耦就近回流） | nRF5340：POWER_MODE | nRF5340：nrf_power_dcdcenhv_set() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-004-nrf-cross-error-power-S8-3896 |
| 快照 9（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF5340：POWER_SYSTEMOFF | nRF5340：nrf_power_mode_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-004-nrf-cross-error-power-S9-2011 |
| 快照 10（电源/低功耗） | nRF5340：VDD（1.7–3.6V 主电源） | nRF5340：POWER_RESET | nRF54：nrf_power_system_off() | nRF5340：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-004-nrf-cross-error-power-S10-2058 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3100mV 475mA 0x17 0x1F` | 电源轨/电流/低功耗记录模板 | R04-004-V650 |
| V2 | `RAIL 51 1895mV 209mA 0xDE 0x24` | 电源轨/电流/低功耗记录模板 | R04-004-V532 |
| V3 | `RAIL 80 2829mV 155mA 0xD5 0xB4` | 电源轨/电流/低功耗记录模板 | R04-004-V444 |
| V4 | `RAIL 51 2715mV 317mA 0x20 0x8B` | 电源轨/电流/低功耗记录模板 | R04-004-V876 |
| V5 | `RAIL 80 3117mV 48mA 0x74 0x90` | 电源轨/电流/低功耗记录模板 | R04-004-V884 |
| V6 | `RAIL 51 3088mV 470mA 0x4D 0xE5` | 电源轨/电流/低功耗记录模板 | R04-004-V978 |
| V7 | `RAIL 80 2850mV 331mA 0x72 0xA3` | 电源轨/电流/低功耗记录模板 | R04-004-V505 |
| V8 | `RAIL 51 1931mV 447mA 0x1C 0x1B` | 电源轨/电流/低功耗记录模板 | R04-004-V246 |
| V9 | `RAIL 80 1807mV 286mA 0x6A 0x55` | 电源轨/电流/低功耗记录模板 | R04-004-V886 |
| V10 | `RAIL 51 2306mV 118mA 0xC8 0xED` | 电源轨/电流/低功耗记录模板 | R04-004-V833 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-004-nrf-cross-error-power）：适用 nRF5340 ↔ nRF54，主题「模拟电源 AVCC/VDDA 与参考（定位与恢复）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf-cross-error-001.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-error-004.md)
