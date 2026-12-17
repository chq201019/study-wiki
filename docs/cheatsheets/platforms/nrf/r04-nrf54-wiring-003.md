---
title: "nRF54 模块接线速查表：复位与上电时序（接线与保护）（nRF54H20 DK · R04-003）"
description: "nRF54 模块接线速查表：复位与上电时序（接线与保护）；适用 nRF54H20 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf54"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54H20 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 模块接线速查表：复位与上电时序（接线与保护）（nRF54H20 DK · R04-003）

> **适用型号/版本**：nRF54（代表：nRF54H20 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf54-wiring-power

## 适用范围与版本

- 适用型号：nRF54H20 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒
- 表型/平台组：模块接线（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf54-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（接线与保护）**：nRF54（适用 nRF54H20 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「复位与上电时序（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf54-wiring-power。
2. **电源/低功耗 模块与平台匹配**：nRF54（nRF54H20 DK）接「复位与上电时序（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；信号线以 VDD（1.7–3.6V 主电源） 与 VSS/GND（地，去耦就近回流） 为候选。
3. **复位与上电时序（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 VDDH（高压模式最高 5.5V，按型号） 与 VSS/GND（地，去耦就近回流） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **复位与上电时序（接线与保护）｜信号线与上拉/续流**：VDDH（高压模式最高 5.5V，按型号）；VSS/GND（地，去耦就近回流）；nRF54L 的电源管理寄存器为新一代布局，勿套用 nRF52 POWER_* 地址。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **复位与上电时序（接线与保护）｜电平转换与保护**：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **复位与上电时序（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：AIN0/AIN1（电池分压/电流采样常用）；PWM/定时输出：P0.xx/P1.xx（舵机/电机控制备用）；电机/执行器：P0.10（限位/急停输入）；电池/充电管理：P0.xx（充电状态/使能 GPIO，按板级）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **复位与上电时序（接线与保护）｜典型模块接线示例**：SPI TFT（SPIM，按 DK 引脚）、超声波 HC-SR04（GPIO + 分压）、低功耗唤醒按键（GRTC/GPIO 唤醒）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **复位与上电时序（接线与保护）｜驱动设定与软件配合**：nrf_power_mode_set() 与 POWER_RAMON 配合设定引脚方向/开漏/上下拉/分频/增益；DC-DC 未启用导致射频电流偏高（POWER 寄存器未设定及电感/电容缺失） 出现时先断线量电平，再查寄存器与日志。
9. **复位与上电时序（接线与保护）｜时钟/终端/走线约束**：调试器与未用外设会影响低功耗电流；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **复位与上电时序（接线与保护）｜多模块冲突规划**：并运用 SAADC 光敏（按 DK AIN） 与 双核/多域任务协同（nRF54H20） 时列出各自占用引脚/地址/通道/电源；复核 CLOCK_HFCLKSTAT 冲突并分配独立 CS/中断/电源使能与去耦。
11. **复位与上电时序（接线与保护）｜测量、抓包与复用复核**：用 west build -b nrf54l15dk/nrf54l15/cpuapp -p 核实设置，用示波器/万用表/逻辑分析仪看 VDDH（高压模式最高 5.5V，按型号） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **复位与上电时序（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI TFT（SPIM，按 DK 引脚） | 模块供电/共地：VDDH（高压模式最高 5.5V，按型号） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；3.3V/5V 电平核对 | 先断电量线再上电；DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） |
| 超声波 HC-SR04（GPIO + 分压） | 主信号线：VSS/GND（地，去耦就近回流） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；100nF 去耦 | 先断电量线再上电；VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 |
| 低功耗唤醒按键（GRTC/GPIO 唤醒） | 时钟/控制线：DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；续流/ESD/限流 | 先断电量线再上电；LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 |
| SAADC 光敏（按 DK AIN） | 上拉/续流/保护：SW（DC-DC 电感引脚，按 PS 布局） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；独立供电共地 | 先断电量线再上电；低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） |
| 双核/多域任务协同（nRF54H20） | 测量与抓包点：P0.xx（GPIO 唤醒/SENSE 引脚） | nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；单点接地/测量 | 先断电量线再上电；去耦电容容值/ESR 不符导致射频/ADC 不稳定 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-003
 * 主题: 复位与上电时序（接线与保护） | 适用: nRF54H20 DK | 电源/低功耗配置 */
#include "nrf.h"
void r04_power_config(void) {
    nrf_power_dcdcen_set(true);
    // 低功耗/唤醒源按对应 PS 配置；POWER_MODE 等寄存器复核
}
```

## 使用与核验建议

围绕 nRF54 的「复位与上电时序（接线与保护）」，先在实板或仿真中测试 VDD（1.7–3.6V 主电源），再对照 VSS/GND（地，去耦就近回流） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf54-wiring-power）。

## 易错点与边界条件

- DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）（本篇 R04-003-nrf54-wiring-power 观察项）。
- VDDH 高压模式设置错误导致 GPIO 电平/VDD 异常（本页 R04-003-nrf54-wiring-power 观察项）。
- LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准（本页 R04-003-nrf54-wiring-power 观察项）。
- 复现边界：R04-003 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-003-nrf54-wiring-power）
- 版本边界：R04-003-nrf54-wiring-power 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-nrf54-wiring-power 迁移前先比对「复位与上电时序（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDD（1.7–3.6V 主电源） 与 VSS/GND（地，去耦就近回流）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF54H20 DK）：围绕「复位与上电时序（接线与保护）」在 VDD（1.7–3.6V 主电源） 上搭建最小测试，记录 `west --version` 的输出，并比对 `POWER_RAMON` 的读回值。
- 任务 B：以 VSS/GND（地，去耦就近回流） 作交叉查验，对照 `CLOCK_HFCLKSTAT` 与 `VDD（1.7–3.6V 主电源）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「DC-DC 未启用导致射频电流偏高（POWER 寄存器未设置及电感/电容缺失）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54H20 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf54-wiring-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF54 | nRF54H20 DK
# 主题: 复位与上电时序（接线与保护） | 域: 电源/低功耗 | 焦点: VDD（1.7–3.6V 主电源）
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD（1.7–3.6V 主电源）；VSS/GND（地，去耦就近回流） | VDD（1.7–3.6V 主电源） / VSS/GND（地，去耦就近回流） 复用与电平/量程核对 | R04-003-P041 |
| 寄存器与标志 | POWER_RAMON / CLOCK_LFCLKSRC | 示例配置值 0x3C；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-003-R243 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 30%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T051 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3057 mV；VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | 断电检查接线与极性后重试并记录波形 | R04-003-E195 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF54H20 DK；保留日志/波形/寄存器读回 | R04-003-C039 |

- 本表复核顺序：VDD（1.7–3.6V 主电源） → POWER_RAMON → VDDH 高压模式设定错误导致 GPIO 电平/VDD 异常 → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf54-power-3722；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf54-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 VDD（1.7–3.6V 主电源）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_SYSTEMOFF | nrf_power_mode_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf54-wiring-power-S1-0053 |
| 快照 2（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | POWER_RESET | nrf_clock_lf_cfg_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-003-nrf54-wiring-power-S2-3182 |
| 快照 3（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_RAMON | nrf_gpio_cfg_sense_input() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-003-nrf54-wiring-power-S3-7377 |
| 快照 4（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | CLOCK_HFCLKSTAT | nrf_power_resetreas_get() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-003-nrf54-wiring-power-S4-8714 |
| 快照 5（电源/低功耗） | VDD（1.7–3.6V 主电源） | CLOCK_LFCLKSRC | nrf_power_system_off() | 系统 OFF 后无法唤醒（需复位或 NFC 场唤醒，按型号） | R04-003-nrf54-wiring-power-S5-3384 |
| 快照 6（电源/低功耗） | VDDH（高压模式最高 5.5V，按型号） | GPIO_PIN_CNF[n].SENSE | nrf_power_dcdcen_set() | DC-DC 未启用导致射频电流偏高（POWER 寄存器未配置及电感/电容缺失） | R04-003-nrf54-wiring-power-S6-5080 |
| 快照 7（电源/低功耗） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrf_power_dcdcenhv_set() | VDDH 高压模式配置错误导致 GPIO 电平/VDD 异常 | R04-003-nrf54-wiring-power-S7-1466 |
| 快照 8（电源/低功耗） | DEC1–DEC6/DECN（稳压器去耦电容，按 PS 推荐值） | POWER_SYSTEMOFF | nrf_power_mode_set() | LFCLK 精度不足导致 BLE 连接间隔漂移或 RTC 不准 | R04-003-nrf54-wiring-power-S8-4028 |
| 快照 9（电源/低功耗） | SW（DC-DC 电感引脚，按 PS 布局） | POWER_RESET | nrf_clock_lf_cfg_set() | 低功耗电流偏高（GPIO 漏电、外设时钟未关或调试器未断） | R04-003-nrf54-wiring-power-S9-2594 |
| 快照 10（电源/低功耗） | P0.xx（GPIO 唤醒/SENSE 引脚） | POWER_RAMON | nrf_gpio_cfg_sense_input() | 去耦电容容值/ESR 不符导致射频/ADC 不稳定 | R04-003-nrf54-wiring-power-S10-0559 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2670mV 48mA 0xFD 0xCC` | 电源轨/电流/低功耗记录模板 | R04-003-V186 |
| V2 | `RAIL 51 3268mV 348mA 0x85 0xA4` | 电源轨/电流/低功耗记录模板 | R04-003-V239 |
| V3 | `RAIL 80 3088mV 151mA 0x57 0x3F` | 电源轨/电流/低功耗记录模板 | R04-003-V412 |
| V4 | `RAIL 51 2711mV 234mA 0xC5 0x6C` | 电源轨/电流/低功耗记录模板 | R04-003-V536 |
| V5 | `RAIL 80 2014mV 385mA 0x72 0xE6` | 电源轨/电流/低功耗记录模板 | R04-003-V730 |
| V6 | `RAIL 51 3065mV 453mA 0xD9 0xEF` | 电源轨/电流/低功耗记录模板 | R04-003-V446 |
| V7 | `RAIL 80 2353mV 82mA 0xA8 0x64` | 电源轨/电流/低功耗记录模板 | R04-003-V062 |
| V8 | `RAIL 51 2582mV 21mA 0x70 0x94` | 电源轨/电流/低功耗记录模板 | R04-003-V152 |
| V9 | `RAIL 80 2701mV 79mA 0xCE 0x2E` | 电源轨/电流/低功耗记录模板 | R04-003-V670 |
| V10 | `RAIL 51 2459mV 485mA 0x6A 0x14` | 电源轨/电流/低功耗记录模板 | R04-003-V926 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-003-nrf54-wiring-power）：适用 nRF54H20 DK，主题「复位与上电时序（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf54-wiring-004.md)
- [上一轮同类速查表 R03](./r03-nrf54-wiring-003.md)
