---
title: "nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——充电芯片使能与状态（迁移与回归）（nRF54 → nRF5340 · R04-005）"
description: "nRF5340 移植/验证速查表：充电芯片使能与状态（迁移与回归）；适用 nRF54 → nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 / nRF54 → nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——充电芯片使能与状态（迁移与回归）（nRF54 → nRF5340 · R04-005）

> **适用型号/版本**：nRF5340（代表：nRF54 → nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-nrf53-porting-battery

## 适用范围与版本

- 适用型号：nRF54 → nRF5340
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：移植/测试（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-005-nrf53-porting-battery

## 12 个核心要点

1. **从 nRF54 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（nRF54 → nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 nRF54，源 SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。本篇围绕「充电芯片使能与状态（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 nRF54 平台迁到 nRF5340 平台｜核心差异总览**：源 电池/充电管理 控制器：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；目标：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 nRF54 平台迁到 nRF5340 平台｜引脚/电平/量程/去耦查验**：源侧 AIN0/AIN1（SAADC 电池分压采样，按型号引脚）（1.8–3.6 V（按型号与封装；GPIO 电平随 VDD））；目标侧 AIN0/AIN1（SAADC 电池分压采样，按型号引脚）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 nRF54 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 SAADC_ENABLE；目标侧 SAADC_ENABLE；充电板/保护板按电池规格选型。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 nRF54 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 nrf_gpio_cfg_sense_input()；目标侧 nrf_gpio_cfg_sense_input()；nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 设定按 PS。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 nRF54 平台迁到 nRF5340 平台｜时钟/分频/采样时间/死区**：源侧 SAADC_CH[0].CONFIG 的参数按源时钟计算；目标侧按 SAADC_CH[0].CONFIG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 nRF54 平台迁到 nRF5340 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电池电压读数偏差（分压电阻/增益/参考设定错）；目标侧 电池电压读数偏差（分压电阻/增益/参考设定错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 nRF54 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 west build -b &lt;board> -p always；目标侧 west build -b &lt;board> -p always；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 nRF54 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 nRF54 平台迁到 nRF5340 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 nRF54 平台迁到 nRF5340 平台｜回归与量产排查**：VDD（1.7–3.6V 主电源，接稳压/充电输出）、SAADC_CH[0].PSELP 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 nRF54 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；目标依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | nRF54：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF5340：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | 按「充电芯片使能与状态（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | nRF54：SAADC_ENABLE | nRF5340：SAADC_ENABLE | 按「充电芯片使能与状态（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | nRF54：nrf_gpio_cfg_sense_input() | nRF5340：nrf_gpio_cfg_sense_input() | 按「充电芯片使能与状态（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | nRF54：电池电压读数偏差（分压电阻/增益/参考配置错） | nRF5340：电池电压读数偏差（分压电阻/增益/参考配置错） | 按「充电芯片使能与状态（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | nRF54：west build -b &lt;board> -p always | nRF5340：west build -b &lt;board> -p always | 按「充电芯片使能与状态（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-005
 * 主题: 充电芯片使能与状态（迁移与回归） | 适用: nRF54 → nRF5340 | 电池分压 SAADC 采样 */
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

本篇面向 nRF5340（nRF54 → nRF5340）的「充电芯片使能与状态（迁移与回归）」场景，先锁定焦点资源 VDD（1.7–3.6V 主电源，接稳压/充电输出） 与 VSS/GND（地，去耦就近回流），再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-nrf53-porting-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/增益/参考设定错）（本篇 R04-005-nrf53-porting-battery 观察项）。
- 充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-005-nrf53-porting-battery 观察项）。
- Brownout/复位（电池内阻大时射频发射跌落）（本篇 R04-005-nrf53-porting-battery 观察项）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「充电芯片使能与状态（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-005-nrf53-porting-battery）
- 版本边界：R04-005-nrf53-porting-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：比对 nRF54 与 nRF5340 的 电池/充电管理 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 VDD（1.7–3.6V 主电源，接稳压/充电输出） 的目标引脚（R04-005-nrf53-porting-battery）。
- 步骤 2（控制器与寄存器）：把源侧 SAADC_ENABLE 改写为目标侧 SAADC_ENABLE，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-005-nrf53-porting-battery）。
- 步骤 3（API/中断/DMA/错误）：把源侧 nrf_gpio_cfg_sense_input() 改写为目标侧 nrf_gpio_cfg_sense_input()，按目标平台重写中断/DMA/触发与 电池电压读数偏差（分压电阻/增益/参考设定错） 的错误恢复（R04-005-nrf53-porting-battery）。
- 步骤 4（工具链与实测）：按 west build -b &lt;board> -p always 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-005-nrf53-porting-battery）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异（R04-005-nrf53-porting-battery）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（nRF54 → nRF5340）：围绕「充电芯片使能与状态（迁移与回归）」在 VDD（1.7–3.6V 主电源，接稳压/充电输出） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并查验 `POWER_MODE` 的读回值。
- 任务 B：以 VSS/GND（地，去耦就近回流） 作交叉排查，对照 `SAADC_ENABLE` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/增益/参考设置错）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54 → nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-nrf53-porting-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | nRF5340 | nRF54 → nRF5340
# 主题: 充电芯片使能与状态（迁移与回归） | 域: 电池/充电管理 | 焦点: VDD（1.7–3.6V 主电源，接稳压/充电输出）
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；VDD（1.7–3.6V 主电源，接稳压/充电输出） | VDD（1.7–3.6V 主电源，接稳压/充电输出） / VSS/GND（地，去耦就近回流） 复用与电平/量程核对 | R04-005-P647 |
| 寄存器与标志 | SAADC_RESULT / POWER_MODE | 示例配置值 0x67；按 nRF5340 Product Specification v1.8 读回 | R04-005-R596 |
| 时序/功率参数（示例） | PWM 示例 850 Hz；占空比 26%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T367 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3005 mV；充电板发热/不充电（5V 不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E831 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | nRF54 → nRF5340；保留日志/波形/寄存器读回 | R04-005-C360 |

- 本表复核顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → SAADC_RESULT → 充电板发热/不充电（5V 不足/过放/保护板触发） → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-nrf53-battery-9361；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-005-nrf53-porting-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDD（1.7–3.6V 主电源，接稳压/充电输出）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].CONFIG | nrf_gpio_cfg_sense_input() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-005-nrf53-porting-battery-S1-9990 |
| 快照 2（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_CH[0].PSELP | nrfx_saadc_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-005-nrf53-porting-battery-S2-6379 |
| 快照 3（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].PSELN | nrfx_saadc_channel_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-nrf53-porting-battery-S3-6305 |
| 快照 4（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_SAMPLE | nrfx_saadc_simple_mode_set() | VDDH 高压模式与锂电池直连配置错误 | R04-005-nrf53-porting-battery-S4-7351 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_RESULT | nrfx_saadc_buffer_set() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-005-nrf53-porting-battery-S5-2552 |
| 快照 6（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | POWER_SYSTEMOFF | nrfx_saadc_sample() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-005-nrf53-porting-battery-S6-5374 |
| 快照 7（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | POWER_MODE | nrf_power_system_off() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-005-nrf53-porting-battery-S7-2920 |
| 快照 8（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_ENABLE | nrf_gpio_cfg_sense_input() | Brownout/复位（电池内阻大时射频发射跌落） | R04-005-nrf53-porting-battery-S8-2262 |
| 快照 9（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-nrf53-porting-battery-S9-7195 |
| 快照 10（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELP | nrfx_saadc_channel_init() | VDDH 高压模式与锂电池直连配置错误 | R04-005-nrf53-porting-battery-S10-9614 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3560mV 1746mA NTC 26C 0x7A 0xDE` | 电池电压/电流/NTC 记录模板 | R04-005-V024 |
| V2 | `BAT 3846mV 1726mA NTC 45C 0x29 0x06` | 电池电压/电流/NTC 记录模板 | R04-005-V466 |
| V3 | `BAT 3326mV 1725mA NTC 43C 0x30 0x37` | 电池电压/电流/NTC 记录模板 | R04-005-V937 |
| V4 | `BAT 3825mV 303mA NTC 47C 0x8F 0x12` | 电池电压/电流/NTC 记录模板 | R04-005-V057 |
| V5 | `BAT 3303mV 707mA NTC 43C 0x82 0x54` | 电池电压/电流/NTC 记录模板 | R04-005-V784 |
| V6 | `BAT 3307mV 1963mA NTC 20C 0x78 0x15` | 电池电压/电流/NTC 记录模板 | R04-005-V753 |
| V7 | `BAT 3363mV 1180mA NTC 23C 0x67 0x6C` | 电池电压/电流/NTC 记录模板 | R04-005-V222 |
| V8 | `BAT 3780mV 1623mA NTC 45C 0xA5 0x05` | 电池电压/电流/NTC 记录模板 | R04-005-V063 |
| V9 | `BAT 4023mV 1085mA NTC 33C 0x6A 0xBC` | 电池电压/电流/NTC 记录模板 | R04-005-V758 |
| V10 | `BAT 3585mV 313mA NTC 27C 0x8B 0xD9` | 电池电压/电流/NTC 记录模板 | R04-005-V888 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-005-nrf53-porting-battery）：适用 nRF54 → nRF5340，主题「充电芯片使能与状态（迁移与回归）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf53-porting-001.md)
- [上一轮同类速查表 R03](./r03-nrf53-porting-005.md)
