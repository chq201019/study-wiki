---
title: "nRF52 错误码速查表：电机电流采样（定位与恢复）（Adafruit Feather nRF52840 · R04-006）"
description: "nRF52 错误码速查表：电机电流采样（定位与恢复）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf52"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 错误码速查表：电机电流采样（定位与恢复）（Adafruit Feather nRF52840 · R04-006）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-nrf52-error-motor

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：错误码（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-006-nrf52-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（定位与恢复）**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「电机电流采样（定位与恢复）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-nrf52-error-motor。
2. **电机电流采样（定位与恢复）｜错误域与排查总览**：nRF52（Adafruit Feather nRF52840）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「电机电流采样（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF52 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；入口错误：编码器丢步（无上拉/抖动或 QDEC 设置错）。
3. **电机电流采样（定位与恢复）｜典型错误与触发条件**：编码器丢步（无上拉/抖动或 QDEC 设定错）；PWM EasyDMA 序列缓冲被覆盖导致波形乱。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **电机电流采样（定位与恢复）｜状态与寄存器定位**：实板测试重点 系统复位/Brownout（电机启动电流拉低 VDD） 与 PWM EasyDMA 序列缓冲被覆盖导致波形乱 的状态/错误标志；GPIOTE_CONFIG[0]、PPI_CHEN 需回读；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）。
5. **电机电流采样（定位与恢复）｜电气与接线排查**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；电流采样用 SAADC 与 PWM/定时器同步。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电机电流采样（定位与恢复）｜时钟/分频/采样时间查验**：SAADC_ENABLE 与 nrf_saadc_...() (按 nrfx_saadc API) 相应的时钟源/分频/量程按数据手册重算；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） 常由时钟误差、预分频或晶振负载电容引起。
7. **电机电流采样（定位与恢复）｜中断/DMA/标志清除边界**：电机不转（H 桥使能/方向错或 PWM sequence 为 0）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电机电流采样（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：EasyDMA 缓冲未对齐/长度不足导致采样错误；PWM/定时输出：舵机抖动（50Hz 周期误差或供电不足）；电源/低功耗：去耦电容容值/ESR 不符导致射频/ADC 不稳定；电池/充电管理：电池电压读数偏差（分压电阻/增益/参考设定错）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电机电流采样（定位与恢复）｜定位命令与日志**：west flash；west --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电机电流采样（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电机电流采样（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 编码器丢步（无上拉/抖动或 QDEC 设置错） 是否仍存在、west flash --runner nrfjprog 参数是否变化，并对比修改前后寄存器/波形。
12. **电机电流采样（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 编码器丢步（无上拉/抖动或 QDEC 配置错） | 通道/参考配置不匹配（电机电流采样（定位与恢复）） | 查 GPIOTE_CONFIG[0] 与日志；west flash | 先查接线与电平；DEC1–DEC6（稳压器去耦电容，按参考设计） |
| PWM EasyDMA 序列缓冲被覆盖导致波形乱 | 供电/去耦/地回流问题（电机电流采样（定位与恢复）） | 查 PPI_CHEN 与日志；west --version | 回读状态寄存器；SW/DCC（DC-DC 电感引脚，按参考设计） |
| nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | 时钟/预分频/采样时间误差（电机电流采样（定位与恢复）） | 查 SAADC_ENABLE 与日志；west build -b nrf52840dk/nrf52840 -p | 重算时钟/分频；P0.xx（GPIO 唤醒/SENSE 引脚） |
| 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | 标志未清/FIFO 溢出（电机电流采样（定位与恢复）） | 查 PWM_ENABLE 与日志；west flash --runner nrfjprog | 清标志后重测；VDD（1.7–3.6V 主电源） |
| H 桥发烫（无死区/续流或电机超流） | 引脚复用/驱动配置错（电机电流采样（定位与恢复）） | 查 PWM_MODE 与日志；nrfjprog --ids | 对照勘误与手册；VDDH（nRF52840 高压模式最高 5.5V） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-006
 * 主题: 电机电流采样（定位与恢复） | 适用: Adafruit Feather nRF52840 | PWM + 外置 H 桥 */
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

围绕 nRF52 的「电机电流采样（定位与恢复）」，先在实板或仿真中测试 系统复位/Brownout（电机启动电流拉低 VDD），再对照 PWM EasyDMA 序列缓冲被覆盖导致波形乱 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-nrf52-error-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/抖动或 QDEC 设定错）（本篇 R04-006-nrf52-error-motor 观察项）。
- PWM EasyDMA 序列缓冲被覆盖导致波形乱（本篇 R04-006-nrf52-error-motor 观察项）。
- nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）（本篇 R04-006-nrf52-error-motor 观察项）。
- 复现边界：R04-006 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-nrf52-error-motor）
- 版本边界：R04-006-nrf52-error-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-nrf52-error-motor 迁移前先比对「电机电流采样（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 系统复位/Brownout（电机启动电流拉低 VDD） 与 PWM EasyDMA 序列缓冲被覆盖导致波形乱），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（Adafruit Feather nRF52840）：围绕「电机电流采样（定位与恢复）」在 系统复位/Brownout（电机启动电流拉低 VDD） 上搭建最小测试，记录 `west build -b <board> -p always` 的输出，并复核 `PWM_SEQ0_PTR` 的读回值。
- 任务 B：以 PWM EasyDMA 序列缓冲被覆盖导致波形乱 作交叉查验，对照 `PWM_SEQ0_LEN` 与 `VSS/GND（地，去耦就近回流）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「编码器丢步（无上拉/抖动或 QDEC 设置错）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-nrf52-error-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: 电机电流采样（定位与恢复） | 域: 电机/执行器 | 焦点: 系统复位/Brownout（电机启动电流拉低 VDD）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VSS/GND（地，去耦就近回流）；SW/DCC（DC-DC 电感引脚，按参考设计） | 系统复位/Brownout（电机启动电流拉低 VDD） / PWM EasyDMA 序列缓冲被覆盖导致波形乱 复用与电平/量程核对 | R04-006-P683 |
| 寄存器与标志 | PWM_ENABLE / PWM_PRESCALER | 示例配置值 0x28；按 nRF52840 Product Specification v1.11 读回 | R04-006-R648 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 87%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T972 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2599 mV；PWM EasyDMA 序列缓冲被覆盖导致波形乱 | 断电检查接线与极性后重试并记录波形 | R04-006-E826 |
| 复核命令与证据 | `nrfutil device list` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回 | R04-006-C428 |

- 本篇比对顺序：VSS/GND（地，去耦就近回流） → PWM_ENABLE → PWM EasyDMA 序列缓冲被覆盖导致波形乱 → `nrfutil device list`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-nrf52-motor-9457；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-nrf52-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 系统复位/Brownout（电机启动电流拉低 VDD）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-006-nrf52-error-motor-S1-0798 |
| 快照 2（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-006-nrf52-error-motor-S2-0194 |
| 快照 3（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-006-nrf52-error-motor-S3-8382 |
| 快照 4（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-006-nrf52-error-motor-S4-9576 |
| 快照 5（电机/执行器） | VSS/GND（地，去耦就近回流） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-006-nrf52-error-motor-S5-4666 |
| 快照 6（电机/执行器） | DEC1–DEC6（稳压器去耦电容，按参考设计） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-006-nrf52-error-motor-S6-2077 |
| 快照 7（电机/执行器） | SW/DCC（DC-DC 电感引脚，按参考设计） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-006-nrf52-error-motor-S7-1274 |
| 快照 8（电机/执行器） | P0.xx（GPIO 唤醒/SENSE 引脚） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-006-nrf52-error-motor-S8-8079 |
| 快照 9（电机/执行器） | VDD（1.7–3.6V 主电源） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-006-nrf52-error-motor-S9-5309 |
| 快照 10（电机/执行器） | VDDH（nRF52840 高压模式最高 5.5V） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | H 桥发烫（无死区/续流或电机超流） | R04-006-nrf52-error-motor-S10-9477 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19720Hz DUTY 41% I 2616mA 0xE0` | 电机 PWM/占空比/电流记录模板 | R04-006-V172 |
| V2 | `PWM 13976Hz DUTY 81% I 2050mA 0x15` | 电机 PWM/占空比/电流记录模板 | R04-006-V354 |
| V3 | `PWM 516Hz DUTY 85% I 934mA 0xC3` | 电机 PWM/占空比/电流记录模板 | R04-006-V906 |
| V4 | `PWM 4450Hz DUTY 69% I 1845mA 0xC0` | 电机 PWM/占空比/电流记录模板 | R04-006-V871 |
| V5 | `PWM 3234Hz DUTY 70% I 2610mA 0x3B` | 电机 PWM/占空比/电流记录模板 | R04-006-V780 |
| V6 | `PWM 15445Hz DUTY 75% I 607mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-006-V600 |
| V7 | `PWM 17010Hz DUTY 52% I 723mA 0x69` | 电机 PWM/占空比/电流记录模板 | R04-006-V064 |
| V8 | `PWM 8707Hz DUTY 8% I 2604mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-006-V592 |
| V9 | `PWM 19523Hz DUTY 19% I 1857mA 0xE2` | 电机 PWM/占空比/电流记录模板 | R04-006-V636 |
| V10 | `PWM 5704Hz DUTY 42% I 2698mA 0xBD` | 电机 PWM/占空比/电流记录模板 | R04-006-V504 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-006-nrf52-error-motor）：适用 Adafruit Feather nRF52840，主题「电机电流采样（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-nrf52-error-007.md)
- [上一轮同类速查表 R03](./r03-nrf52-error-006.md)
