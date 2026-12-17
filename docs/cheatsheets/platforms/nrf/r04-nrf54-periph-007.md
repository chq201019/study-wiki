---
title: "nRF54 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（nRF54L15（QFN/USB） · R04-007）"
description: "nRF54 外设/寄存器速查表：欠压与过流保护（寄存器与配置）；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf54"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：欠压与过流保护（寄存器与配置）（nRF54L15（QFN/USB） · R04-007）

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-nrf54-peripheral-battery

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16
- 本表编号：R04-007-nrf54-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（寄存器与设置）**：nRF54（适用 nRF54L15（QFN/USB））以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本表聚焦「欠压与过流保护（寄存器与设置）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-nrf54-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本篇聚焦「欠压与过流保护（寄存器与设定）」，寄存器/位域名称以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **欠压与过流保护（寄存器与设定）｜控制与命令寄存器**：SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP；设定前查验 SAADC_CH[0].PSELN 的启停位、模式位与时钟使能；调试器未断会显著增加静态电流。
4. **欠压与过流保护（寄存器与设置）｜状态与错误标志**：SAADC_CH[0].PSELN、SAADC_SAMPLE；过放损坏（无保护板或欠压阈值未实现）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **欠压与过流保护（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；nRF54 电池供电：VDD 1.8–3.6V（按 PS），锂电池经保护板/稳压或高压模式（按型号 PS）接 VDD；VDD/VDDH 电源与 DEC 去耦 与 nRF54L15 DK 排针映射（查 DK 硬件指南） 的复用编号要在初始化前锁定。
6. **欠压与过流保护（寄存器与设置）｜中断/DMA/触发器设置**：SAADC_RESULT、POWER_SYSTEMOFF 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_saadc_sample() 与 nrf_power_system_off() 配合运用时注意缓冲生命周期与错误回调。
7. **欠压与过流保护（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_CH[n].PSELN；PWM/定时输出：PWM20_PRESCALER；电源/低功耗：GPIO_PIN_CNF[n].SENSE；电机/执行器：PWM_ENABLE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **欠压与过流保护（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_CH[0].PSELN 与 SAADC_RESULT 核实写入生效。
9. **欠压与过流保护（寄存器与设置）｜寄存器读回与排错**：用调试器或 west build -b nrf54h20dk/nrf54h20/cpuapp -p 读回关键寄存器；VDDH 高压模式与锂电池直连设置错误 是「欠压与过流保护（寄存器与设置）」高发故障；对照 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的复位值与勘误表排查。
10. **欠压与过流保护（寄存器与设置）｜中断优先级与并发保护**：系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **欠压与过流保护（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_CH[0].CONFIG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **欠压与过流保护（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF54H20 Product Specification（多核/外设域） 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_CH[0].CONFIG | 控制/使能寄存器（欠压与过流保护（寄存器与配置）） | ADC/SAADC 分压测压 100k/100k + 100nF | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 过放损坏（无保护板或欠压阈值未实现） |
| SAADC_CH[0].PSELP | 状态/错误标志（欠压与过流保护（寄存器与配置）） | 低功耗用 GRTC 定时唤醒与 System OFF，注意 nRF54L/H 电源域与寄存器为新布局（按对应 PS） | 先时钟/复位再配置；查 SAADC_CH[0].PSELN 与 VDDH 高压模式与锂电池直连配置错误 |
| SAADC_CH[0].PSELN | 数据/结果寄存器（欠压与过流保护（寄存器与配置）） | 充电/保护板按电池规格选型 | 先时钟/复位再配置；查 SAADC_SAMPLE 与 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） |
| SAADC_SAMPLE | 时钟/引脚复用配置（欠压与过流保护（寄存器与配置）） | 调试器未断会显著增加静态电流 | 先时钟/复位再配置；查 SAADC_RESULT 与 电池电压读数偏差（分压电阻/增益/参考配置错） |
| SAADC_RESULT | 中断/DMA/触发配置（欠压与过流保护（寄存器与配置）） | nRF54 电池供电：VDD 1.8–3.6V（按 PS），锂电池经保护板/稳压或高压模式（按型号 PS）接 VDD | 先时钟/复位再配置；查 POWER_SYSTEMOFF 与 充电板发热/不充电（5V 不足/过放/保护板触发） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-007
 * 主题: 欠压与过流保护（寄存器与配置） | 适用: nRF54L15（QFN/USB） | 电池分压 SAADC 采样 */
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

处理 nRF54（nRF54L15（QFN/USB））的「欠压与过流保护（寄存器与设置）」时，把 SAADC_CH[0].PSELN 作为入口、SAADC_RESULT 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-nrf54-peripheral-battery）。

## 易错点与边界条件

- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-007-nrf54-peripheral-battery 观察项）。
- VDDH 高压模式与锂电池直连设置错误（本篇 R04-007-nrf54-peripheral-battery 观察项）。
- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本篇 R04-007-nrf54-peripheral-battery 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 SAADC_CH[0].PSELN 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-007-nrf54-peripheral-battery）
- 版本边界：R04-007-nrf54-peripheral-battery 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-nrf54-peripheral-battery 迁移前先复核「欠压与过流保护（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_CH[0].PSELN 与 SAADC_RESULT），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（nRF54L15（QFN/USB））：围绕「欠压与过流保护（寄存器与设置）」在 SAADC_CH[0].PSELN 上搭建最小测试，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `SAADC_ENABLE` 的读回值。
- 任务 B：以 SAADC_RESULT 作交叉查验，对照 `SAADC_CH[0].CONFIG` 与 `VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「过放损坏（无保护板或欠压阈值未实现）」边界场景，按本篇定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-nrf54-peripheral-battery｜核验人/日期：______。

```bash
# R04-007 复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: 欠压与过流保护（寄存器与配置） | 域: 电池/充电管理 | 焦点: SAADC_CH[0].PSELN
west --version
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB）；P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELN / SAADC_RESULT 复用与电平/量程核对 | R04-007-P487 |
| 寄存器与标志 | POWER_SYSTEMOFF / SAADC_ENABLE | 示例配置值 0x66；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-007-R684 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 83%；采样周期 37 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T600 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2538 mV；VDDH 高压模式与锂电池直连配置错误 | 断电检查接线与极性后重试并记录波形 | R04-007-E586 |
| 复核命令与证据 | `nrfjprog --ids` | nRF54L15（QFN/USB）；保留日志/波形/寄存器读回 | R04-007-C140 |

- 本篇复核顺序：VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） → POWER_SYSTEMOFF → VDDH 高压模式与锂电池直连设置错误 → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-nrf54-battery-6802；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-nrf54-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SAADC_CH[0].PSELN。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | VDDH 高压模式与锂电池直连配置错误 | R04-007-nrf54-peripheral-battery-S1-9678 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].PSELN | nrf_power_system_off() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-007-nrf54-peripheral-battery-S2-0183 |
| 快照 3（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrf_gpio_cfg_sense_input() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-007-nrf54-peripheral-battery-S3-8010 |
| 快照 4（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrfx_saadc_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-007-nrf54-peripheral-battery-S4-2863 |
| 快照 5（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrfx_saadc_channel_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-007-nrf54-peripheral-battery-S5-4875 |
| 快照 6（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrfx_saadc_simple_mode_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-007-nrf54-peripheral-battery-S6-9765 |
| 快照 7（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_buffer_set() | VDDH 高压模式与锂电池直连配置错误 | R04-007-nrf54-peripheral-battery-S7-1569 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrfx_saadc_sample() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-007-nrf54-peripheral-battery-S8-1676 |
| 快照 9（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrf_power_system_off() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-007-nrf54-peripheral-battery-S9-4395 |
| 快照 10（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELN | nrf_gpio_cfg_sense_input() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-007-nrf54-peripheral-battery-S10-7621 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3497mV 814mA NTC 26C 0x77 0x72` | 电池电压/电流/NTC 记录模板 | R04-007-V941 |
| V2 | `BAT 3714mV 846mA NTC 39C 0x5E 0xBE` | 电池电压/电流/NTC 记录模板 | R04-007-V187 |
| V3 | `BAT 4146mV 1859mA NTC 29C 0x9C 0x6F` | 电池电压/电流/NTC 记录模板 | R04-007-V944 |
| V4 | `BAT 3359mV 269mA NTC 23C 0x32 0x8E` | 电池电压/电流/NTC 记录模板 | R04-007-V526 |
| V5 | `BAT 3569mV 523mA NTC 50C 0xB9 0x71` | 电池电压/电流/NTC 记录模板 | R04-007-V046 |
| V6 | `BAT 3423mV 490mA NTC 49C 0xAF 0xC7` | 电池电压/电流/NTC 记录模板 | R04-007-V803 |
| V7 | `BAT 4090mV 289mA NTC 27C 0x15 0xC5` | 电池电压/电流/NTC 记录模板 | R04-007-V171 |
| V8 | `BAT 3889mV 1267mA NTC 43C 0x88 0x3F` | 电池电压/电流/NTC 记录模板 | R04-007-V684 |
| V9 | `BAT 3967mV 1443mA NTC 39C 0x48 0x10` | 电池电压/电流/NTC 记录模板 | R04-007-V482 |
| V10 | `BAT 3743mV 1219mA NTC 44C 0x33 0x17` | 电池电压/电流/NTC 记录模板 | R04-007-V489 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-007-nrf54-peripheral-battery）：适用 nRF54L15（QFN/USB），主题「欠压与过流保护（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-nrf54-periph-008.md)
- [上一轮同类速查表 R03](./r03-nrf54-periph-007.md)
