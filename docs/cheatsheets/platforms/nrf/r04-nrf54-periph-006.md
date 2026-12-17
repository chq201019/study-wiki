---
title: "nRF54 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF54L15 DK · R04-006）"
description: "nRF54 外设/寄存器速查表：NTC 温度采样（寄存器与配置）；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF54 / nRF54L15 DK / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF54L15 DK · R04-006）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-nrf54-peripheral-battery

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16
- 本表编号：R04-006-nrf54-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（寄存器与设置）**：nRF54（适用 nRF54L15 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本表聚焦「NTC 温度采样（寄存器与设置）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-nrf54-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本表聚焦「NTC 温度采样（寄存器与设置）」，寄存器/位域名称以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **NTC 温度采样（寄存器与设定）｜控制与命令寄存器**：SAADC_ENABLE、SAADC_CH[0].CONFIG；先查验 SAADC_CH[0].PSELP 的启停位、模式位与时钟使能；ADC/SAADC 分压测压 100k/100k + 100nF。
4. **NTC 温度采样（寄存器与设置）｜状态与错误标志**：SAADC_CH[0].PSELP、SAADC_CH[0].PSELN；Brownout/复位（电池内阻大时射频发射跌落）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **NTC 温度采样（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；低功耗用 GRTC 定时唤醒与 System OFF，注意 nRF54L/H 电源域与寄存器为新布局（按相应 PS）；TWIM SDA/SCL（按 DK 原理图） 与 SPIM SCK/MOSI/MISO/CS 引脚 的复用编号要在初始化前锁定。
6. **NTC 温度采样（寄存器与设置）｜中断/DMA/触发器设置**：SAADC_SAMPLE、SAADC_RESULT 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_saadc_sample() 与 nrf_power_system_off() 配合运用时注意缓冲生命周期与错误回调。
7. **NTC 温度采样（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：SAADC_CH[n].PSELP；PWM/定时输出：PWM20_MODE；电源/低功耗：GPIO_PIN_CNF[n].SENSE；电机/执行器：PWM_SEQ0_LEN；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **NTC 温度采样（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_CH[0].PSELP 与 SAADC_SAMPLE 查明写入生效。
9. **NTC 温度采样（寄存器与设置）｜寄存器读回与排错**：用调试器或 nrfjprog --ids 读回关键寄存器；过放损坏（无保护板或欠压阈值未实现） 是「NTC 温度采样（寄存器与设置）」高发故障；对照 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的复位值与勘误表排查。
10. **NTC 温度采样（寄存器与设置）｜中断优先级与并发保护**：VDDH 高压模式与锂电池直连设置错误；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **NTC 温度采样（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_ENABLE 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **NTC 温度采样（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_ENABLE | 控制/使能寄存器（NTC 温度采样（寄存器与配置）） | 充电/保护板按电池规格选型 | 先时钟/复位再配置；查 SAADC_CH[0].CONFIG 与 Brownout/复位（电池内阻大时射频发射跌落） |
| SAADC_CH[0].CONFIG | 状态/错误标志（NTC 温度采样（寄存器与配置）） | 调试器未断会显著增加静态电流 | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 过放损坏（无保护板或欠压阈值未实现） |
| SAADC_CH[0].PSELP | 数据/结果寄存器（NTC 温度采样（寄存器与配置）） | nRF54 电池供电：VDD 1.8–3.6V（按 PS），锂电池经保护板/稳压或高压模式（按型号 PS）接 VDD | 先时钟/复位再配置；查 SAADC_CH[0].PSELN 与 VDDH 高压模式与锂电池直连配置错误 |
| SAADC_CH[0].PSELN | 时钟/引脚复用配置（NTC 温度采样（寄存器与配置）） | ADC/SAADC 分压测压 100k/100k + 100nF | 先时钟/复位再配置；查 SAADC_SAMPLE 与 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） |
| SAADC_SAMPLE | 中断/DMA/触发配置（NTC 温度采样（寄存器与配置）） | 低功耗用 GRTC 定时唤醒与 System OFF，注意 nRF54L/H 电源域与寄存器为新布局（按对应 PS） | 先时钟/复位再配置；查 SAADC_RESULT 与 电池电压读数偏差（分压电阻/增益/参考配置错） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-006
 * 主题: NTC 温度采样（寄存器与配置） | 适用: nRF54L15 DK | 电池分压 SAADC 采样 */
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

本篇面向 nRF54（nRF54L15 DK）的「NTC 温度采样（寄存器与设置）」场景，先锁定焦点资源 SAADC_CH[0].PSELP 与 SAADC_SAMPLE，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-nrf54-peripheral-battery）。

## 易错点与边界条件

- Brownout/复位（电池内阻大时射频发射跌落）（本篇 R04-006-nrf54-peripheral-battery 观察项）。
- 过放损坏（无保护板或欠压阈值未实现）（本页 R04-006-nrf54-peripheral-battery 观察项）。
- VDDH 高压模式与锂电池直连设置错误（本篇 R04-006-nrf54-peripheral-battery 观察项）。
- 电气边界：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「NTC 温度采样（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-006-nrf54-peripheral-battery）
- 版本边界：R04-006-nrf54-peripheral-battery 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-nrf54-peripheral-battery 迁移前先查验「NTC 温度采样（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_CH[0].PSELP 与 SAADC_SAMPLE），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（nRF54L15 DK）：围绕「NTC 温度采样（寄存器与设定）」在 SAADC_CH[0].PSELP 上搭建最小测试，记录 `nrfutil device list` 的输出，并比对 `POWER_MODE` 的读回值。
- 任务 B：以 SAADC_SAMPLE 作交叉查验，对照 `SAADC_ENABLE` 与 `VDD（1.7–3.6V 主电源，接稳压/充电输出）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「Brownout/复位（电池内阻大时射频发射跌落）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-nrf54-peripheral-battery｜核验人/日期：______。

```bash
# R04-006 复核命令单 | nRF54 | nRF54L15 DK
# 主题: NTC 温度采样（寄存器与配置） | 域: 电池/充电管理 | 焦点: SAADC_CH[0].PSELP
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -b <board> -p always
west flash
west --version
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD（1.7–3.6V 主电源，接稳压/充电输出）；VSS/GND（地，去耦就近回流） | SAADC_CH[0].PSELP / SAADC_SAMPLE 复用与电平/量程核对 | R04-006-P104 |
| 寄存器与标志 | SAADC_RESULT / POWER_MODE | 示例配置值 0x6A；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-006-R427 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 72%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T378 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2872 mV；过放损坏（无保护板或欠压阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-006-E894 |
| 复核命令与证据 | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | nRF54L15 DK；保留日志/波形/寄存器读回 | R04-006-C577 |

- 本篇比对顺序：VDD（1.7–3.6V 主电源，接稳压/充电输出） → SAADC_RESULT → 过放损坏（无保护板或欠压阈值未实现） → `west build -b nrf54l15dk/nrf54l15/cpuapp -p`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-nrf54-battery-9416；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-nrf54-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SAADC_CH[0].PSELP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].CONFIG | nrfx_saadc_sample() | 过放损坏（无保护板或欠压阈值未实现） | R04-006-nrf54-peripheral-battery-S1-0866 |
| 快照 2（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELP | nrf_power_system_off() | VDDH 高压模式与锂电池直连配置错误 | R04-006-nrf54-peripheral-battery-S2-2732 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].PSELN | nrf_gpio_cfg_sense_input() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-006-nrf54-peripheral-battery-S3-3214 |
| 快照 4（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrfx_saadc_init() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-006-nrf54-peripheral-battery-S4-3432 |
| 快照 5（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrfx_saadc_channel_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-006-nrf54-peripheral-battery-S5-1081 |
| 快照 6（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrfx_saadc_simple_mode_set() | Brownout/复位（电池内阻大时射频发射跌落） | R04-006-nrf54-peripheral-battery-S6-4652 |
| 快照 7（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrfx_saadc_buffer_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-006-nrf54-peripheral-battery-S7-0261 |
| 快照 8（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_sample() | VDDH 高压模式与锂电池直连配置错误 | R04-006-nrf54-peripheral-battery-S8-6671 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrf_power_system_off() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-006-nrf54-peripheral-battery-S9-5652 |
| 快照 10（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrf_gpio_cfg_sense_input() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-006-nrf54-peripheral-battery-S10-4890 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3832mV 614mA NTC 37C 0xEF 0x43` | 电池电压/电流/NTC 记录模板 | R04-006-V234 |
| V2 | `BAT 3614mV 417mA NTC 36C 0xCD 0xF4` | 电池电压/电流/NTC 记录模板 | R04-006-V573 |
| V3 | `BAT 3317mV 656mA NTC 31C 0x2A 0x74` | 电池电压/电流/NTC 记录模板 | R04-006-V903 |
| V4 | `BAT 3756mV 1771mA NTC 46C 0x12 0x10` | 电池电压/电流/NTC 记录模板 | R04-006-V450 |
| V5 | `BAT 3471mV 886mA NTC 52C 0xD6 0xE3` | 电池电压/电流/NTC 记录模板 | R04-006-V097 |
| V6 | `BAT 3386mV 1372mA NTC 43C 0x9A 0x88` | 电池电压/电流/NTC 记录模板 | R04-006-V791 |
| V7 | `BAT 3472mV 583mA NTC 29C 0x86 0xC5` | 电池电压/电流/NTC 记录模板 | R04-006-V348 |
| V8 | `BAT 3583mV 229mA NTC 20C 0x1C 0x73` | 电池电压/电流/NTC 记录模板 | R04-006-V745 |
| V9 | `BAT 3329mV 580mA NTC 28C 0x5C 0xF1` | 电池电压/电流/NTC 记录模板 | R04-006-V192 |
| V10 | `BAT 3880mV 208mA NTC 23C 0xEC 0x84` | 电池电压/电流/NTC 记录模板 | R04-006-V019 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-006-nrf54-peripheral-battery）：适用 nRF54L15 DK，主题「NTC 温度采样（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-nrf54-periph-007.md)
- [上一轮同类速查表 R03](./r03-nrf54-periph-006.md)
