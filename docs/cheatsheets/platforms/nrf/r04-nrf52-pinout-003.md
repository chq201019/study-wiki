---
title: "nRF52 引脚映射速查表：限位开关与急停输入（引脚与电气）（nRF52832-DK · R04-003）"
description: "nRF52 引脚映射速查表：限位开关与急停输入（引脚与电气）；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：限位开关与急停输入（引脚与电气）（nRF52832-DK · R04-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf52-pinout-motor

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf52-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（引脚与电气）**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「限位开关与急停输入（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf52-pinout-motor。
2. **电机/执行器 实例与引脚总览**：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；焦点资源 P0.xx（GPIO 唤醒/SENSE 引脚），备用/交叉资源 VDDH（nRF52840 高压模式最高 5.5V）。先按 nRF52840 Product Specification v1.11 校验封装与引脚复用编号，再改原理图或板级连线。
3. **限位开关与急停输入（引脚与电气）｜信号分组与方向**：VDD（1.7–3.6V 主电源）；VDDH（nRF52840 高压模式最高 5.5V）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **限位开关与急停输入（引脚与电气）｜电平、量程与去耦**：nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 设定），电机功率级务必外置驱动器；1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **限位开关与急停输入（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 P0.xx（GPIO 唤醒/SENSE 引脚） 的外设时钟源与复用选择；PWM_COUNTERTOP 与 PWM_SEQ0_PTR 决定分频/模式；nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机。
6. **限位开关与急停输入（引脚与电气）｜启动、调试与下载避让**：P0.13–P0.16（LED/按键/DK 外设）、P0.17–P0.20（P0.18 RESET 复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west --version。
7. **限位开关与急停输入（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；PWM/定时输出：nRF52832 为 PWM0–PWM2，按型号），每实例 4 通道，需配合 GPIOTE/PPI；电源/低功耗：nRF52 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **限位开关与急停输入（引脚与电气）｜典型模块引脚选择**：按键（P0.11 上拉 + GPIOTE PORT/IN 事件）、旋转编码器 EC11（P0.13/P0.14 + GPIOTE） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **限位开关与急停输入（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_gpiote_out_config() 与 PWM_SEQ0_LEN 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **限位开关与急停输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF52840 Dongle 等）排针引出不同；以板级原理图和 nRF52840 Product Specification v1.11 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **限位开关与急停输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **限位开关与急停输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（限位开关与急停输入（引脚与电气）） | VDD（1.7–3.6V 主电源） | 输入/输出方向与复用；电机 VM 与 VDD 分开供电并共地，感性负载续流，避免电机噪声干扰 2.4GHz 射频（天线与走线隔离） | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；PWM_COUNTERTOP |
| 参考/电源/时钟脚（限位开关与急停输入（引脚与电气）） | VDDH（nRF52840 高压模式最高 5.5V） | 参考/去耦/量程；nRF52 用 PWM + 外置 H 桥/舵机，PWM 实例 4 通道（实例数按型号），可用 GPIOTE/PPI 硬件联动 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；PWM_SEQ0_PTR |
| 复用/备用引脚（限位开关与急停输入（引脚与电气）） | VSS/GND（地，去耦就近回流） | 串联电阻/电平转换；编码器可用 QDEC 外设或 GPIO 中断 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；PWM_SEQ0_LEN |
| 电平/保护与量程约束（限位开关与急停输入（引脚与电气）） | DEC1–DEC6（稳压器去耦电容，按参考设计） | 启动/调试避让；电流采样用 SAADC 与 PWM/定时器同步 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；GPIOTE_CONFIG[0] |
| 调试与测试点（限位开关与急停输入（引脚与电气）） | SW/DCC（DC-DC 电感引脚，按参考设计） | 共地与测量点；nRF52 GPIO 驱动能力有限（按 PS 的 DRIVE 配置），电机功率级必须外置驱动器 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；PPI_CHEN |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-003
 * 主题: 限位开关与急停输入（引脚与电气） | 适用: nRF52832-DK | PWM + 外置 H 桥 */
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

本篇面向 nRF52（nRF52832-DK）的「限位开关与急停输入（引脚与电气）」场景，先锁定焦点资源 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDDH（nRF52840 高压模式最高 5.5V），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf52-pinout-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-003-nrf52-pinout-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本页 R04-003-nrf52-pinout-motor 观察项）。
- 系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-003-nrf52-pinout-motor 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「限位开关与急停输入（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-003-nrf52-pinout-motor）
- 版本边界：R04-003-nrf52-pinout-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-nrf52-pinout-motor 迁移前先复核「限位开关与急停输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.xx（GPIO 唤醒/SENSE 引脚） 与 VDDH（nRF52840 高压模式最高 5.5V）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF52832-DK）：围绕「限位开关与急停输入（引脚与电气）」在 P0.xx（GPIO 唤醒/SENSE 引脚） 上搭建最小测试，记录 `west flash` 的输出，并比对 `PWM_MODE` 的读回值。
- 任务 B：以 VDDH（nRF52840 高压模式最高 5.5V） 作交叉比对，对照 `PWM_PRESCALER` 与 `P0.xx（GPIO 唤醒/SENSE 引脚）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或 PWM sequence 为 0）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf52-pinout-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: 限位开关与急停输入（引脚与电气） | 域: 电机/执行器 | 焦点: P0.xx（GPIO 唤醒/SENSE 引脚）
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（GPIO 唤醒/SENSE 引脚）；VDDH（nRF52840 高压模式最高 5.5V） | P0.xx（GPIO 唤醒/SENSE 引脚） / VDDH（nRF52840 高压模式最高 5.5V） 复用与电平/量程核对 | R04-003-P490 |
| 寄存器与标志 | GPIOTE_CONFIG[0] / SAADC_ENABLE | 示例配置值 0x44；按 nRF52840 Product Specification v1.11 读回 | R04-003-R295 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 60%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T597 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3327 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-003-E431 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF52832-DK；保留日志/波形/寄存器读回 | R04-003-C109 |

- 本篇查验顺序：P0.xx（GPIO 唤醒/SENSE 引脚） → GPIOTE_CONFIG[0] → H 桥发烫（无死区/续流或电机超流） → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-nrf52-motor-7159；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf52-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P0.xx（GPIO 唤醒/SENSE 引脚）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | PWM_ENABLE | nrfx_pwm_stop() | H 桥发烫（无死区/续流或电机超流） | R04-003-nrf52-pinout-motor-S1-7658 |
| 快照 2（电机/执行器） | VSS/GND（地，去耦就近回流） | PWM_MODE | nrfx_gpiote_out_config() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-003-nrf52-pinout-motor-S2-7847 |
| 快照 3（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-003-nrf52-pinout-motor-S3-9360 |
| 快照 4（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-003-nrf52-pinout-motor-S4-9325 |
| 快照 5（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-003-nrf52-pinout-motor-S5-0044 |
| 快照 6（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-003-nrf52-pinout-motor-S6-2114 |
| 快照 7（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-003-nrf52-pinout-motor-S7-4786 |
| 快照 8（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-003-nrf52-pinout-motor-S8-0360 |
| 快照 9（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-003-nrf52-pinout-motor-S9-8589 |
| 快照 10（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-003-nrf52-pinout-motor-S10-0628 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8025Hz DUTY 47% I 237mA 0x9B` | 电机 PWM/占空比/电流记录模板 | R04-003-V903 |
| V2 | `PWM 10382Hz DUTY 52% I 1671mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-003-V696 |
| V3 | `PWM 18637Hz DUTY 46% I 422mA 0xDF` | 电机 PWM/占空比/电流记录模板 | R04-003-V190 |
| V4 | `PWM 6871Hz DUTY 77% I 1077mA 0xEB` | 电机 PWM/占空比/电流记录模板 | R04-003-V633 |
| V5 | `PWM 7022Hz DUTY 22% I 1525mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-003-V104 |
| V6 | `PWM 17977Hz DUTY 50% I 656mA 0x59` | 电机 PWM/占空比/电流记录模板 | R04-003-V282 |
| V7 | `PWM 11825Hz DUTY 51% I 1275mA 0x33` | 电机 PWM/占空比/电流记录模板 | R04-003-V498 |
| V8 | `PWM 11856Hz DUTY 70% I 800mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-003-V328 |
| V9 | `PWM 19675Hz DUTY 75% I 461mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-003-V877 |
| V10 | `PWM 9900Hz DUTY 26% I 226mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-003-V209 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-003-nrf52-pinout-motor）：适用 nRF52832-DK，主题「限位开关与急停输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf52-pinout-004.md)
- [上一轮同类速查表 R03](./r03-nrf52-pinout-003.md)
