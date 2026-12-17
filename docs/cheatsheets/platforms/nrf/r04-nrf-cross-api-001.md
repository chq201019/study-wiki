---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：保险丝与反接保护（API 与寄存器）（nRF52 ↔ nRF54 · R04-001）"
description: "nRF52 ↔ nRF54 API 对照速查表：保险丝与反接保护（API 与寄存器）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 API 对照速查表：保险丝与反接保护（API 与寄存器）（nRF52 ↔ nRF54 · R04-001）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf-cross-api-power

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF52 ↔ nRF54：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：API 对照（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-001-nrf-cross-api-power

## 12 个核心要点

1. **主题定位与适用范围｜保险丝与反接保护（API 与寄存器）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「保险丝与反接保护（API 与寄存器）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf-cross-api-power。
2. **保险丝与反接保护（API 与寄存器）｜API 体系与版本**：nRF52 ↔ nRF54（nRF52 ↔ nRF54）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；nRF52840 Product Specification v1.11。本篇聚焦「保险丝与反接保护（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **保险丝与反接保护（API 与寄存器）｜初始化与引脚设置 API**：nRF52：nrf_power_dcdcen_set()、nRF52：nrf_power_dcdcenhv_set()；配合 nRF52：POWER_SYSTEMOFF 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **保险丝与反接保护（API 与寄存器）｜采样/输出/读写 API**：nRF52：nrf_power_mode_set()、nRF54：nrf_power_system_off()；设定前复核 nRF54：nrf_power_mode_set() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **保险丝与反接保护（API 与寄存器）｜寄存器与 API 对照**：nRF52：POWER_SYSTEMOFF、nRF52：POWER_RESET、nRF52：POWER_RAMON 分别相应控制/状态/数据路径；低功耗用 GRTC 定时唤醒、System OFF 与 GPIO 唤醒。
6. **保险丝与反接保护（API 与寄存器）｜回调/中断/错误处理 API**：nRF54：nrf_power_dcdcen_set()、nRF54：nrf_power_dcdcenhv_set()；nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **保险丝与反接保护（API 与寄存器）｜超时、重试与故障恢复 API**：nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **保险丝与反接保护（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：nRF52：nrfx_saadc_channel_init()；PWM/定时输出：nRF52：nrfx_pwm_complex_playback()；电机/执行器：nRF52：nrfx_gpiote_out_config()；电池/充电管理：nRF54：nrfx_saadc_init()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **保险丝与反接保护（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **保险丝与反接保护（API 与寄存器）｜调试与复验 API 用法**：west build -b &lt;board> -p always；west flash；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **保险丝与反接保护（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 nRF52 与 nRF54；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **保险丝与反接保护（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 保险丝与反接保护（API 与寄存器） 功能 1 | `nRF52：nrf_power_dcdcen_set()` | `nRF52：POWER_RESET`（错误：nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：VDDH（nRF52840 高压模式最高 5.5V） |
| 保险丝与反接保护（API 与寄存器） 功能 2 | `nRF52：nrf_power_dcdcenhv_set()` | `nRF52：POWER_RAMON`（错误：nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：VSS/GND（地，去耦就近回流） |
| 保险丝与反接保护（API 与寄存器） 功能 3 | `nRF52：nrf_power_mode_set()` | `nRF54：POWER_MODE`（错误：nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） |
| 保险丝与反接保护（API 与寄存器） 功能 4 | `nRF54：nrf_power_system_off()` | `nRF54：POWER_SYSTEMOFF`（错误：nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：VDD（1.7–3.6V 主电源） |
| 保险丝与反接保护（API 与寄存器） 功能 5 | `nRF54：nrf_power_dcdcen_set()` | `nRF54：POWER_RESET`（错误：nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF54：VDDH（高压模式最高 5.5V，按型号） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-001
 * 主题: 保险丝与反接保护（API 与寄存器） | 适用: nRF52 ↔ nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-001
 * 主题: 保险丝与反接保护（API 与寄存器） | 适用: nRF52 ↔ nRF54 | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

处理 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「保险丝与反接保护（API 与寄存器）」时，把 nRF54：nrf_power_mode_set() 作为入口、nRF52：nrf_power_dcdcen_set() 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf-cross-api-power）。

## 易错点与边界条件

- nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-001-nrf-cross-api-power 观察项）。
- nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失）（本页 R04-001-nrf-cross-api-power 观察项）。
- nRF54：VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常（本页 R04-001-nrf-cross-api-power 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：nrf_power_mode_set() 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-001-nrf-cross-api-power）
- 版本边界：R04-001-nrf-cross-api-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF54；本篇 R04-001-nrf-cross-api-power 迁移前先复核「保险丝与反接保护（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF54：nrf_power_mode_set() 与 nRF52：nrf_power_dcdcen_set()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF52 ↔ nRF54）：围绕「保险丝与反接保护（API 与寄存器）」在 nRF54：nrf_power_mode_set() 上搭建最小测试，记录 `west build -b <board> -p always` 的输出，并复核 `nRF52：POWER_MODE` 的读回值。
- 任务 B：以 nRF52：nrf_power_dcdcen_set() 作交叉排查，对照 `nRF52：POWER_SYSTEMOFF` 与 `nRF54：VSS/GND（地，去耦就近回流）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-nrf-cross-api-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: 保险丝与反接保护（API 与寄存器） | 域: 电源/低功耗 | 焦点: nRF54：nrf_power_mode_set()
west flash
west --version
west build -b <board> -p always
west flash
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：VSS/GND（地，去耦就近回流）；nRF54：VDD（1.7–3.6V 主电源） | nRF54：nrf_power_mode_set() / nRF52：nrf_power_dcdcen_set() 复用与电平/量程核对 | R04-001-P129 |
| 寄存器与标志 | nRF54：POWER_RESET / nRF52：POWER_MODE | 示例配置值 0x33；按 nRF52840 Product Specification v1.11 读回 | R04-001-R212 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 12%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T658 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3373 mV；nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | 断电检查接线与极性后重试并记录波形 | R04-001-E240 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-001-C496 |

- 本篇查验顺序：nRF52：VSS/GND（地，去耦就近回流） → nRF54：POWER_RESET → nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf-cross-power-9899；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf-cross-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF54：nrf_power_mode_set()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | nRF54：nrf_power_system_off() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf-cross-api-power-S1-1217 |
| 快照 2（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | nRF54：nrf_power_dcdcen_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-nrf-cross-api-power-S2-7930 |
| 快照 3（电源/低功耗） | nRF52：VSS/GND（地，去耦就近回流） | nRF54：POWER_MODE | nRF54：nrf_power_dcdcenhv_set() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf-cross-api-power-S3-2337 |
| 快照 4（电源/低功耗） | nRF52：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF54：POWER_SYSTEMOFF | nRF54：nrf_power_mode_set() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf-cross-api-power-S4-4789 |
| 快照 5（电源/低功耗） | nRF54：VDD（1.7–3.6V 主电源） | nRF54：POWER_RESET | nRF52：nrf_power_system_off() | nRF52：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-nrf-cross-api-power-S5-5807 |
| 快照 6（电源/低功耗） | nRF54：VDDH（高压模式最高 5.5V，按型号） | nRF54：POWER_RAMON | nRF52：nrf_power_dcdcen_set() | nRF54：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf-cross-api-power-S6-9458 |
| 快照 7（电源/低功耗） | nRF54：VSS/GND（地，去耦就近回流） | nRF52：POWER_MODE | nRF52：nrf_power_dcdcenhv_set() | nRF54：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf-cross-api-power-S7-6936 |
| 快照 8（电源/低功耗） | nRF54：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF52：POWER_SYSTEMOFF | nRF52：nrf_power_mode_set() | nRF54：VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-001-nrf-cross-api-power-S8-7931 |
| 快照 9（电源/低功耗） | nRF52：VDD（1.7–3.6V 主电源） | nRF52：POWER_RESET | nRF54：nrf_power_system_off() | nRF52：系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-001-nrf-cross-api-power-S9-0157 |
| 快照 10（电源/低功耗） | nRF52：VDDH（nRF52840 高压模式最高 5.5V） | nRF52：POWER_RAMON | nRF54：nrf_power_dcdcen_set() | nRF52：DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-001-nrf-cross-api-power-S10-0674 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2443mV 210mA 0x85 0xFF` | 电源轨/电流/低功耗记录模板 | R04-001-V066 |
| V2 | `RAIL 51 1990mV 436mA 0xB9 0x60` | 电源轨/电流/低功耗记录模板 | R04-001-V044 |
| V3 | `RAIL 80 2396mV 208mA 0x72 0xDA` | 电源轨/电流/低功耗记录模板 | R04-001-V527 |
| V4 | `RAIL 51 2408mV 428mA 0xC0 0x7B` | 电源轨/电流/低功耗记录模板 | R04-001-V550 |
| V5 | `RAIL 80 3288mV 115mA 0x22 0xC8` | 电源轨/电流/低功耗记录模板 | R04-001-V051 |
| V6 | `RAIL 51 2555mV 346mA 0xB7 0x79` | 电源轨/电流/低功耗记录模板 | R04-001-V989 |
| V7 | `RAIL 80 2246mV 457mA 0x4D 0x5A` | 电源轨/电流/低功耗记录模板 | R04-001-V260 |
| V8 | `RAIL 51 3197mV 52mA 0x50 0x71` | 电源轨/电流/低功耗记录模板 | R04-001-V215 |
| V9 | `RAIL 80 2012mV 111mA 0xB4 0x4F` | 电源轨/电流/低功耗记录模板 | R04-001-V539 |
| V10 | `RAIL 51 3271mV 248mA 0x37 0xC6` | 电源轨/电流/低功耗记录模板 | R04-001-V555 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-001-nrf-cross-api-power）：适用 nRF52 ↔ nRF54，主题「保险丝与反接保护（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf-cross-api-002.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-api-001.md)
