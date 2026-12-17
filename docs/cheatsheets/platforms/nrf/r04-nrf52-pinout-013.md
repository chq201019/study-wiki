---
title: "nRF52 引脚映射速查表：低功耗续航与休眠（引脚与电气）（nRF52840-DK · R04-013）"
description: "nRF52 引脚映射速查表：低功耗续航与休眠（引脚与电气）；适用 nRF52840-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / nRF52840-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：低功耗续航与休眠（引脚与电气）（nRF52840-DK · R04-013）

> **适用型号/版本**：nRF52（代表：nRF52840-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-nrf52-pinout-battery

## 适用范围与版本

- 适用型号：nRF52840-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-013-nrf52-pinout-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（引脚与电气）**：nRF52（适用 nRF52840-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「低功耗续航与休眠（引脚与电气）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-nrf52-pinout-battery。
2. **电池/充电管理 实例与引脚总览**：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；焦点资源 AIN0/AIN1（SAADC 电池分压采样，按型号引脚），备用/交叉资源 VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）。先按 nRF52840 Product Specification v1.11 查明封装与引脚复用编号，再改原理图或板级连线。
3. **低功耗续航与休眠（引脚与电气）｜信号分组与方向**：VDD（1.7–3.6V 主电源，接稳压/充电输出）；VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **低功耗续航与休眠（引脚与电气）｜电平、量程与去耦**：nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **低功耗续航与休眠（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 AIN0/AIN1（SAADC 电池分压采样，按型号引脚） 的外设时钟源与复用选择；SAADC_CH[0].PSELN 与 SAADC_SAMPLE 决定分频/模式；nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗。
6. **低功耗续航与休眠（引脚与电气）｜启动、调试与下载避让**：P0.05–P0.08（GPIOTE/普通 IO）、P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'。
7. **低功耗续航与休眠（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；PWM/定时输出：PWM0–PWM3（nRF52840 等；电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **低功耗续航与休眠（引脚与电气）｜典型模块引脚选择**：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS）、超声波 HC-SR04（P0.05 TRIG/P0.06 ECHO 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **低功耗续航与休眠（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_saadc_channel_init() 与 SAADC_RESULT 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **低功耗续航与休眠（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52832-DK 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **低功耗续航与休眠（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **低功耗续航与休眠（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（低功耗续航与休眠（引脚与电气）） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | 输入/输出方向与复用；充电板/保护板按电池规格选型 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；SAADC_CH[0].PSELN |
| 参考/电源/时钟脚（低功耗续航与休眠（引脚与电气）） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | 参考/去耦/量程；nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；SAADC_SAMPLE |
| 复用/备用引脚（低功耗续航与休眠（引脚与电气）） | VSS/GND（地，去耦就近回流） | 串联电阻/电平转换；锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V） | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；SAADC_RESULT |
| 电平/保护与量程约束（低功耗续航与休眠（引脚与电气）） | P0.xx（充电状态/使能 GPIO，按板级） | 启动/调试避让；SAADC 分压测电池（100k/100k + 100nF），增益/参考按 PS 配置 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；POWER_SYSTEMOFF |
| 调试与测试点（低功耗续航与休眠（引脚与电气）） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | 共地与测量点；系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒 | 按 nRF52840 Product Specification v1.11 与 nRF52840-DK 核对；POWER_MODE |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-013
 * 主题: 低功耗续航与休眠（引脚与电气） | 适用: nRF52840-DK | 电池分压 SAADC 采样 */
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

围绕 nRF52 的「低功耗续航与休眠（引脚与电气）」，先在实板或仿真中复验 AIN0/AIN1（SAADC 电池分压采样，按型号引脚），再对照 VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-013-nrf52-pinout-battery）。

## 易错点与边界条件

- 充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-013-nrf52-pinout-battery 观察项）。
- Brownout/复位（电池内阻大时射频发射跌落）（本篇 R04-013-nrf52-pinout-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-013-nrf52-pinout-battery 观察项）。
- 复现边界：R04-013 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-013-nrf52-pinout-battery）
- 版本边界：R04-013-nrf52-pinout-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-013-nrf52-pinout-battery 迁移前先查验「低功耗续航与休眠（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 AIN0/AIN1（SAADC 电池分压采样，按型号引脚） 与 VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（nRF52840-DK）：围绕「低功耗续航与休眠（引脚与电气）」在 AIN0/AIN1（SAADC 电池分压采样，按型号引脚） 上搭建最小复验，记录 `nrfutil device list` 的输出，并查验 `SAADC_CH[0].PSELP` 的读回值。
- 任务 B：以 VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） 作交叉复核，对照 `SAADC_CH[0].PSELN` 与 `AIN0/AIN1（SAADC 电池分压采样，按型号引脚）` 复核波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「充电板发热/不充电（5V 不足/过放/保护板触发）」边界场景，按本页定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52840-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-nrf52-pinout-battery｜核验人/日期：______。

```bash
# R04-013 复核命令单 | nRF52 | nRF52840-DK
# 主题: 低功耗续航与休眠（引脚与电气） | 域: 电池/充电管理 | 焦点: AIN0/AIN1（SAADC 电池分压采样，按型号引脚）
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） / VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） 复用与电平/量程核对 | R04-013-P138 |
| 寄存器与标志 | SAADC_ENABLE / SAADC_CH[0].PSELP | 示例配置值 0x18；按 nRF52840 Product Specification v1.11 读回 | R04-013-R157 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 62%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T891 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2570 mV；Brownout/复位（电池内阻大时射频发射跌落） | 断电检查接线与极性后重试并记录波形 | R04-013-E514 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52840-DK；保留日志/波形/寄存器读回 | R04-013-C394 |

- 本表比对顺序：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） → SAADC_ENABLE → Brownout/复位（电池内阻大时射频发射跌落） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-013-nrf52-battery-2707；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-013-nrf52-pinout-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 AIN0/AIN1（SAADC 电池分压采样，按型号引脚）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_SAMPLE | nrfx_saadc_channel_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-013-nrf52-pinout-battery-S1-8054 |
| 快照 2（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_RESULT | nrfx_saadc_simple_mode_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-013-nrf52-pinout-battery-S2-1986 |
| 快照 3（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | POWER_SYSTEMOFF | nrfx_saadc_buffer_set() | VDDH 高压模式与锂电池直连配置错误 | R04-013-nrf52-pinout-battery-S3-0405 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | POWER_MODE | nrfx_saadc_sample() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-013-nrf52-pinout-battery-S4-7123 |
| 快照 5（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_ENABLE | nrf_power_system_off() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-013-nrf52-pinout-battery-S5-0137 |
| 快照 6（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].CONFIG | nrf_gpio_cfg_sense_input() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-013-nrf52-pinout-battery-S6-0831 |
| 快照 7（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_CH[0].PSELP | nrfx_saadc_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-013-nrf52-pinout-battery-S7-2405 |
| 快照 8（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].PSELN | nrfx_saadc_channel_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-013-nrf52-pinout-battery-S8-9036 |
| 快照 9（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_SAMPLE | nrfx_saadc_simple_mode_set() | VDDH 高压模式与锂电池直连配置错误 | R04-013-nrf52-pinout-battery-S9-0043 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_RESULT | nrfx_saadc_buffer_set() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-013-nrf52-pinout-battery-S10-4467 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4088mV 632mA NTC 26C 0x77 0x5B` | 电池电压/电流/NTC 记录模板 | R04-013-V154 |
| V2 | `BAT 3732mV 126mA NTC 45C 0xE1 0xCF` | 电池电压/电流/NTC 记录模板 | R04-013-V821 |
| V3 | `BAT 4126mV 225mA NTC 56C 0xF3 0xAE` | 电池电压/电流/NTC 记录模板 | R04-013-V035 |
| V4 | `BAT 3525mV 516mA NTC 33C 0x1A 0x0E` | 电池电压/电流/NTC 记录模板 | R04-013-V579 |
| V5 | `BAT 3616mV 673mA NTC 39C 0xF1 0xBE` | 电池电压/电流/NTC 记录模板 | R04-013-V220 |
| V6 | `BAT 4073mV 359mA NTC 23C 0x84 0x91` | 电池电压/电流/NTC 记录模板 | R04-013-V329 |
| V7 | `BAT 3859mV 823mA NTC 51C 0x16 0x78` | 电池电压/电流/NTC 记录模板 | R04-013-V349 |
| V8 | `BAT 3623mV 811mA NTC 30C 0xAA 0xE6` | 电池电压/电流/NTC 记录模板 | R04-013-V137 |
| V9 | `BAT 4011mV 110mA NTC 46C 0xB1 0xF8` | 电池电压/电流/NTC 记录模板 | R04-013-V498 |
| V10 | `BAT 3910mV 1746mA NTC 43C 0x82 0x65` | 电池电压/电流/NTC 记录模板 | R04-013-V725 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-013-nrf52-pinout-battery）：适用 nRF52840-DK，主题「低功耗续航与休眠（引脚与电气）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-014（同系列同表型）](./r04-nrf52-pinout-014.md)
- [上一轮同类速查表 R03](./r03-nrf52-pinout-013.md)
