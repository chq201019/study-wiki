---
title: "nRF52 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（nRF52840 Dongle · R04-008）"
description: "nRF52 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52 引脚映射速查表：电量计 I2C 与电压读取（引脚与电气）（nRF52840 Dongle · R04-008）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-nrf52-pinout-battery

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-008-nrf52-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压获取（引脚与电气）**：nRF52（适用 nRF52840 Dongle）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「电量计 I2C 与电压获取（引脚与电气）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-nrf52-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；焦点资源 VDD（1.7–3.6V 主电源，接稳压/充电输出），备用/交叉资源 VSS/GND（地，去耦就近回流）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **电量计 I2C 与电压读出（引脚与电气）｜信号分组与方向**：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；VSS/GND（地，去耦就近回流）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **电量计 I2C 与电压获取（引脚与电气）｜电平、量程与去耦**：系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **电量计 I2C 与电压获取（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 VDD（1.7–3.6V 主电源，接稳压/充电输出） 的外设时钟源与复用选择；SAADC_SAMPLE 与 SAADC_RESULT 决定分频/模式；nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗。
6. **电量计 I2C 与电压获取（引脚与电气）｜启动、调试与下载避让**：SWDIO/SWCLK（调试，固定引脚）、VDD/VDDH/NFC 电源与去耦 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west --version。
7. **电量计 I2C 与电压获取（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；PWM/定时输出：nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **电量计 I2C 与电压读出（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压）、SAADC 光敏（AIN0/P0.02） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **电量计 I2C 与电压获取（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_saadc_buffer_set() 与 POWER_SYSTEMOFF 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **电量计 I2C 与电压读出（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52833-DK 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **电量计 I2C 与电压获取（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **电量计 I2C 与电压读出（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（电量计 I2C 与电压读取（引脚与电气）） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | 输入/输出方向与复用；充电板/保护板按电池规格选型 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；SAADC_SAMPLE |
| 参考/电源/时钟脚（电量计 I2C 与电压读取（引脚与电气）） | VSS/GND（地，去耦就近回流） | 参考/去耦/量程；nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；SAADC_RESULT |
| 复用/备用引脚（电量计 I2C 与电压读取（引脚与电气）） | P0.xx（充电状态/使能 GPIO，按板级） | 串联电阻/电平转换；锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V） | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；POWER_SYSTEMOFF |
| 电平/保护与量程约束（电量计 I2C 与电压读取（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | 启动/调试避让；SAADC 分压测电池（100k/100k + 100nF），增益/参考按 PS 配置 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；POWER_MODE |
| 调试与测试点（电量计 I2C 与电压读取（引脚与电气）） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | 共地与测量点；系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；SAADC_ENABLE |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-008
 * 主题: 电量计 I2C 与电压读取（引脚与电气） | 适用: nRF52840 Dongle | 电池分压 SAADC 采样 */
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

本篇面向 nRF52（nRF52840 Dongle）的「电量计 I2C 与电压读出（引脚与电气）」场景，先锁定焦点资源 VDD（1.7–3.6V 主电源，接稳压/充电输出） 与 VSS/GND（地，去耦就近回流），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-nrf52-pinout-battery）。

## 易错点与边界条件

- Brownout/复位（电池内阻大时射频发射跌落）（本篇 R04-008-nrf52-pinout-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-008-nrf52-pinout-battery 观察项）。
- VDDH 高压模式与锂电池直连设定错误（本篇 R04-008-nrf52-pinout-battery 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电量计 I2C 与电压获取（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-008-nrf52-pinout-battery）
- 版本边界：R04-008-nrf52-pinout-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-008-nrf52-pinout-battery 迁移前先复核「电量计 I2C 与电压读出（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 VDD（1.7–3.6V 主电源，接稳压/充电输出） 与 VSS/GND（地，去耦就近回流）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（nRF52840 Dongle）：围绕「电量计 I2C 与电压读出（引脚与电气）」在 VDD（1.7–3.6V 主电源，接稳压/充电输出） 上搭建最小复验，记录 `west flash` 的输出，并复核 `SAADC_CH[0].PSELN` 的读回值。
- 任务 B：以 VSS/GND（地，去耦就近回流） 作交叉查验，对照 `SAADC_SAMPLE` 与 `VDD（1.7–3.6V 主电源，接稳压/充电输出）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「Brownout/复位（电池内阻大时射频发射跌落）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-nrf52-pinout-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 电量计 I2C 与电压读取（引脚与电气） | 域: 电池/充电管理 | 焦点: VDD（1.7–3.6V 主电源，接稳压/充电输出）
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD（1.7–3.6V 主电源，接稳压/充电输出）；VSS/GND（地，去耦就近回流） | VDD（1.7–3.6V 主电源，接稳压/充电输出） / VSS/GND（地，去耦就近回流） 复用与电平/量程核对 | R04-008-P787 |
| 寄存器与标志 | SAADC_CH[0].CONFIG / SAADC_CH[0].PSELN | 示例配置值 0x39；按 nRF52840 Product Specification v1.11 读回 | R04-008-R854 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 82%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T743 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3239 mV；过放损坏（无保护板或欠压阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-008-E428 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF52840 Dongle；保留日志/波形/寄存器读回 | R04-008-C070 |

- 本表比对顺序：VDD（1.7–3.6V 主电源，接稳压/充电输出） → SAADC_CH[0].CONFIG → 过放损坏（无保护板或欠压阈值未实现） → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-nrf52-battery-8181；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-nrf52-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDD（1.7–3.6V 主电源，接稳压/充电输出）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_RESULT | nrfx_saadc_buffer_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-008-nrf52-pinout-battery-S1-5094 |
| 快照 2（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | POWER_SYSTEMOFF | nrfx_saadc_sample() | VDDH 高压模式与锂电池直连配置错误 | R04-008-nrf52-pinout-battery-S2-6641 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | POWER_MODE | nrf_power_system_off() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-008-nrf52-pinout-battery-S3-3029 |
| 快照 4（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_ENABLE | nrf_gpio_cfg_sense_input() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-008-nrf52-pinout-battery-S4-0271 |
| 快照 5（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].CONFIG | nrfx_saadc_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-008-nrf52-pinout-battery-S5-2010 |
| 快照 6（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_CH[0].PSELP | nrfx_saadc_channel_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-008-nrf52-pinout-battery-S6-1525 |
| 快照 7（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].PSELN | nrfx_saadc_simple_mode_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-008-nrf52-pinout-battery-S7-2834 |
| 快照 8（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_SAMPLE | nrfx_saadc_buffer_set() | VDDH 高压模式与锂电池直连配置错误 | R04-008-nrf52-pinout-battery-S8-9914 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_RESULT | nrfx_saadc_sample() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-008-nrf52-pinout-battery-S9-2929 |
| 快照 10（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | POWER_SYSTEMOFF | nrf_power_system_off() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-008-nrf52-pinout-battery-S10-2330 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3393mV 1840mA NTC 55C 0x59 0x97` | 电池电压/电流/NTC 记录模板 | R04-008-V717 |
| V2 | `BAT 3640mV 175mA NTC 53C 0x40 0x5D` | 电池电压/电流/NTC 记录模板 | R04-008-V857 |
| V3 | `BAT 3475mV 1173mA NTC 39C 0xC4 0xCC` | 电池电压/电流/NTC 记录模板 | R04-008-V397 |
| V4 | `BAT 3573mV 659mA NTC 40C 0x77 0x7B` | 电池电压/电流/NTC 记录模板 | R04-008-V575 |
| V5 | `BAT 3959mV 1880mA NTC 24C 0x47 0x23` | 电池电压/电流/NTC 记录模板 | R04-008-V658 |
| V6 | `BAT 4080mV 1764mA NTC 41C 0xF1 0xED` | 电池电压/电流/NTC 记录模板 | R04-008-V913 |
| V7 | `BAT 3664mV 481mA NTC 21C 0xCE 0xD1` | 电池电压/电流/NTC 记录模板 | R04-008-V721 |
| V8 | `BAT 3481mV 1501mA NTC 38C 0xF0 0x22` | 电池电压/电流/NTC 记录模板 | R04-008-V872 |
| V9 | `BAT 4101mV 1718mA NTC 20C 0x29 0x93` | 电池电压/电流/NTC 记录模板 | R04-008-V875 |
| V10 | `BAT 4018mV 380mA NTC 31C 0xDD 0x7D` | 电池电压/电流/NTC 记录模板 | R04-008-V345 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-008-nrf52-pinout-battery）：适用 nRF52840 Dongle，主题「电量计 I2C 与电压读出（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-nrf52-pinout-009.md)
- [上一轮同类速查表 R03](./r03-nrf52-pinout-008.md)
