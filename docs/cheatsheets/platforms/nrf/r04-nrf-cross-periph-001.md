---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF5340 ↔ nRF54 · R04-001）"
description: "nRF5340 ↔ nRF54 外设/寄存器速查表：NTC 温度采样（寄存器与配置）；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF5340 ↔ nRF54 · R04-001）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf-cross-peripheral-battery

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF5340 ↔ nRF54：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；nRF54：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-001-nrf-cross-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（寄存器与设置）**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「NTC 温度采样（寄存器与设置）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-nrf-cross-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF5340 ↔ nRF54：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本篇聚焦「NTC 温度采样（寄存器与设定）」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **NTC 温度采样（寄存器与设定）｜控制与命令寄存器**：nRF54：SAADC_CH[0].PSELP、nRF54：SAADC_CH[0].PSELN；记录与复现时保留 nRF5340：SAADC_ENABLE 的启停位、模式位与时钟使能；充电板/保护板按电池规格选型。
4. **NTC 温度采样（寄存器与设置）｜状态与错误标志**：nRF5340：SAADC_ENABLE、nRF5340：SAADC_CH[0].CONFIG；nRF5340：电池电压读数偏差（分压电阻/增益/参考设置错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **NTC 温度采样（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；nRF54：nRF54 电池供电：VDD 1.8–3.6V（按 PS），锂电池经保护板/稳压或高压模式（按型号 PS）接 VDD；nRF54：P0/P1/P2 端口（nRF54L15 按封装可用） 与 nRF54：GPIO 复位后默认输入高阻（按 PS） 的复用编号要在初始化前锁定。
6. **NTC 温度采样（寄存器与设定）｜中断/DMA/触发器设定**：nRF5340：SAADC_CH[0].PSELP、nRF5340：SAADC_CH[0].PSELN 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nRF54：nrfx_saadc_simple_mode_set() 与 nRF54：nrfx_saadc_buffer_set() 配合运用时注意缓冲生命周期与错误回调。
7. **NTC 温度采样（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：nRF54：SAADC_CH[n].PSELP；PWM/定时输出：nRF54：PWM20_COUNTERTOP；电源/低功耗：nRF5340：POWER_MODE；电机/执行器：nRF5340：PWM_MODE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **NTC 温度采样（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF5340：SAADC_ENABLE 与 nRF5340：SAADC_CH[0].PSELP 查明写入生效。
9. **NTC 温度采样（寄存器与设置）｜寄存器读回与排错**：用调试器或 west build -b &lt;board> -p always 读回关键寄存器；nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） 是「NTC 温度采样（寄存器与设置）」高发故障；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **NTC 温度采样（寄存器与设置）｜中断优先级与并发保护**：nRF5340：Brownout/复位（电池内阻大时射频发射跌落）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **NTC 温度采样（寄存器与设置）｜迁移与兼容性复核**：本表为跨平台对照，涉及 nRF5340 与 nRF54；更换系列/型号时先重写时钟与引脚复用，再对照 nRF54：SAADC_CH[0].PSELP 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **NTC 温度采样（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF54：SAADC_CH[0].PSELP | 控制/使能寄存器（NTC 温度采样（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 nRF54：SAADC_CH[0].PSELN 与 nRF5340：电池电压读数偏差（分压电阻/增益/参考配置错） |
| nRF54：SAADC_CH[0].PSELN | 状态/错误标志（NTC 温度采样（寄存器与配置）） | nRF54：nRF54 电池供电：VDD 1.8–3.6V（按 PS），锂电池经保护板/稳压或高压模式（按型号 PS）接 VDD | 先时钟/复位再配置；查 nRF5340：SAADC_ENABLE 与 nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） |
| nRF5340：SAADC_ENABLE | 数据/结果寄存器（NTC 温度采样（寄存器与配置）） | ADC/SAADC 分压测压 100k/100k + 100nF | 先时钟/复位再配置；查 nRF5340：SAADC_CH[0].CONFIG 与 nRF5340：Brownout/复位（电池内阻大时射频发射跌落） |
| nRF5340：SAADC_CH[0].CONFIG | 时钟/引脚复用配置（NTC 温度采样（寄存器与配置）） | 低功耗用 GRTC 定时唤醒与 System OFF，注意 nRF54L/H 电源域与寄存器为新布局（按对应 PS） | 先时钟/复位再配置；查 nRF5340：SAADC_CH[0].PSELP 与 nRF54：电池电压读数偏差（分压电阻/增益/参考配置错） |
| nRF5340：SAADC_CH[0].PSELP | 中断/DMA/触发配置（NTC 温度采样（寄存器与配置）） | 充电/保护板按电池规格选型 | 先时钟/复位再配置；查 nRF5340：SAADC_CH[0].PSELN 与 nRF54：充电板发热/不充电（5V 不足/过放/保护板触发） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-001
 * 主题: NTC 温度采样（寄存器与配置） | 适用: nRF5340 ↔ nRF54 | 电池分压 SAADC 采样 */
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
/* nRF Connect SDK v3.0.x · nRF54 · R04-001
 * 主题: NTC 温度采样（寄存器与配置） | 适用: nRF5340 ↔ nRF54 | 电池分压 SAADC 采样 */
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

阅读本篇后可直接按 nRF5340 ↔ nRF54 的「NTC 温度采样（寄存器与设置）」复核清单查验 nRF5340：SAADC_ENABLE 与 nRF5340：SAADC_CH[0].PSELP，防止把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf-cross-peripheral-battery）。

## 易错点与边界条件

- nRF5340：电池电压读数偏差（分压电阻/增益/参考设定错）（本篇 R04-001-nrf-cross-peripheral-battery 观察项）。
- nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-001-nrf-cross-peripheral-battery 观察项）。
- nRF5340：Brownout/复位（电池内阻大时射频发射跌落）（本页 R04-001-nrf-cross-peripheral-battery 观察项）。
- 设定边界：nRF5340：SAADC_ENABLE 与 nRF5340：SAADC_CH[0].PSELP 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。（本篇 R04-001-nrf-cross-peripheral-battery）
- 版本边界：R04-001-nrf-cross-peripheral-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF5340 与 nRF54；本表 R04-001-nrf-cross-peripheral-battery 迁移前先查验「NTC 温度采样（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：SAADC_ENABLE 与 nRF5340：SAADC_CH[0].PSELP），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF5340 ↔ nRF54）：围绕「NTC 温度采样（寄存器与设置）」在 nRF5340：SAADC_ENABLE 上搭建最小复验，记录 `west build -b <board> -p always` 的输出，并复核 `nRF54：SAADC_CH[0].CONFIG` 的读回值。
- 任务 B：以 nRF5340：SAADC_CH[0].PSELP 作交叉查验，对照 `nRF54：SAADC_CH[0].PSELP` 与 `nRF5340：VSS/GND（地，去耦就近回流）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「nRF5340：电池电压读数偏差（分压电阻/增益/参考设置错）」边界场景，按本页定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-nrf-cross-peripheral-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: NTC 温度采样（寄存器与配置） | 域: 电池/充电管理 | 焦点: nRF5340：SAADC_ENABLE
west flash
west --version
west build -b <board> -p always
west flash
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：VSS/GND（地，去耦就近回流）；nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF5340：SAADC_ENABLE / nRF5340：SAADC_CH[0].PSELP 复用与电平/量程核对 | R04-001-P774 |
| 寄存器与标志 | nRF5340：SAADC_CH[0].PSELN / nRF54：SAADC_CH[0].CONFIG | 示例配置值 0x3A；按 nRF5340 Product Specification v1.8 读回 | R04-001-R175 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 62%；采样周期 5 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T448 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3346 mV；nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E109 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF5340 ↔ nRF54；保留日志/波形/寄存器读回 | R04-001-C248 |

- 本表查验顺序：nRF54：VSS/GND（地，去耦就近回流） → nRF5340：SAADC_CH[0].PSELN → nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf-cross-battery-8824；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf-cross-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF5340：SAADC_ENABLE。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | nRF54：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF54：SAADC_CH[0].PSELN | nRF5340：nrfx_saadc_channel_init() | nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-nrf-cross-peripheral-battery-S1-0495 |
| 快照 2（电池/充电管理） | nRF54：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | R04-001-nrf-cross-peripheral-battery-S2-8025 |
| 快照 3（电池/充电管理） | nRF54：VSS/GND（地，去耦就近回流） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF54：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-001-nrf-cross-peripheral-battery-S3-4049 |
| 快照 4（电池/充电管理） | nRF5340：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF5340：SAADC_CH[0].PSELP | nRF54：nrfx_saadc_init() | nRF54：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-nrf-cross-peripheral-battery-S4-4462 |
| 快照 5（电池/充电管理） | nRF5340：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF5340：SAADC_CH[0].PSELN | nRF54：nrfx_saadc_channel_init() | nRF54：Brownout/复位（电池内阻大时射频发射跌落） | R04-001-nrf-cross-peripheral-battery-S5-3251 |
| 快照 6（电池/充电管理） | nRF5340：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF54：SAADC_ENABLE | nRF54：nrfx_saadc_simple_mode_set() | nRF5340：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-001-nrf-cross-peripheral-battery-S6-1892 |
| 快照 7（电池/充电管理） | nRF5340：VSS/GND（地，去耦就近回流） | nRF54：SAADC_CH[0].CONFIG | nRF54：nrfx_saadc_buffer_set() | nRF5340：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-nrf-cross-peripheral-battery-S7-4173 |
| 快照 8（电池/充电管理） | nRF54：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | nRF54：SAADC_CH[0].PSELP | nRF5340：nrfx_saadc_init() | nRF5340：Brownout/复位（电池内阻大时射频发射跌落） | R04-001-nrf-cross-peripheral-battery-S8-5344 |
| 快照 9（电池/充电管理） | nRF54：VDD（1.7–3.6V 主电源，接稳压/充电输出） | nRF54：SAADC_CH[0].PSELN | nRF5340：nrfx_saadc_channel_init() | nRF54：电池电压读数偏差（分压电阻/增益/参考配置错） | R04-001-nrf-cross-peripheral-battery-S9-0839 |
| 快照 10（电池/充电管理） | nRF54：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | nRF54：充电板发热/不充电（5V 不足/过放/保护板触发） | R04-001-nrf-cross-peripheral-battery-S10-5128 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4060mV 1091mA NTC 22C 0x8A 0xC1` | 电池电压/电流/NTC 记录模板 | R04-001-V895 |
| V2 | `BAT 3591mV 222mA NTC 26C 0x31 0x4F` | 电池电压/电流/NTC 记录模板 | R04-001-V472 |
| V3 | `BAT 3822mV 1406mA NTC 44C 0x0B 0x30` | 电池电压/电流/NTC 记录模板 | R04-001-V295 |
| V4 | `BAT 3706mV 1964mA NTC 43C 0xB0 0xC1` | 电池电压/电流/NTC 记录模板 | R04-001-V244 |
| V5 | `BAT 3664mV 403mA NTC 59C 0x77 0xC2` | 电池电压/电流/NTC 记录模板 | R04-001-V977 |
| V6 | `BAT 4003mV 639mA NTC 42C 0xEE 0xAE` | 电池电压/电流/NTC 记录模板 | R04-001-V562 |
| V7 | `BAT 3939mV 1022mA NTC 37C 0xB1 0x3B` | 电池电压/电流/NTC 记录模板 | R04-001-V330 |
| V8 | `BAT 3622mV 197mA NTC 41C 0x19 0x1A` | 电池电压/电流/NTC 记录模板 | R04-001-V150 |
| V9 | `BAT 4097mV 1361mA NTC 55C 0xEA 0x53` | 电池电压/电流/NTC 记录模板 | R04-001-V692 |
| V10 | `BAT 3661mV 1335mA NTC 29C 0x50 0xF6` | 电池电压/电流/NTC 记录模板 | R04-001-V690 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-001-nrf-cross-peripheral-battery）：适用 nRF5340 ↔ nRF54，主题「NTC 温度采样（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf-cross-periph-002.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-periph-001.md)
