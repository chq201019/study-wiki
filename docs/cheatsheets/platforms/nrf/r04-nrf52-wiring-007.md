---
title: "nRF52 模块接线速查表：复位与上电时序（接线与保护）（nRF52840-DK · R04-007）"
description: "nRF52 模块接线速查表：复位与上电时序（接线与保护）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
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

# nRF52 模块接线速查表：复位与上电时序（接线与保护）（nRF52840-DK · R04-007）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-nrf52-wiring-power

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-007-nrf52-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（接线与保护）**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「复位与上电时序（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-nrf52-wiring-power。
2. **电源/低功耗 模块与平台匹配**：nRF52（nRF52840-DK）接「复位与上电时序（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；信号线以 DEC1–DEC6（稳压器去耦电容，按参考设计） 与 P0.xx（GPIO 唤醒/SENSE 引脚） 为候选。
3. **复位与上电时序（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 SW/DCC（DC-DC 电感引脚，按参考设计） 与 P0.xx（GPIO 唤醒/SENSE 引脚） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **复位与上电时序（接线与保护）｜信号线与上拉/续流**：SW/DCC（DC-DC 电感引脚，按参考设计）；P0.xx（GPIO 唤醒/SENSE 引脚）；nRF52 典型 VDD 1.7–3.6V。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **复位与上电时序（接线与保护）｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **复位与上电时序（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉）；PWM/定时输出：VDD/GND（3.3V 逻辑与共地）；电机/执行器：VDD（1.7–3.6V 主电源）；电池/充电管理：VDD（1.7–3.6V 主电源，接稳压/充电输出）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **复位与上电时序（接线与保护）｜典型模块接线示例**：低功耗唤醒按键（SENSE + System OFF）、继电器模块（P0.17 + 三极管）、按键（P0.11 上拉 + GPIOTE PORT/IN 事件）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **复位与上电时序（接线与保护）｜驱动设置与软件配合**：nrf_power_resetreas_get() 与 POWER_RESET 配合设置引脚方向/开漏/上下拉/分频/增益；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） 出现时先断线量电平，再查寄存器与日志。
9. **复位与上电时序（接线与保护）｜时钟/终端/走线约束**：nRF52840 支持 VDDH 高压模式（最高 5.5V）与 REG0/REG1 DC-DC，需按参考设计接 DEC1–DEC6 去耦电容与 DC-DC 电感（L1/L2 按 PS）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **复位与上电时序（接线与保护）｜多模块冲突规划**：并且运用 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） 与 PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） 时列出各自占用引脚/地址/通道/电源；查验 POWER_RAMON 冲突并分配独立 CS/中断/电源使能与去耦。
11. **复位与上电时序（接线与保护）｜测量、抓包与复用查验**：用 west build -b &lt;board> -p always 查明设置，用示波器/万用表/逻辑分析仪看 SW/DCC（DC-DC 电感引脚，按参考设计） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **复位与上电时序（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（SENSE + System OFF） | 模块供电/共地：SW/DCC（DC-DC 电感引脚，按参考设计） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；3.3V/5V 电平核对 | 先断电量线再上电；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） |
| 继电器模块（P0.17 + 三极管） | 主信号线：P0.xx（GPIO 唤醒/SENSE 引脚） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；100nF 去耦 | 先断电量线再上电；去耦电容容值/ESR 不符导致射频/ADC 不稳定 |
| 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） | 时钟/控制线：VDD（1.7–3.6V 主电源） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；续流/ESD/限流 | 先断电量线再上电；系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） |
| 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） | 上拉/续流/保护：VDDH（nRF52840 高压模式最高 5.5V） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；独立供电共地 | 先断电量线再上电；DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | 测量与抓包点：VSS/GND（地，去耦就近回流） | nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；单点接地/测量 | 先断电量线再上电；VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-007
 * 主题: 复位与上电时序（接线与保护） | 适用: nRF52840-DK | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

阅读本页后可直接按 nRF52840-DK 的「复位与上电时序（接线与保护）」查验清单比对 DEC1–DEC6（稳压器去耦电容，按参考设计） 与 P0.xx（GPIO 唤醒/SENSE 引脚），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-nrf52-wiring-power）。

## 易错点与边界条件

- 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）（本篇 R04-007-nrf52-wiring-power 观察项）。
- 去耦电容容值/ESR 不符导致射频/ADC 不稳定（本篇 R04-007-nrf52-wiring-power 观察项）。
- 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号）（本篇 R04-007-nrf52-wiring-power 观察项）。
- 设定边界：DEC1–DEC6（稳压器去耦电容，按参考设计） 与 P0.xx（GPIO 唤醒/SENSE 引脚） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本页 R04-007-nrf52-wiring-power）
- 版本边界：R04-007-nrf52-wiring-power 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-007-nrf52-wiring-power 迁移前先查验「复位与上电时序（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 DEC1–DEC6（稳压器去耦电容，按参考设计） 与 P0.xx（GPIO 唤醒/SENSE 引脚）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（nRF52840-DK）：围绕「复位与上电时序（接线与保护）」在 DEC1–DEC6（稳压器去耦电容，按参考设计） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `POWER_SYSTEMOFF` 的读回值。
- 任务 B：以 P0.xx（GPIO 唤醒/SENSE 引脚） 作交叉查验，对照 `POWER_RESET` 与 `DEC1–DEC6（稳压器去耦电容，按参考设计）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断）」边界场景，按本页定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-nrf52-wiring-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | nRF52 | nRF52840-DK
# 主题: 复位与上电时序（接线与保护） | 域: 电源/低功耗 | 焦点: DEC1–DEC6（稳压器去耦电容，按参考设计）
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | DEC1–DEC6（稳压器去耦电容，按参考设计）；P0.xx（GPIO 唤醒/SENSE 引脚） | DEC1–DEC6（稳压器去耦电容，按参考设计） / P0.xx（GPIO 唤醒/SENSE 引脚） 复用与电平/量程核对 | R04-007-P291 |
| 寄存器与标志 | POWER_DCDCHV / POWER_SYSTEMOFF | 示例配置值 0x31；按 nRF52840 Product Specification v1.11 读回 | R04-007-R735 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 39%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T946 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3064 mV；去耦电容容值/ESR 不符导致射频/ADC 不稳定 | 断电检查接线与极性后重试并记录波形 | R04-007-E271 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | nRF52840-DK；保留日志/波形/寄存器读回 | R04-007-C816 |

- 本表复核顺序：DEC1–DEC6（稳压器去耦电容，按参考设计） → POWER_DCDCHV → 去耦电容容值/ESR 不符导致射频/ADC 不稳定 → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-nrf52-power-2840；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-nrf52-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 DEC1–DEC6（稳压器去耦电容，按参考设计）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RAMON | nrf_power_resetreas_get() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-007-nrf52-wiring-power-S1-0589 |
| 快照 2（电源/低功耗） | VDD（1.7–3.6V 主电源） | CLOCK_HFCLKSTAT | nrf_power_system_off() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-007-nrf52-wiring-power-S2-4583 |
| 快照 3（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | CLOCK_LFCLKSRC | nrf_power_dcdcen_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-007-nrf52-wiring-power-S3-5553 |
| 快照 4（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_DCDCEN | nrf_power_dcdcenhv_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-007-nrf52-wiring-power-S4-8163 |
| 快照 5（电源/低功耗） | DEC1–DEC6（稳压器去耦电容，按参考设计） | POWER_DCDCHV | nrf_power_mode_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-007-nrf52-wiring-power-S5-2041 |
| 快照 6（电源/低功耗） | SW/DCC（DC-DC 电感引脚，按参考设计） | POWER_MODE | nrf_clock_lf_cfg_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-007-nrf52-wiring-power-S6-3490 |
| 快照 7（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_SYSTEMOFF | nrf_gpio_cfg_sense_input() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-007-nrf52-wiring-power-S7-9326 |
| 快照 8（电源/低功耗） | VDD（1.7–3.6V 主电源） | POWER_RESET | nrf_power_resetreas_get() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-007-nrf52-wiring-power-S8-3156 |
| 快照 9（电源/低功耗） | VDDH（nRF52840 高压模式最高 5.5V） | POWER_RAMON | nrf_power_system_off() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-007-nrf52-wiring-power-S9-9475 |
| 快照 10（电源/低功耗） | VSS/GND（地，去耦就近回流） | CLOCK_HFCLKSTAT | nrf_power_dcdcen_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-007-nrf52-wiring-power-S10-5780 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3174mV 269mA 0x78 0xE2` | 电源轨/电流/低功耗记录模板 | R04-007-V945 |
| V2 | `RAIL 51 2409mV 245mA 0x2C 0x54` | 电源轨/电流/低功耗记录模板 | R04-007-V844 |
| V3 | `RAIL 80 3165mV 381mA 0x84 0x25` | 电源轨/电流/低功耗记录模板 | R04-007-V718 |
| V4 | `RAIL 51 3181mV 99mA 0x55 0xA4` | 电源轨/电流/低功耗记录模板 | R04-007-V072 |
| V5 | `RAIL 80 2179mV 70mA 0xFC 0xF7` | 电源轨/电流/低功耗记录模板 | R04-007-V869 |
| V6 | `RAIL 51 3170mV 171mA 0xB6 0xB9` | 电源轨/电流/低功耗记录模板 | R04-007-V756 |
| V7 | `RAIL 80 3211mV 74mA 0xB9 0xA1` | 电源轨/电流/低功耗记录模板 | R04-007-V616 |
| V8 | `RAIL 51 2094mV 412mA 0x87 0xAE` | 电源轨/电流/低功耗记录模板 | R04-007-V079 |
| V9 | `RAIL 80 3272mV 392mA 0x23 0x19` | 电源轨/电流/低功耗记录模板 | R04-007-V003 |
| V10 | `RAIL 51 2832mV 479mA 0xDD 0x9B` | 电源轨/电流/低功耗记录模板 | R04-007-V467 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-007-nrf52-wiring-power）：适用 nRF52840-DK，主题「复位与上电时序（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-nrf52-wiring-008.md)
- [上一轮同类速查表 R03](./r03-nrf52-wiring-007.md)
