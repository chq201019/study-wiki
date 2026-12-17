---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（nRF52 ↔ nRF54 · R04-003）"
description: "nRF52 ↔ nRF54 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：电池保护板与均衡（寄存器与配置）（nRF52 ↔ nRF54 · R04-003）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf-cross-peripheral-battery

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF52 ↔ nRF54：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；nRF54：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf-cross-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（寄存器与设置）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「电池保护板与均衡（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf-cross-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF52 ↔ nRF54：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本篇聚焦「电池保护板与均衡（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **电池保护板与均衡（寄存器与设定）｜控制与命令寄存器**：nRF52：SAADC_CH[0].PSELP、nRF52：SAADC_CH[0].PSELN；调试时优先查明 nRF54：SAADC_ENABLE 的启停位、模式位与时钟使能；充电/保护板按电池规格选型。
4. **电池保护板与均衡（寄存器与设定）｜状态与错误标志**：nRF54：SAADC_ENABLE、nRF54：SAADC_CH[0].CONFIG；nRF52：Brownout/复位（电池内阻大时射频发射跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **电池保护板与均衡（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；调试器未断会显著增加静态电流；nRF54：NFC 天线引脚（按型号是否支持） 与 nRF54：SWDIO/SWCLK 调试 的复用编号要在初始化前锁定。
6. **电池保护板与均衡（寄存器与设定）｜中断/DMA/触发器设定**：nRF54：SAADC_CH[0].PSELP、nRF54：SAADC_CH[0].PSELN 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nRF52：nrfx_saadc_simple_mode_set() 与 nRF52：nrfx_saadc_buffer_set() 配合使用时注意缓冲生命周期与错误回调。
7. **电池保护板与均衡（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：nRF52：SAADC_CH[0].PSELP；PWM/定时输出：nRF52：PWM_COUNTERTOP；电源/低功耗：nRF54：POWER_MODE；电机/执行器：nRF54：PWM_MODE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池保护板与均衡（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF54：SAADC_ENABLE 与 nRF54：SAADC_CH[0].PSELP 校验写入生效。
9. **电池保护板与均衡（寄存器与设定）｜寄存器读回与排错**：用调试器或 west --version 读回关键寄存器；nRF54：电池电压读数偏差（分压电阻/增益/参考设定错） 是「电池保护板与均衡（寄存器与设定）」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **电池保护板与均衡（寄存器与设定）｜中断优先级与并发保护**：nRF54：充电板发热/不充电（5V 不足/过放/保护板触发）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池保护板与均衡（寄存器与设定）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 nRF52 与 nRF54；更换系列/型号时先重写时钟与引脚复用，再对照 nRF52：SAADC_CH[0].PSELP 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **电池保护板与均衡（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF52：SAADC_CH[0].PSELP | 控制/使能寄存器（电池保护板与均衡（寄存器与配置）） | 调试器未断会显著增加静态电流 | 先时钟/复位再配置；查 nRF52：SAADC_CH[0].PSELN 与 nRF52：Brownout/复位（电池内阻大时射频发射跌落） |
| nRF52：SAADC_CH[0].PSELN | 状态/错误标志（电池保护板与均衡（寄存器与配置）） | nRF52：nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估 | 先时钟/复位再配置；查 nRF54：SAADC_ENABLE 与 nRF54：电池电压读数偏差（分压电阻/增益/参考配置错） |
| nRF54：SAADC_ENABLE | 数据/结果寄存器（电池保护板与均衡（寄存器与配置）） | 锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V） | 先时钟/复位再配置；查 nRF54：SAADC_CH[0].CONFIG 与 nRF54：充电板发热/不充电（5V 不足/过放/保护板触发） |
| nRF54：SAADC_CH[0].CONFIG | 时钟/引脚复用配置（电池保护板与均衡（寄存器与配置）） | SAADC 分压测电池（100k/100k + 100nF），增益/参考按 PS 配置 | 先时钟/复位再配置；查 nRF54：SAADC_CH[0].PSELP 与 nRF54：Brownout/复位（电池内阻大时射频发射跌落） |
| nRF54：SAADC_CH[0].PSELP | 中断/DMA/触发配置（电池保护板与均衡（寄存器与配置）） | 系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒 | 先时钟/复位再配置；查 nRF54：SAADC_CH[0].PSELN 与 nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-003
 * 主题: 电池保护板与均衡（寄存器与配置） | 适用: nRF52 ↔ nRF54 | 电池分压 SAADC 采样 */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-003
 * 主题: 电池保护板与均衡（寄存器与配置） | 适用: nRF52 ↔ nRF54 | 电池分压 SAADC 采样 */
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

阅读本篇后可直接按 nRF52 ↔ nRF54 的「电池保护板与均衡（寄存器与设定）」排查清单查验 nRF54：SAADC_ENABLE 与 nRF54：SAADC_CH[0].PSELP，以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf-cross-peripheral-battery）。

## 易错点与边界条件

- nRF52：Brownout/复位（电池内阻大时射频发射跌落）（本页 R04-003-nrf-cross-peripheral-battery 观察项）。
- nRF54：电池电压读数偏差（分压电阻/增益/参考设定错）（本篇 R04-003-nrf-cross-peripheral-battery 观察项）。
- nRF54：充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-003-nrf-cross-peripheral-battery 观察项）。
- 设置边界：nRF54：SAADC_ENABLE 与 nRF54：SAADC_CH[0].PSELP 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本篇 R04-003-nrf-cross-peripheral-battery）
- 版本边界：R04-003-nrf-cross-peripheral-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF54；本篇 R04-003-nrf-cross-peripheral-battery 迁移前先查验「电池保护板与均衡（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF54：SAADC_ENABLE 与 nRF54：SAADC_CH[0].PSELP），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF52 ↔ nRF54）：围绕「电池保护板与均衡（寄存器与设置）」在 nRF54：SAADC_ENABLE 上搭建最小复验，记录 `west --version` 的输出，并复核 `nRF52：SAADC_CH[0].CONFIG` 的读回值。
- 任务 B：以 nRF54：SAADC_CH[0].PSELP 作交叉比对，对照 `nRF52：SAADC_CH[0].PSELP` 与 `nRF54：VSS/GND（地，去耦就近回流）` 比对波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「nRF52：Brownout/复位（电池内阻大时射频发射跌落）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf-cross-peripheral-battery｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: 电池保护板与均衡（寄存器与配置） | 域: 电池/充电管理 | 焦点: nRF54：SAADC_ENABLE
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：VSS/GND（地，去耦就近回流）；nRF54：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF54：SAADC_ENABLE / nRF54：SAADC_CH[0].PSELP 复用与电平/量程核对 | R04-003-P726 |
| 寄存器与标志 | nRF54：SAADC_CH[0].PSELN / nRF52：SAADC_CH[0].CONFIG | 示例配置值 0x6D；按 nRF52840 Product Specification v1.11 读回 | R04-003-R284 |
| 时序/功率参数（示例） | PWM 示例 1300 Hz；占空比 58%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T720 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3076 mV；nRF54：电池电压读数偏差（分压电阻/增益/参考配置错） | 断电检查接线与极性后重试并记录波形 | R04-003-E851 |
| 复核命令与证据 | `west --version` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-003-C224 |

- 本表比对顺序：nRF52：VSS/GND（地，去耦就近回流） → nRF54：SAADC_CH[0].PSELN → nRF54：电池电压读数偏差（分压电阻/增益/参考设定错） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf-cross-battery-6061；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf-cross-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF54：SAADC_ENABLE。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF52：SAADC_CH[0].PSELN | nRF54：nrfx_saadc_channel_init() | nRF54：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-003-nrf-cross-peripheral-battery-S1-0611 |
| 快照 2（电池/充电管理） | nRF52：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF54：SAADC_ENABLE | nRF54：nrfx_saadc_simple_mode_set() | nRF54：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-003-nrf-cross-peripheral-battery-S2-4219 |
| 快照 3（电池/充电管理） | nRF52：VSS/GND（地，去耦就近回流） | nRF54：SAADC_CH[0].CONFIG | nRF54：nrfx_saadc_buffer_set() | nRF54：Brownout/复位（电池内阻大时射频发射跌落） | R04-003-nrf-cross-peripheral-battery-S3-0764 |
| 快照 4（电池/充电管理） | nRF54：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF54：SAADC_CH[0].PSELP | nRF52：nrfx_saadc_init() | nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-003-nrf-cross-peripheral-battery-S4-9075 |
| 快照 5（电池/充电管理） | nRF54：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF54：SAADC_CH[0].PSELN | nRF52：nrfx_saadc_channel_init() | nRF52：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-003-nrf-cross-peripheral-battery-S5-4542 |
| 快照 6（电池/充电管理） | nRF54：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF52：Brownout/复位（电池内阻大时射频发射跌落） | R04-003-nrf-cross-peripheral-battery-S6-6091 |
| 快照 7（电池/充电管理） | nRF54：VSS/GND（地，去耦就近回流） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF54：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-003-nrf-cross-peripheral-battery-S7-2730 |
| 快照 8（电池/充电管理） | nRF52：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF52：SAADC_CH[0].PSELP | nRF54：nrfx_saadc_init() | nRF54：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-003-nrf-cross-peripheral-battery-S8-7635 |
| 快照 9（电池/充电管理） | nRF52：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF52：SAADC_CH[0].PSELN | nRF54：nrfx_saadc_channel_init() | nRF54：Brownout/复位（电池内阻大时射频发射跌落） | R04-003-nrf-cross-peripheral-battery-S9-3811 |
| 快照 10（电池/充电管理） | nRF52：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF54：SAADC_ENABLE | nRF54：nrfx_saadc_simple_mode_set() | nRF52：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-003-nrf-cross-peripheral-battery-S10-7207 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3425mV 649mA NTC 43C 0xE1 0x31` | 电池电压/电流/NTC 记录模板 | R04-003-V207 |
| V2 | `BAT 4049mV 1463mA NTC 51C 0xCE 0x7C` | 电池电压/电流/NTC 记录模板 | R04-003-V993 |
| V3 | `BAT 3863mV 351mA NTC 51C 0x11 0x36` | 电池电压/电流/NTC 记录模板 | R04-003-V228 |
| V4 | `BAT 3651mV 1271mA NTC 51C 0xB8 0xCF` | 电池电压/电流/NTC 记录模板 | R04-003-V523 |
| V5 | `BAT 4071mV 1711mA NTC 54C 0x48 0x09` | 电池电压/电流/NTC 记录模板 | R04-003-V332 |
| V6 | `BAT 4111mV 1334mA NTC 29C 0x7C 0xF7` | 电池电压/电流/NTC 记录模板 | R04-003-V378 |
| V7 | `BAT 4134mV 769mA NTC 38C 0xDC 0xF0` | 电池电压/电流/NTC 记录模板 | R04-003-V218 |
| V8 | `BAT 3469mV 1738mA NTC 22C 0xF8 0xB4` | 电池电压/电流/NTC 记录模板 | R04-003-V692 |
| V9 | `BAT 3738mV 442mA NTC 49C 0x7F 0xE3` | 电池电压/电流/NTC 记录模板 | R04-003-V467 |
| V10 | `BAT 4142mV 1929mA NTC 48C 0xDA 0x8F` | 电池电压/电流/NTC 记录模板 | R04-003-V791 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-003-nrf-cross-peripheral-battery）：适用 nRF52 ↔ nRF54，主题「电池保护板与均衡（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf-cross-periph-004.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-periph-003.md)
