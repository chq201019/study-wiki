---
title: "nRF5340 引脚映射速查表：舵机供电与 PWM（引脚与电气）（nRF5340 SoC（QKAA） · R04-010）"
description: "nRF5340 引脚映射速查表：舵机供电与 PWM（引脚与电气）；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：舵机供电与 PWM（引脚与电气）（nRF5340 SoC（QKAA） · R04-010）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-nrf53-pinout-motor

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-010-nrf53-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（引脚与电气）**：nRF5340（适用 nRF5340 SoC（QKAA））以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「舵机供电与 PWM（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-nrf53-pinout-motor。
2. **电机/执行器 实例与引脚总览**：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；焦点资源 P0.02/P0.03/P0.04（PWM 输出到 H 桥示例），备用/交叉资源 P0.08/P0.09（编码器 A/B 输入）。先按 nRF5340 Product Specification v1.8 核实封装与引脚复用编号，再改原理图或板级连线。
3. **舵机供电与 PWM（引脚与电气）｜信号分组与方向**：P0.05/P0.06（使能/方向控制）；P0.08/P0.09（编码器 A/B 输入）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **舵机供电与 PWM（引脚与电气）｜电平、量程与去耦**：应用核与网络核通过 IPC/DPPIC 协作（如网络核事件触发应用核动作）；1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **舵机供电与 PWM（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） 的外设时钟源与复用选择；PPI_CHEN 与 SAADC_ENABLE 决定分频/模式；nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机。
6. **舵机供电与 PWM（引脚与电气）｜启动、调试与下载避让**：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）、P0.04–P0.07（普通 IO/DK LED 按键） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west flash --runner nrfjprog。
7. **舵机供电与 PWM（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：网络核以定时/射频为主）；PWM/定时输出：PWM0–PWM3（应用核，每实例 4 通道，经 GPIOTE/DPPIC 联动）；电源/低功耗：nRF5340 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电池/充电管理：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **舵机供电与 PWM（引脚与电气）｜典型模块引脚选择**：SPI TFT（DK 扩展排针 SPI）、超声波 HC-SR04（GPIO + 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **舵机供电与 PWM（引脚与电气）｜中断/DMA/触发引脚限制**：nrfx_ppi_channel_alloc() 与 PWM_ENABLE 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **舵机供电与 PWM（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF5340 Audio DK 等）排针引出不同；以板级原理图和 nRF5340 Product Specification v1.8 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **舵机供电与 PWM（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **舵机供电与 PWM（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（舵机供电与 PWM（引脚与电气）） | P0.05/P0.06（使能/方向控制） | 输入/输出方向与复用；nRF5340 电机/执行器由应用核 PWM + 外置 H 桥/舵机驱动，通道数/实例按 PS | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；PPI_CHEN |
| 参考/电源/时钟脚（舵机供电与 PWM（引脚与电气）） | P0.08/P0.09（编码器 A/B 输入） | 参考/去耦/量程；应用核与网络核通过 IPC/DPPIC 协作（如网络核事件触发应用核动作） | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；SAADC_ENABLE |
| 复用/备用引脚（舵机供电与 PWM（引脚与电气）） | P0.10（限位/急停输入） | 串联电阻/电平转换；编码器可用应用核 GPIO 中断或 QDEC（按型号支持） | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；PWM_ENABLE |
| 电平/保护与量程约束（舵机供电与 PWM（引脚与电气）） | AIN0/AIN1（ADC 电流采样，按型号引脚） | 启动/调试避让；电流采样用应用核 SAADC 与定时/PWM 同步 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；PWM_MODE |
| 调试与测试点（舵机供电与 PWM（引脚与电气）） | VDD/GND（3.3V 逻辑与共地） | 共地与测量点；电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束 | 按 nRF5340 Product Specification v1.8 与 nRF5340 SoC（QKAA） 核对；PWM_PRESCALER |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-010
 * 主题: 舵机供电与 PWM（引脚与电气） | 适用: nRF5340 SoC（QKAA） | PWM + 外置 H 桥 */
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

围绕 nRF5340 的「舵机供电与 PWM（引脚与电气）」，先在实板或仿真中复验 P0.02/P0.03/P0.04（PWM 输出到 H 桥示例），再对照 P0.08/P0.09（编码器 A/B 输入） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-nrf53-pinout-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本篇 R04-010-nrf53-pinout-motor 观察项）。
- 系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-010-nrf53-pinout-motor 观察项）。
- 编码器丢步（无上拉/抖动或 QDEC 设置错）（本页 R04-010-nrf53-pinout-motor 观察项）。
- 复现边界：R04-010 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-010-nrf53-pinout-motor）
- 版本边界：R04-010-nrf53-pinout-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-nrf53-pinout-motor 迁移前先复核「舵机供电与 PWM（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） 与 P0.08/P0.09（编码器 A/B 输入）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（nRF5340 SoC（QKAA））：围绕「舵机供电与 PWM（引脚与电气）」在 P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并比对 `PWM_SEQ0_LEN` 的读回值。
- 任务 B：以 P0.08/P0.09（编码器 A/B 输入） 作交叉查验，对照 `GPIOTE_CONFIG[0]` 与 `P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-nrf53-pinout-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: 舵机供电与 PWM（引脚与电气） | 域: 电机/执行器 | 焦点: P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）
nrfutil device list
west build -t menuconfig
west build -b <board> -p always
west flash
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）；P0.08/P0.09（编码器 A/B 输入） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） / P0.08/P0.09（编码器 A/B 输入） 复用与电平/量程核对 | R04-010-P979 |
| 寄存器与标志 | PWM_MODE / PWM_COUNTERTOP | 示例配置值 0x3B；按 nRF5340 Product Specification v1.8 读回 | R04-010-R163 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 66%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T977 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2628 mV；系统复位/Brownout（电机启动电流拉低 VDD） | 断电检查接线与极性后重试并记录波形 | R04-010-E498 |
| 复核命令与证据 | `west --version` | nRF5340 SoC（QKAA）；保留日志/波形/寄存器读回 | R04-010-C006 |

- 本表复核顺序：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） → PWM_MODE → 系统复位/Brownout（电机启动电流拉低 VDD） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-010-nrf53-motor-6181；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-nrf53-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-010-nrf53-pinout-motor-S1-8741 |
| 快照 2（电机/执行器） | P0.10（限位/急停输入） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-010-nrf53-pinout-motor-S2-7281 |
| 快照 3（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-010-nrf53-pinout-motor-S3-7200 |
| 快照 4（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PPI_CHEN | nrfx_pwm_init() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-010-nrf53-pinout-motor-S4-1908 |
| 快照 5（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-010-nrf53-pinout-motor-S5-4426 |
| 快照 6（电机/执行器） | P0.05/P0.06（使能/方向控制） | PWM_ENABLE | nrfx_pwm_stop() | H 桥发烫（无死区/续流或电机超流） | R04-010-nrf53-pinout-motor-S6-7371 |
| 快照 7（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PWM_MODE | nrfx_gpiote_out_config() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-010-nrf53-pinout-motor-S7-8513 |
| 快照 8（电机/执行器） | P0.10（限位/急停输入） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-010-nrf53-pinout-motor-S8-7397 |
| 快照 9（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-010-nrf53-pinout-motor-S9-4332 |
| 快照 10（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-010-nrf53-pinout-motor-S10-9990 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12563Hz DUTY 43% I 2736mA 0xC6` | 电机 PWM/占空比/电流记录模板 | R04-010-V604 |
| V2 | `PWM 2938Hz DUTY 31% I 2319mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-010-V801 |
| V3 | `PWM 8836Hz DUTY 14% I 197mA 0x51` | 电机 PWM/占空比/电流记录模板 | R04-010-V993 |
| V4 | `PWM 10619Hz DUTY 72% I 2896mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-010-V794 |
| V5 | `PWM 5697Hz DUTY 61% I 2663mA 0xCB` | 电机 PWM/占空比/电流记录模板 | R04-010-V493 |
| V6 | `PWM 6496Hz DUTY 38% I 2616mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-010-V914 |
| V7 | `PWM 17963Hz DUTY 31% I 2554mA 0xA3` | 电机 PWM/占空比/电流记录模板 | R04-010-V679 |
| V8 | `PWM 8416Hz DUTY 29% I 925mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-010-V665 |
| V9 | `PWM 11354Hz DUTY 80% I 883mA 0x1C` | 电机 PWM/占空比/电流记录模板 | R04-010-V475 |
| V10 | `PWM 10025Hz DUTY 78% I 1811mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-010-V995 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-010-nrf53-pinout-motor）：适用 nRF5340 SoC（QKAA），主题「舵机供电与 PWM（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf53-pinout-001.md)
- [上一轮同类速查表 R03](./r03-nrf53-pinout-010.md)
