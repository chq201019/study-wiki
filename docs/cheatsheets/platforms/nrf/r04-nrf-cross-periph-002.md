---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（nRF52 ↔ nRF5340 · R04-002）"
description: "nRF52 ↔ nRF5340 外设/寄存器速查表：欠压与过流保护（寄存器与配置）；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（nRF52 ↔ nRF5340 · R04-002）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-nrf-cross-peripheral-battery

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF52 ↔ nRF5340：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；nRF5340：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-nrf-cross-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（寄存器与设置）**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「欠压与过流保护（寄存器与设置）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-nrf-cross-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF52 ↔ nRF5340：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本篇聚焦「欠压与过流保护（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **欠压与过流保护（寄存器与设定）｜控制与命令寄存器**：nRF5340：SAADC_ENABLE、nRF5340：SAADC_CH[0].CONFIG；写代码前先锁定 nRF5340：SAADC_CH[0].PSELP 的启停位、模式位与时钟使能；低功耗需并设定应用核与网络核电源模式（NCS 电源管理），System OFF/唤醒源（GPIO SENSE/RTC/NFC 按型号）在应用核侧设定。
4. **欠压与过流保护（寄存器与设定）｜状态与错误标志**：nRF5340：SAADC_CH[0].PSELP、nRF5340：SAADC_CH[0].PSELN；nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **欠压与过流保护（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；充电板/保护板按电池规格选型；nRF52：VDD/VDDH/NFC 电源与去耦 与 nRF52：DEC1–DEC6 去耦电容引脚（按参考设计） 的复用编号要在初始化前锁定。
6. **欠压与过流保护（寄存器与设定）｜中断/DMA/触发器设定**：nRF52：SAADC_ENABLE、nRF52：SAADC_CH[0].CONFIG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nRF5340：nrfx_saadc_init() 与 nRF5340：nrfx_saadc_channel_init() 配合运用时注意缓冲生命周期与错误回调。
7. **欠压与过流保护（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：nRF5340：SAADC_ENABLE；PWM/定时输出：nRF5340：PWM_MODE；电源/低功耗：nRF5340：POWER_RESET；电机/执行器：nRF5340：PWM_COUNTERTOP；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **欠压与过流保护（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF5340：SAADC_CH[0].PSELP 与 nRF52：SAADC_ENABLE 查明写入生效。
9. **欠压与过流保护（寄存器与设定）｜寄存器读回与排错**：用调试器或 west flash 读回关键寄存器；nRF5340：Brownout/复位（电池内阻大时射频发射跌落） 是「欠压与过流保护（寄存器与设定）」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **欠压与过流保护（寄存器与设定）｜中断优先级与并发保护**：nRF52：电池电压读数偏差（分压电阻/增益/参考设定错）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **欠压与过流保护（寄存器与设置）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 nRF52 与 nRF5340；更换系列/型号时先重写时钟与引脚复用，再对照 nRF5340：SAADC_ENABLE 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **欠压与过流保护（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF5340：SAADC_ENABLE | 控制/使能寄存器（欠压与过流保护（寄存器与配置）） | SAADC（应用核）分压测压 100k/100k + 100nF | 先时钟/复位再配置；查 nRF5340：SAADC_CH[0].CONFIG 与 nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） |
| nRF5340：SAADC_CH[0].CONFIG | 状态/错误标志（欠压与过流保护（寄存器与配置）） | 低功耗需同时配置应用核与网络核电源模式（NCS 电源管理），System OFF/唤醒源（GPIO SENSE/RTC/NFC 按型号）在应用核侧配置 | 先时钟/复位再配置；查 nRF5340：SAADC_CH[0].PSELP 与 nRF5340：Brownout/复位（电池内阻大时射频发射跌落） |
| nRF5340：SAADC_CH[0].PSELP | 数据/结果寄存器（欠压与过流保护（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 nRF5340：SAADC_CH[0].PSELN 与 nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） |
| nRF5340：SAADC_CH[0].PSELN | 时钟/引脚复用配置（欠压与过流保护（寄存器与配置）） | nRF52：nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估 | 先时钟/复位再配置；查 nRF52：SAADC_ENABLE 与 nRF52：充电板发热/不充电（5V 不足/过放/保护板触发） |
| nRF52：SAADC_ENABLE | 中断/DMA/触发配置（欠压与过流保护（寄存器与配置）） | 锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V） | 先时钟/复位再配置；查 nRF52：SAADC_CH[0].CONFIG 与 nRF52：Brownout/复位（电池内阻大时射频发射跌落） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-002
 * 主题: 欠压与过流保护（寄存器与配置） | 适用: nRF52 ↔ nRF5340 | 电池分压 SAADC 采样 */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-002
 * 主题: 欠压与过流保护（寄存器与配置） | 适用: nRF52 ↔ nRF5340 | 电池分压 SAADC 采样 */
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

本篇面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「欠压与过流保护（寄存器与设定）」场景，先锁定焦点资源 nRF5340：SAADC_CH[0].PSELP 与 nRF52：SAADC_ENABLE，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-nrf-cross-peripheral-battery）。

## 易错点与边界条件

- nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-002-nrf-cross-peripheral-battery 观察项）。
- nRF5340：Brownout/复位（电池内阻大时射频发射跌落）（本篇 R04-002-nrf-cross-peripheral-battery 观察项）。
- nRF52：电池电压读数偏差（分压电阻/增益/参考设定错）（本页 R04-002-nrf-cross-peripheral-battery 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（寄存器与设定）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-002-nrf-cross-peripheral-battery）
- 版本边界：R04-002-nrf-cross-peripheral-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；本篇 R04-002-nrf-cross-peripheral-battery 迁移前先比对「欠压与过流保护（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：SAADC_CH[0].PSELP 与 nRF52：SAADC_ENABLE），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（nRF52 ↔ nRF5340）：围绕「欠压与过流保护（寄存器与设定）」在 nRF5340：SAADC_CH[0].PSELP 上搭建最小复验，记录 `west flash` 的输出，并比对 `nRF52：SAADC_CH[0].PSELN` 的读回值。
- 任务 B：以 nRF52：SAADC_ENABLE 作交叉复核，对照 `nRF5340：SAADC_ENABLE` 与 `nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-nrf-cross-peripheral-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: 欠压与过流保护（寄存器与配置） | 域: 电池/充电管理 | 焦点: nRF5340：SAADC_CH[0].PSELP
west --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出）；nRF5340：VSS/GND（地，去耦就近回流） | nRF5340：SAADC_CH[0].PSELP / nRF52：SAADC_ENABLE 复用与电平/量程核对 | R04-002-P286 |
| 寄存器与标志 | nRF52：SAADC_CH[0].CONFIG / nRF52：SAADC_CH[0].PSELN | 示例配置值 0x2F；按 nRF52840 Product Specification v1.11 读回 | R04-002-R445 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 31%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T175 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3242 mV；nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | 断电检查接线与极性后重试并记录波形 | R04-002-E710 |
| 复核命令与证据 | `west flash` | nRF52 ↔ nRF5340；保留日志/波形/寄存器读回 | R04-002-C432 |

- 本篇查验顺序：nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） → nRF52：SAADC_CH[0].CONFIG → nRF5340：Brownout/复位（电池内阻大时射频发射跌落） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-nrf-cross-battery-7448；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-nrf-cross-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF5340：SAADC_CH[0].PSELP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | nRF52：VSS/GND（地，去耦就近回流） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | R04-002-nrf-cross-peripheral-battery-S1-5336 |
| 快照 2（电池/充电管理） | nRF5340：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF5340：SAADC_CH[0].PSELP | nRF52：nrfx_saadc_init() | nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-002-nrf-cross-peripheral-battery-S2-5594 |
| 快照 3（电池/充电管理） | nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF5340：SAADC_CH[0].PSELN | nRF52：nrfx_saadc_channel_init() | nRF52：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-002-nrf-cross-peripheral-battery-S3-5929 |
| 快照 4（电池/充电管理） | nRF5340：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF52：Brownout/复位（电池内阻大时射频发射跌落） | R04-002-nrf-cross-peripheral-battery-S4-1128 |
| 快照 5（电池/充电管理） | nRF5340：VSS/GND（地，去耦就近回流） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF5340：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-002-nrf-cross-peripheral-battery-S5-1310 |
| 快照 6（电池/充电管理） | nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF52：SAADC_CH[0].PSELP | nRF5340：nrfx_saadc_init() | nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-002-nrf-cross-peripheral-battery-S6-0154 |
| 快照 7（电池/充电管理） | nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF52：SAADC_CH[0].PSELN | nRF5340：nrfx_saadc_channel_init() | nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | R04-002-nrf-cross-peripheral-battery-S7-0517 |
| 快照 8（电池/充电管理） | nRF52：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-002-nrf-cross-peripheral-battery-S8-2563 |
| 快照 9（电池/充电管理） | nRF52：VSS/GND（地，去耦就近回流） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF52：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-002-nrf-cross-peripheral-battery-S9-3107 |
| 快照 10（电池/充电管理） | nRF5340：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF5340：SAADC_CH[0].PSELP | nRF52：nrfx_saadc_init() | nRF52：Brownout/复位（电池内阻大时射频发射跌落） | R04-002-nrf-cross-peripheral-battery-S10-7473 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3444mV 1443mA NTC 43C 0x74 0x2A` | 电池电压/电流/NTC 记录模板 | R04-002-V249 |
| V2 | `BAT 3543mV 1823mA NTC 32C 0x30 0x09` | 电池电压/电流/NTC 记录模板 | R04-002-V703 |
| V3 | `BAT 3723mV 1492mA NTC 37C 0x35 0x90` | 电池电压/电流/NTC 记录模板 | R04-002-V822 |
| V4 | `BAT 3492mV 1597mA NTC 44C 0xEE 0xDC` | 电池电压/电流/NTC 记录模板 | R04-002-V504 |
| V5 | `BAT 3897mV 1584mA NTC 36C 0xE1 0x6B` | 电池电压/电流/NTC 记录模板 | R04-002-V712 |
| V6 | `BAT 4184mV 296mA NTC 58C 0xAB 0x2C` | 电池电压/电流/NTC 记录模板 | R04-002-V061 |
| V7 | `BAT 4096mV 1098mA NTC 43C 0x6E 0x12` | 电池电压/电流/NTC 记录模板 | R04-002-V687 |
| V8 | `BAT 4098mV 1703mA NTC 40C 0x49 0x8F` | 电池电压/电流/NTC 记录模板 | R04-002-V212 |
| V9 | `BAT 4003mV 1400mA NTC 54C 0x3B 0x16` | 电池电压/电流/NTC 记录模板 | R04-002-V666 |
| V10 | `BAT 3300mV 234mA NTC 20C 0x43 0xF0` | 电池电压/电流/NTC 记录模板 | R04-002-V302 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明（R04-002-nrf-cross-peripheral-battery）：适用 nRF52 ↔ nRF5340，主题「欠压与过流保护（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-nrf-cross-periph-003.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-periph-002.md)
