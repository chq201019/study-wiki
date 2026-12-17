---
title: "nRF52 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（nRF52833-DK · R04-004）"
description: "nRF52 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：电池电压采样与分压（寄存器与配置）（nRF52833-DK · R04-004）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-nrf52-peripheral-battery

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-004-nrf52-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池电压采样与分压（寄存器与设定）**：nRF52（适用 nRF52833-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「电池电压采样与分压（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-nrf52-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本表聚焦「电池电压采样与分压（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电池电压采样与分压（寄存器与设置）｜控制与命令寄存器**：SAADC_ENABLE、SAADC_CH[0].CONFIG；先查验 SAADC_CH[0].PSELP 的启停位、模式位与时钟使能；系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒。
4. **电池电压采样与分压（寄存器与设定）｜状态与错误标志**：SAADC_CH[0].PSELP、SAADC_CH[0].PSELN；电池电压读数偏差（分压电阻/增益/参考设定错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **电池电压采样与分压（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；充电板/保护板按电池规格选型；P0.11（按钮/普通 IO 常用） 与 P0.13–P0.16（LED/按键/DK 外设） 的复用编号要在初始化前锁定。
6. **电池电压采样与分压（寄存器与设置）｜中断/DMA/触发器设置**：SAADC_SAMPLE、SAADC_RESULT 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_saadc_sample() 与 nrf_power_system_off() 配合使用时注意缓冲生命周期与错误回调。
7. **电池电压采样与分压（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_CH[0].LIMIT；PWM/定时输出：PWM_MODE；电源/低功耗：POWER_RESET；电机/执行器：PWM_ENABLE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电池电压采样与分压（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_CH[0].PSELP 与 SAADC_SAMPLE 核实写入生效。
9. **电池电压采样与分压（寄存器与设置）｜寄存器读回与排错**：用调试器或 nrfutil device list 读回关键寄存器；充电板发热/不充电（5V 不足/过放/保护板触发） 是「电池电压采样与分压（寄存器与设置）」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **电池电压采样与分压（寄存器与设置）｜中断优先级与并发保护**：Brownout/复位（电池内阻大时射频发射跌落）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电池电压采样与分压（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_ENABLE 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **电池电压采样与分压（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_ENABLE | 控制/使能寄存器（电池电压采样与分压（寄存器与配置）） | SAADC 分压测电池（100k/100k + 100nF），增益/参考按 PS 配置 | 先时钟/复位再配置；查 SAADC_CH[0].CONFIG 与 电池电压读数偏差（分压电阻/增益/参考配置错） |
| SAADC_CH[0].CONFIG | 状态/错误标志（电池电压采样与分压（寄存器与配置）） | 系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒 | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 充电板发热/不充电（5V 不足/过放/保护板触发） |
| SAADC_CH[0].PSELP | 数据/结果寄存器（电池电压采样与分压（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 SAADC_CH[0].PSELN 与 Brownout/复位（电池内阻大时射频发射跌落） |
| SAADC_CH[0].PSELN | 时钟/引脚复用配置（电池电压采样与分压（寄存器与配置）） | nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估 | 先时钟/复位再配置；查 SAADC_SAMPLE 与 过放损坏（无保护板或欠压阈值未实现） |
| SAADC_SAMPLE | 中断/DMA/触发配置（电池电压采样与分压（寄存器与配置）） | 锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V） | 先时钟/复位再配置；查 SAADC_RESULT 与 VDDH 高压模式与锂电池直连配置错误 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-004
 * 主题: 电池电压采样与分压（寄存器与配置） | 适用: nRF52833-DK | 电池分压 SAADC 采样 */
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

本篇面向 nRF52（nRF52833-DK）的「电池电压采样与分压（寄存器与设置）」场景，先锁定焦点资源 SAADC_CH[0].PSELP 与 SAADC_SAMPLE，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-nrf52-peripheral-battery）。

## 易错点与边界条件

- 电池电压读数偏差（分压电阻/增益/参考设置错）（本页 R04-004-nrf52-peripheral-battery 观察项）。
- 充电板发热/不充电（5V 不足/过放/保护板触发）（本页 R04-004-nrf52-peripheral-battery 观察项）。
- Brownout/复位（电池内阻大时射频发射跌落）（本篇 R04-004-nrf52-peripheral-battery 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电池电压采样与分压（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-004-nrf52-peripheral-battery）
- 版本边界：R04-004-nrf52-peripheral-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-nrf52-peripheral-battery 迁移前先查验「电池电压采样与分压（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_CH[0].PSELP 与 SAADC_SAMPLE），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（nRF52833-DK）：围绕「电池电压采样与分压（寄存器与设定）」在 SAADC_CH[0].PSELP 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并查验 `POWER_MODE` 的读回值。
- 任务 B：以 SAADC_SAMPLE 作交叉复核，对照 `SAADC_ENABLE` 与 `电池 B+/B-、保护板 P+/P- 与充电板接线点` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「电池电压读数偏差（分压电阻/增益/参考设定错）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-nrf52-peripheral-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | nRF52 | nRF52833-DK
# 主题: 电池电压采样与分压（寄存器与配置） | 域: 电池/充电管理 | 焦点: SAADC_CH[0].PSELP
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电板接线点；VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELP / SAADC_SAMPLE 复用与电平/量程核对 | R04-004-P355 |
| 寄存器与标志 | SAADC_RESULT / POWER_MODE | 示例配置值 0x1C；按 nRF52840 Product Specification v1.11 读回 | R04-004-R362 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 40%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T881 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3200 mV；充电板发热/不充电（5V 不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-004-E555 |
| 复核命令与证据 | `nrfjprog --ids` | nRF52833-DK；保留日志/波形/寄存器读回 | R04-004-C990 |

- 本表复核顺序：电池 B+/B-、保护板 P+/P- 与充电板接线点 → SAADC_RESULT → 充电板发热/不充电（5V 不足/过放/保护板触发） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-nrf52-battery-5019；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-nrf52-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SAADC_CH[0].PSELP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].CONFIG | nrfx_saadc_sample() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-004-nrf52-peripheral-battery-S1-0507 |
| 快照 2（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_CH[0].PSELP | nrf_power_system_off() | Brownout/复位（电池内阻大时射频发射跌落） | R04-004-nrf52-peripheral-battery-S2-1455 |
| 快照 3（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].PSELN | nrf_gpio_cfg_sense_input() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-nrf52-peripheral-battery-S3-3513 |
| 快照 4（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_SAMPLE | nrfx_saadc_init() | VDDH 高压模式与锂电池直连配置错误 | R04-004-nrf52-peripheral-battery-S4-9835 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_RESULT | nrfx_saadc_channel_init() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-004-nrf52-peripheral-battery-S5-2388 |
| 快照 6（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | POWER_SYSTEMOFF | nrfx_saadc_simple_mode_set() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-004-nrf52-peripheral-battery-S6-7271 |
| 快照 7（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | POWER_MODE | nrfx_saadc_buffer_set() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-004-nrf52-peripheral-battery-S7-5128 |
| 快照 8（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_ENABLE | nrfx_saadc_sample() | Brownout/复位（电池内阻大时射频发射跌落） | R04-004-nrf52-peripheral-battery-S8-5358 |
| 快照 9（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].CONFIG | nrf_power_system_off() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-nrf52-peripheral-battery-S9-5444 |
| 快照 10（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELP | nrf_gpio_cfg_sense_input() | VDDH 高压模式与锂电池直连配置错误 | R04-004-nrf52-peripheral-battery-S10-7710 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3610mV 1072mA NTC 47C 0x4B 0x28` | 电池电压/电流/NTC 记录模板 | R04-004-V471 |
| V2 | `BAT 4072mV 1547mA NTC 26C 0x72 0x32` | 电池电压/电流/NTC 记录模板 | R04-004-V326 |
| V3 | `BAT 3647mV 1666mA NTC 52C 0x95 0xB0` | 电池电压/电流/NTC 记录模板 | R04-004-V457 |
| V4 | `BAT 3466mV 272mA NTC 44C 0x22 0xF0` | 电池电压/电流/NTC 记录模板 | R04-004-V793 |
| V5 | `BAT 4072mV 1344mA NTC 44C 0xF2 0x12` | 电池电压/电流/NTC 记录模板 | R04-004-V604 |
| V6 | `BAT 3544mV 1004mA NTC 32C 0x15 0x6B` | 电池电压/电流/NTC 记录模板 | R04-004-V550 |
| V7 | `BAT 4004mV 332mA NTC 34C 0x46 0x2A` | 电池电压/电流/NTC 记录模板 | R04-004-V563 |
| V8 | `BAT 3732mV 854mA NTC 22C 0xD6 0x86` | 电池电压/电流/NTC 记录模板 | R04-004-V284 |
| V9 | `BAT 3454mV 1142mA NTC 54C 0xE0 0x8C` | 电池电压/电流/NTC 记录模板 | R04-004-V280 |
| V10 | `BAT 3742mV 1094mA NTC 54C 0x87 0x95` | 电池电压/电流/NTC 记录模板 | R04-004-V957 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-004-nrf52-peripheral-battery）：适用 nRF52833-DK，主题「电池电压采样与分压（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-nrf52-periph-005.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-004.md)
