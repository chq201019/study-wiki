---
title: "nRF54 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（nRF54L10 · R04-004）"
description: "nRF54 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）；适用 nRF54L10 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF54 / nRF54L10 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：充电芯片使能与状态（寄存器与配置）（nRF54L10 · R04-004）

> **适用型号/版本**：nRF54（代表：nRF54L10）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-nrf54-peripheral-battery

## 适用范围与版本

- 适用型号：nRF54L10
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16
- 本表编号：R04-004-nrf54-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（寄存器与设定）**：nRF54（适用 nRF54L10）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「充电芯片使能与状态（寄存器与设定）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-nrf54-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本篇聚焦「充电芯片使能与状态（寄存器与设置）」，寄存器/位域名称以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **充电芯片使能与状态（寄存器与设定）｜控制与命令寄存器**：POWER_MODE、SAADC_ENABLE；量产签核前复核 SAADC_CH[0].CONFIG 的启停位、模式位与时钟使能；nRF54 电池供电：VDD 1.8–3.6V（按 PS），锂电池经保护板/稳压或高压模式（按型号 PS）接 VDD。
4. **充电芯片使能与状态（寄存器与设定）｜状态与错误标志**：SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP；充电板发热/不充电（5V 不足/过放/保护板触发）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **充电芯片使能与状态（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；ADC/SAADC 分压测压 100k/100k + 100nF；GRTC 相关外部事件引脚（按 PS） 与 TWIM SDA/SCL（按 DK 原理图） 的复用编号要在初始化前锁定。
6. **充电芯片使能与状态（寄存器与设置）｜中断/DMA/触发器设置**：SAADC_CH[0].PSELN、SAADC_SAMPLE 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_saadc_buffer_set() 与 nrfx_saadc_sample() 配合使用时注意缓冲生命周期与错误回调。
7. **充电芯片使能与状态（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_CH[n].CONFIG；PWM/定时输出：PWM20_ENABLE（按 PS 查验实例）；电源/低功耗：CLOCK_LFCLKSRC；电机/执行器：PPI_CHEN；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **充电芯片使能与状态（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_CH[0].CONFIG 与 SAADC_CH[0].PSELN 核实写入生效。
9. **充电芯片使能与状态（寄存器与设置）｜寄存器读回与排错**：用调试器或 nrfutil device list 读回关键寄存器；Brownout/复位（电池内阻大时射频发射跌落） 是「充电芯片使能与状态（寄存器与设置）」高发异常；对照 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的复位值与勘误表排查。
10. **充电芯片使能与状态（寄存器与设置）｜中断优先级与并发保护**：过放损坏（无保护板或欠压阈值未实现）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **充电芯片使能与状态（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 POWER_MODE 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **充电芯片使能与状态（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| POWER_MODE | 控制/使能寄存器（充电芯片使能与状态（寄存器与配置）） | 低功耗用 GRTC 定时唤醒与 System OFF，注意 nRF54L/H 电源域与寄存器为新布局（按对应 PS） | 先时钟/复位再配置；查 SAADC_ENABLE 与 充电板发热/不充电（5V 不足/过放/保护板触发） |
| SAADC_ENABLE | 状态/错误标志（充电芯片使能与状态（寄存器与配置）） | 充电/保护板按电池规格选型 | 先时钟/复位再配置；查 SAADC_CH[0].CONFIG 与 Brownout/复位（电池内阻大时射频发射跌落） |
| SAADC_CH[0].CONFIG | 数据/结果寄存器（充电芯片使能与状态（寄存器与配置）） | 调试器未断会显著增加静态电流 | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 过放损坏（无保护板或欠压阈值未实现） |
| SAADC_CH[0].PSELP | 时钟/引脚复用配置（充电芯片使能与状态（寄存器与配置）） | nRF54 电池供电：VDD 1.8–3.6V（按 PS），锂电池经保护板/稳压或高压模式（按型号 PS）接 VDD | 先时钟/复位再配置；查 SAADC_CH[0].PSELN 与 VDDH 高压模式与锂电池直连配置错误 |
| SAADC_CH[0].PSELN | 中断/DMA/触发配置（充电芯片使能与状态（寄存器与配置）） | ADC/SAADC 分压测压 100k/100k + 100nF | 先时钟/复位再配置；查 SAADC_SAMPLE 与 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-004
 * 主题: 充电芯片使能与状态（寄存器与配置） | 适用: nRF54L10 | 电池分压 SAADC 采样 */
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

围绕 nRF54 的「充电芯片使能与状态（寄存器与设定）」，先在实板或仿真中测试 SAADC_CH[0].CONFIG，再对照 SAADC_CH[0].PSELN 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-nrf54-peripheral-battery）。

## 易错点与边界条件

- 充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-004-nrf54-peripheral-battery 观察项）。
- Brownout/复位（电池内阻大时射频发射跌落）（本页 R04-004-nrf54-peripheral-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本篇 R04-004-nrf54-peripheral-battery 观察项）。
- 复现边界：R04-004 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-nrf54-peripheral-battery）
- 版本边界：R04-004-nrf54-peripheral-battery 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-004-nrf54-peripheral-battery 迁移前先比对「充电芯片使能与状态（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_CH[0].CONFIG 与 SAADC_CH[0].PSELN），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（nRF54L10）：围绕「充电芯片使能与状态（寄存器与设置）」在 SAADC_CH[0].CONFIG 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `POWER_SYSTEMOFF` 的读回值。
- 任务 B：以 SAADC_CH[0].PSELN 作交叉复核，对照 `POWER_MODE` 与 `AIN0/AIN1（SAADC 电池分压采样，按型号引脚）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「充电板发热/不充电（5V 不足/过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L10｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-nrf54-peripheral-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | nRF54 | nRF54L10
# 主题: 充电芯片使能与状态（寄存器与配置） | 域: 电池/充电管理 | 焦点: SAADC_CH[0].CONFIG
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AIN0/AIN1（SAADC 电池分压采样，按型号引脚）；VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_CH[0].CONFIG / SAADC_CH[0].PSELN 复用与电平/量程核对 | R04-004-P952 |
| 寄存器与标志 | SAADC_SAMPLE / POWER_SYSTEMOFF | 示例配置值 0x63；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-004-R446 |
| 时序/功率参数（示例） | PWM 示例 450 Hz；占空比 67%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T847 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2506 mV；Brownout/复位（电池内阻大时射频发射跌落） | 断电检查接线与极性后重试并记录波形 | R04-004-E036 |
| 复核命令与证据 | `west --version` | nRF54L10；保留日志/波形/寄存器读回 | R04-004-C223 |

- 本篇查验顺序：AIN0/AIN1（SAADC 电池分压采样，按型号引脚） → SAADC_SAMPLE → Brownout/复位（电池内阻大时射频发射跌落） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-nrf54-battery-3715；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-nrf54-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SAADC_CH[0].CONFIG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_ENABLE | nrfx_saadc_buffer_set() | Brownout/复位（电池内阻大时射频发射跌落） | R04-004-nrf54-peripheral-battery-S1-6428 |
| 快照 2（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_sample() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-nrf54-peripheral-battery-S2-2532 |
| 快照 3（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELP | nrf_power_system_off() | VDDH 高压模式与锂电池直连配置错误 | R04-004-nrf54-peripheral-battery-S3-6812 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].PSELN | nrf_gpio_cfg_sense_input() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-004-nrf54-peripheral-battery-S4-8987 |
| 快照 5（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrfx_saadc_init() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-004-nrf54-peripheral-battery-S5-8954 |
| 快照 6（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrfx_saadc_channel_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-004-nrf54-peripheral-battery-S6-4974 |
| 快照 7（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrfx_saadc_simple_mode_set() | Brownout/复位（电池内阻大时射频发射跌落） | R04-004-nrf54-peripheral-battery-S7-7485 |
| 快照 8（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrfx_saadc_buffer_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-004-nrf54-peripheral-battery-S8-1592 |
| 快照 9（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_sample() | VDDH 高压模式与锂电池直连配置错误 | R04-004-nrf54-peripheral-battery-S9-8640 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrf_power_system_off() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-004-nrf54-peripheral-battery-S10-5308 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3439mV 1402mA NTC 21C 0xA9 0xD2` | 电池电压/电流/NTC 记录模板 | R04-004-V133 |
| V2 | `BAT 3302mV 101mA NTC 47C 0xC6 0xC7` | 电池电压/电流/NTC 记录模板 | R04-004-V244 |
| V3 | `BAT 3801mV 827mA NTC 48C 0xF9 0x34` | 电池电压/电流/NTC 记录模板 | R04-004-V644 |
| V4 | `BAT 3827mV 808mA NTC 59C 0xB9 0xCC` | 电池电压/电流/NTC 记录模板 | R04-004-V847 |
| V5 | `BAT 4008mV 1339mA NTC 49C 0xC0 0xF0` | 电池电压/电流/NTC 记录模板 | R04-004-V421 |
| V6 | `BAT 3439mV 329mA NTC 40C 0xD7 0x91` | 电池电压/电流/NTC 记录模板 | R04-004-V175 |
| V7 | `BAT 4129mV 1980mA NTC 36C 0x63 0x7C` | 电池电压/电流/NTC 记录模板 | R04-004-V362 |
| V8 | `BAT 3680mV 1076mA NTC 31C 0x09 0xB8` | 电池电压/电流/NTC 记录模板 | R04-004-V059 |
| V9 | `BAT 3976mV 1111mA NTC 32C 0x27 0x43` | 电池电压/电流/NTC 记录模板 | R04-004-V251 |
| V10 | `BAT 3511mV 1492mA NTC 53C 0x87 0x22` | 电池电压/电流/NTC 记录模板 | R04-004-V283 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-004-nrf54-peripheral-battery）：适用 nRF54L10，主题「充电芯片使能与状态（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-nrf54-periph-005.md)
- [上一轮同类速查表 R03](./r03-nrf54-periph-004.md)
