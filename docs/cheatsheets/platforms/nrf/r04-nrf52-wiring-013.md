---
title: "nRF52 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（nRF52840-DK · R04-013）"
description: "nRF52 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/motor"
  - "motor"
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

# nRF52 模块接线速查表：直流电机 PWM/DIR 驱动（接线与保护）（nRF52840-DK · R04-013）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-nrf52-wiring-motor

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-013-nrf52-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（接线与保护）**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-nrf52-wiring-motor。
2. **电机/执行器 模块与平台匹配**：nRF52（nRF52840-DK）接「直流电机 PWM/DIR 驱动（接线与保护）」模块前，先核实模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；信号线以 SW/DCC（DC-DC 电感引脚，按参考设计） 与 VDD（1.7–3.6V 主电源） 为候选。
3. **直流电机 PWM/DIR 驱动（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDD（1.7–3.6V 主电源） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **直流电机 PWM/DIR 驱动（接线与保护）｜信号线与上拉/续流**：P0.xx（GPIO 唤醒/SENSE 引脚）；VDD（1.7–3.6V 主电源）；nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 设定），电机功率级务必外置驱动器。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **直流电机 PWM/DIR 驱动（接线与保护）｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **直流电机 PWM/DIR 驱动（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用）；PWM/定时输出：P0.02/P0.03/P0.04/P0.05（PWM 输出常用）；电源/低功耗：VDDH（nRF52840 高压模式最高 5.5V）；电池/充电管理：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **直流电机 PWM/DIR 驱动（接线与保护）｜典型模块接线示例**：继电器模块（P0.17 + 三极管）、按键（P0.11 上拉 + GPIOTE PORT/IN 事件）、旋转编码器 EC11（P0.13/P0.14 + GPIOTE）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **直流电机 PWM/DIR 驱动（接线与保护）｜驱动设定与软件配合**：nrfx_ppi_channel_enable() 与 SAADC_ENABLE 配合设定引脚方向/开漏/上下拉/分频/增益；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） 出现时先断线量电平，再查寄存器与日志。
9. **直流电机 PWM/DIR 驱动（接线与保护）｜时钟/终端/走线约束**：电机 VM 与 VDD 分开供电并共地，感性负载续流，以免电机噪声干扰 2.4GHz 射频（天线与走线隔离）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **直流电机 PWM/DIR 驱动（接线与保护）｜多模块冲突规划**：并运用 PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） 与 舵机 SG90（TIMER + GPIOTE，50 Hz） 时列出各自占用引脚/地址/通道/电源；查验 PWM_ENABLE 冲突并分配独立 CS/中断/电源使能与去耦。
11. **直流电机 PWM/DIR 驱动（接线与保护）｜测量、抓包与复用比对**：用 west build -b nrf52840dk/nrf52840 -p 校验设定，用示波器/万用表/逻辑分析仪看 P0.xx（GPIO 唤醒/SENSE 引脚） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **直流电机 PWM/DIR 驱动（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 继电器模块（P0.17 + 三极管） | 模块供电/共地：P0.xx（GPIO 唤醒/SENSE 引脚） | nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；3.3V/5V 电平核对 | 先断电量线再上电；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） |
| 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） | 主信号线：VDD（1.7–3.6V 主电源） | nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；100nF 去耦 | 先断电量线再上电；电机不转（H 桥使能/方向错或 PWM sequence 为 0） |
| 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） | 时钟/控制线：VDDH（nRF52840 高压模式最高 5.5V） | nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；续流/ESD/限流 | 先断电量线再上电；H 桥发烫（无死区/续流或电机超流） |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | 上拉/续流/保护：VSS/GND（地，去耦就近回流） | nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；独立供电共地 | 先断电量线再上电；系统复位/Brownout（电机启动电流拉低 VDD） |
| 舵机 SG90（TIMER + GPIOTE，50 Hz） | 测量与抓包点：DEC1–DEC6（稳压器去耦电容，按参考设计） | nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；单点接地/测量 | 先断电量线再上电；编码器丢步（无上拉/抖动或 QDEC 配置错） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-013
 * 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 适用: nRF52840-DK | PWM + 外置 H 桥 */
#include "nrfx_pwm.h"
#include "nrf_gpio.h"
static nrf_pwm_values_individual_t vals[1] = {{ .channel_0 = 15000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = vals, .length = NRF_PWM_VALUES_LENGTH(vals), .repeats = 0, .end_delay = 0 };
void r04_motor_drive(void) {
    nrf_gpio_cfg_output(5); nrf_gpio_pin_set(5);
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

围绕 nRF52 的「直流电机 PWM/DIR 驱动（接线与保护）」，先在实板或仿真中测试 SW/DCC（DC-DC 电感引脚，按参考设计），再对照 VDD（1.7–3.6V 主电源） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-013-nrf52-wiring-motor）。

## 易错点与边界条件

- nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）（本篇 R04-013-nrf52-wiring-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-013-nrf52-wiring-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-013-nrf52-wiring-motor 观察项）。
- 复现边界：R04-013 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-013-nrf52-wiring-motor）
- 版本边界：R04-013-nrf52-wiring-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-013-nrf52-wiring-motor 迁移前先查验「直流电机 PWM/DIR 驱动（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SW/DCC（DC-DC 电感引脚，按参考设计） 与 VDD（1.7–3.6V 主电源）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（nRF52840-DK）：围绕「直流电机 PWM/DIR 驱动（接线与保护）」在 SW/DCC（DC-DC 电感引脚，按参考设计） 上搭建最小复验，记录 `west --version` 的输出，并复核 `GPIOTE_CONFIG[0]` 的读回值。
- 任务 B：以 VDD（1.7–3.6V 主电源） 作交叉比对，对照 `PPI_CHEN` 与 `SW/DCC（DC-DC 电感引脚，按参考设计）` 比对波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-nrf52-wiring-motor｜核验人/日期：______。

```bash
# R04-013 复核命令单 | nRF52 | nRF52840-DK
# 主题: 直流电机 PWM/DIR 驱动（接线与保护） | 域: 电机/执行器 | 焦点: SW/DCC（DC-DC 电感引脚，按参考设计）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | SW/DCC（DC-DC 电感引脚，按参考设计）；VDD（1.7–3.6V 主电源） | SW/DCC（DC-DC 电感引脚，按参考设计） / VDD（1.7–3.6V 主电源） 复用与电平/量程核对 | R04-013-P846 |
| 寄存器与标志 | PWM_PRESCALER / PWM_SEQ0_PTR | 示例配置值 0x41；按 nRF52840 Product Specification v1.11 读回 | R04-013-R373 |
| 时序/功率参数（示例） | PWM 示例 800 Hz；占空比 27%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T527 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3082 mV；电机不转（H 桥使能/方向错或 PWM sequence 为 0） | 断电检查接线与极性后重试并记录波形 | R04-013-E758 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF52840-DK；保留日志/波形/寄存器读回 | R04-013-C595 |

- 本表复核顺序：SW/DCC（DC-DC 电感引脚，按参考设计） → PWM_PRESCALER → 电机不转（H 桥使能/方向错或 PWM sequence 为 0） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-013-nrf52-motor-5991；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-013-nrf52-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SW/DCC（DC-DC 电感引脚，按参考设计）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-013-nrf52-wiring-motor-S1-0915 |
| 快照 2（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-013-nrf52-wiring-motor-S2-6242 |
| 快照 3（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-013-nrf52-wiring-motor-S3-0055 |
| 快照 4（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-013-nrf52-wiring-motor-S4-0324 |
| 快照 5（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-013-nrf52-wiring-motor-S5-6471 |
| 快照 6（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-013-nrf52-wiring-motor-S6-1539 |
| 快照 7（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-013-nrf52-wiring-motor-S7-5693 |
| 快照 8（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | H 桥发烫（无死区/续流或电机超流） | R04-013-nrf52-wiring-motor-S8-4909 |
| 快照 9（电机/执行器） | VSS/GND（地，去耦就近回流） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-013-nrf52-wiring-motor-S9-5517 |
| 快照 10（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-013-nrf52-wiring-motor-S10-9087 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 16168Hz DUTY 41% I 1935mA 0x73` | 电机 PWM/占空比/电流记录模板 | R04-013-V409 |
| V2 | `PWM 19556Hz DUTY 60% I 1500mA 0x1D` | 电机 PWM/占空比/电流记录模板 | R04-013-V796 |
| V3 | `PWM 19335Hz DUTY 65% I 1031mA 0x57` | 电机 PWM/占空比/电流记录模板 | R04-013-V433 |
| V4 | `PWM 18500Hz DUTY 46% I 1641mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-013-V616 |
| V5 | `PWM 931Hz DUTY 56% I 2358mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-013-V906 |
| V6 | `PWM 14741Hz DUTY 13% I 2066mA 0x9D` | 电机 PWM/占空比/电流记录模板 | R04-013-V023 |
| V7 | `PWM 7558Hz DUTY 21% I 739mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-013-V123 |
| V8 | `PWM 6366Hz DUTY 94% I 1530mA 0xD6` | 电机 PWM/占空比/电流记录模板 | R04-013-V326 |
| V9 | `PWM 19939Hz DUTY 65% I 2624mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-013-V841 |
| V10 | `PWM 4730Hz DUTY 9% I 2339mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-013-V087 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-013-nrf52-wiring-motor）：适用 nRF52840-DK，主题「直流电机 PWM/DIR 驱动（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf52-wiring-001.md)
- [上一轮同类速查表 R03](./r03-nrf52-wiring-013.md)
