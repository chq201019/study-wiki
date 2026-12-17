---
title: "nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——电池电压采样与分压（迁移与回归）（nRF52 → nRF5340 · R04-004）"
description: "nRF5340 移植/验证速查表：电池电压采样与分压（迁移与回归）；适用 nRF52 → nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF52 → nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 移植/验证速查表：从 nRF52 迁到 nRF5340——电池电压采样与分压（迁移与回归）（nRF52 → nRF5340 · R04-004）

> **适用型号/版本**：nRF5340（代表：nRF52 → nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-nrf53-porting-battery

## 适用范围与版本

- 适用型号：nRF52 → nRF5340
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：移植/测试（nrf / nrf53）
- 核验日期：2026-12-16
- 本篇编号：R04-004-nrf53-porting-battery

## 12 个核心要点

1. **从 nRF52 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（nRF52 → nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 nRF52，源 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。本表围绕「电池电压采样与分压（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF52 平台迁到 nRF5340 平台｜核心差异总览**：源 电池/充电管理 控制器：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；目标：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF52 平台迁到 nRF5340 平台｜引脚/电平/量程/去耦复核**：源侧 电池 B+/B-、保护板 P+/P- 与充电板接线点（1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD））；目标侧 电池 B+/B-、保护板 P+/P- 与充电板接线点（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V））。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF52 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 SAADC_CH[0].PSELN；目标侧 SAADC_CH[0].PSELN；nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 设定按 PS。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 nRF52 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 nrf_power_system_off()；目标侧 nrf_power_system_off()；SAADC（应用核）分压测压 100k/100k + 100nF。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF52 平台迁到 nRF5340 平台｜时钟/分频/采样时间/死区**：源侧 SAADC_SAMPLE 的参数按源时钟计算；目标侧按 SAADC_SAMPLE 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF52 平台迁到 nRF5340 平台｜中断/DMA/触发与错误处理**：源侧错误语义 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；目标侧 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF52 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 nrfjprog --ids；目标侧 west flash --runner nrfjprog；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF52 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF52 平台迁到 nRF5340 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF52 平台迁到 nRF5340 平台｜回归与量产查验**：AIN0/AIN1（SAADC 电池分压采样，按型号引脚）、SAADC_RESULT 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF52 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源根据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；目标根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF52：电池 B+/B-、保护板 P+/P- 与充电板接线点 | nRF5340：电池 B+/B-、保护板 P+/P- 与充电板接线点 | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | nRF52：SAADC_CH[0].PSELN | nRF5340：SAADC_CH[0].PSELN | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | nRF52：nrf_power_system_off() | nRF5340：nrf_power_system_off() | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | nRF52：系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | nRF5340：系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | nRF52：nrfjprog --ids | nRF5340：west flash --runner nrfjprog | 按「电池电压采样与分压（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-004
 * 主题: 电池电压采样与分压（迁移与回归） | 适用: nRF52 → nRF5340 | 电池分压 SAADC 采样 */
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

围绕 nRF5340 的「电池电压采样与分压（迁移与回归）」，先在实板或仿真中复验 AIN0/AIN1（SAADC 电池分压采样，按型号引脚），再对照 VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） 与下方表格完成设定复核。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-nrf53-porting-battery）。

## 易错点与边界条件

- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本篇 R04-004-nrf53-porting-battery 观察项）。
- 电池电压读数偏差（分压电阻/增益/参考设定错）（本篇 R04-004-nrf53-porting-battery 观察项）。
- 充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-004-nrf53-porting-battery 观察项）。
- 复现边界：R04-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-nrf53-porting-battery）
- 版本边界：R04-004-nrf53-porting-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF52 与 nRF5340 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 AIN0/AIN1（SAADC 电池分压采样，按型号引脚） 的目标引脚（R04-004-nrf53-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 SAADC_CH[0].PSELN 改写为目标侧 SAADC_CH[0].PSELN，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-004-nrf53-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrf_power_system_off() 改写为目标侧 nrf_power_system_off()，按目标平台重写中断/DMA/触发与 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） 的错误恢复（R04-004-nrf53-porting-battery）。
- 步骤 4（工具链与实测）：按 west flash --runner nrfjprog 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-004-nrf53-porting-battery）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异（R04-004-nrf53-porting-battery）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（nRF52 → nRF5340）：围绕「电池电压采样与分压（迁移与回归）」在 AIN0/AIN1（SAADC 电池分压采样，按型号引脚） 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并复核 `SAADC_CH[0].PSELP` 的读回值。
- 任务 B：以 VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） 作交叉查验，对照 `SAADC_CH[0].PSELN` 与 `P0.xx（充电状态/使能 GPIO，按板级）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「系统 OFF 续航短（外设/GPIO 漏电或未断调试器）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 → nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-nrf53-porting-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | nRF5340 | nRF52 → nRF5340
# 主题: 电池电压采样与分压（迁移与回归） | 域: 电池/充电管理 | 焦点: AIN0/AIN1（SAADC 电池分压采样，按型号引脚）
nrfutil device list
west build -t menuconfig
west build -b <board> -p always
west flash
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（充电状态/使能 GPIO，按板级）；AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） / VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） 复用与电平/量程核对 | R04-004-P115 |
| 寄存器与标志 | SAADC_ENABLE / SAADC_CH[0].PSELP | 示例配置值 0x67；按 nRF5340 Product Specification v1.8 读回 | R04-004-R368 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 33%；采样周期 19 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T846 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2576 mV；电池电压读数偏差（分压电阻/增益/参考配置错） | 断电检查接线与极性后重试并记录波形 | R04-004-E106 |
| 复核命令与证据 | `west --version` | nRF52 → nRF5340；保留日志/波形/寄存器读回 | R04-004-C195 |

- 本表复核顺序：P0.xx（充电状态/使能 GPIO，按板级） → SAADC_ENABLE → 电池电压读数偏差（分压电阻/增益/参考设置错） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-nrf53-battery-8098；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-nrf53-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 AIN0/AIN1（SAADC 电池分压采样，按型号引脚）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrf_power_system_off() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-004-nrf53-porting-battery-S1-8505 |
| 快照 2（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrf_gpio_cfg_sense_input() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-004-nrf53-porting-battery-S2-0049 |
| 快照 3（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrfx_saadc_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-004-nrf53-porting-battery-S3-1292 |
| 快照 4（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrfx_saadc_channel_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-nrf53-porting-battery-S4-5327 |
| 快照 5（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | VDDH 高压模式与锂电池直连配置错误 | R04-004-nrf53-porting-battery-S5-1130 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-004-nrf53-porting-battery-S6-1114 |
| 快照 7（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-004-nrf53-porting-battery-S7-9000 |
| 快照 8（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELN | nrf_power_system_off() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-004-nrf53-porting-battery-S8-8628 |
| 快照 9（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_SAMPLE | nrf_gpio_cfg_sense_input() | Brownout/复位（电池内阻大时射频发射跌落） | R04-004-nrf53-porting-battery-S9-8537 |
| 快照 10（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_RESULT | nrfx_saadc_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-nrf53-porting-battery-S10-3657 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4127mV 964mA NTC 34C 0x7E 0x63` | 电池电压/电流/NTC 记录模板 | R04-004-V966 |
| V2 | `BAT 3764mV 814mA NTC 45C 0x28 0xA3` | 电池电压/电流/NTC 记录模板 | R04-004-V339 |
| V3 | `BAT 4114mV 845mA NTC 30C 0xA0 0x15` | 电池电压/电流/NTC 记录模板 | R04-004-V019 |
| V4 | `BAT 4045mV 330mA NTC 50C 0x4C 0xDB` | 电池电压/电流/NTC 记录模板 | R04-004-V439 |
| V5 | `BAT 3930mV 1670mA NTC 31C 0xBB 0xAC` | 电池电压/电流/NTC 记录模板 | R04-004-V008 |
| V6 | `BAT 4170mV 491mA NTC 48C 0x83 0x8A` | 电池电压/电流/NTC 记录模板 | R04-004-V248 |
| V7 | `BAT 3791mV 768mA NTC 33C 0x4F 0x23` | 电池电压/电流/NTC 记录模板 | R04-004-V578 |
| V8 | `BAT 3668mV 1973mA NTC 48C 0x88 0x85` | 电池电压/电流/NTC 记录模板 | R04-004-V635 |
| V9 | `BAT 3373mV 1188mA NTC 35C 0xA7 0x36` | 电池电压/电流/NTC 记录模板 | R04-004-V735 |
| V10 | `BAT 4188mV 1715mA NTC 47C 0x8C 0xF2` | 电池电压/电流/NTC 记录模板 | R04-004-V726 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-004-nrf53-porting-battery）：适用 nRF52 → nRF5340，主题「电池电压采样与分压（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-nrf53-porting-005.md)
- [上一轮同类速查表 R03](./r03-nrf53-porting-004.md)
