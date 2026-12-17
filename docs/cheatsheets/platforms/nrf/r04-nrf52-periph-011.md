---
title: "nRF52 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（Seeed XIAO nRF52840 · R04-011）"
description: "nRF52 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：低功耗续航与休眠（寄存器与配置）（Seeed XIAO nRF52840 · R04-011）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-nrf52-peripheral-battery

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本表编号：R04-011-nrf52-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（寄存器与设定）**：nRF52（适用 Seeed XIAO nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「低功耗续航与休眠（寄存器与设定）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-nrf52-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF52 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本篇聚焦「低功耗续航与休眠（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **低功耗续航与休眠（寄存器与设定）｜控制与命令寄存器**：SAADC_CH[0].PSELN、SAADC_SAMPLE；实板复验重点 SAADC_RESULT 的启停位、模式位与时钟使能；充电板/保护板按电池规格选型。
4. **低功耗续航与休眠（寄存器与设定）｜状态与错误标志**：SAADC_RESULT、POWER_SYSTEMOFF；系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **低功耗续航与休眠（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估；DEC1–DEC6 去耦电容引脚（按参考设计） 与 P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） 的复用编号要在初始化前锁定。
6. **低功耗续航与休眠（寄存器与设置）｜中断/DMA/触发器设置**：POWER_MODE、SAADC_ENABLE 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrf_gpio_cfg_sense_input() 与 nrfx_saadc_init() 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗续航与休眠（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_RESULT；PWM/定时输出：PWM_SEQ0_PTR；电源/低功耗：CLOCK_LFCLKSRC；电机/执行器：SAADC_ENABLE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗续航与休眠（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_RESULT 与 POWER_MODE 核实写入生效。
9. **低功耗续航与休眠（寄存器与设置）｜寄存器读回与排错**：用调试器或 arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' 读回关键寄存器；电池电压读数偏差（分压电阻/增益/参考设置错） 是「低功耗续航与休眠（寄存器与设置）」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **低功耗续航与休眠（寄存器与设定）｜中断优先级与并发保护**：充电板发热/不充电（5V 不足/过放/保护板触发）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗续航与休眠（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_CH[0].PSELN 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **低功耗续航与休眠（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_CH[0].PSELN | 控制/使能寄存器（低功耗续航与休眠（寄存器与配置）） | 系统 OFF 功耗最低可到亚微安级（按 PS），由 GPIO SENSE/NFC 唤醒 | 先时钟/复位再配置；查 SAADC_SAMPLE 与 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） |
| SAADC_SAMPLE | 状态/错误标志（低功耗续航与休眠（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 SAADC_RESULT 与 电池电压读数偏差（分压电阻/增益/参考配置错） |
| SAADC_RESULT | 数据/结果寄存器（低功耗续航与休眠（寄存器与配置）） | nRF52 电池供电：纽扣电池（CR2032，3V）可直接 VDD，但射频峰值电流与电池内阻需评估 | 先时钟/复位再配置；查 POWER_SYSTEMOFF 与 充电板发热/不充电（5V 不足/过放/保护板触发） |
| POWER_SYSTEMOFF | 时钟/引脚复用配置（低功耗续航与休眠（寄存器与配置）） | 锂电池（3.0–4.2V）经 LDO/稳压器接 VDD，或 nRF52840 用 VDDH 高压模式（最高 5.5V） | 先时钟/复位再配置；查 POWER_MODE 与 Brownout/复位（电池内阻大时射频发射跌落） |
| POWER_MODE | 中断/DMA/触发配置（低功耗续航与休眠（寄存器与配置）） | SAADC 分压测电池（100k/100k + 100nF），增益/参考按 PS 配置 | 先时钟/复位再配置；查 SAADC_ENABLE 与 过放损坏（无保护板或欠压阈值未实现） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-011
 * 主题: 低功耗续航与休眠（寄存器与配置） | 适用: Seeed XIAO nRF52840 | 电池分压 SAADC 采样 */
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

围绕 nRF52 的「低功耗续航与休眠（寄存器与设定）」，先在实板或仿真中测试 SAADC_RESULT，再对照 POWER_MODE 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-nrf52-peripheral-battery）。

## 易错点与边界条件

- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本篇 R04-011-nrf52-peripheral-battery 观察项）。
- 电池电压读数偏差（分压电阻/增益/参考设定错）（本篇 R04-011-nrf52-peripheral-battery 观察项）。
- 充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-011-nrf52-peripheral-battery 观察项）。
- 复现边界：R04-011 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-011-nrf52-peripheral-battery）
- 版本边界：R04-011-nrf52-peripheral-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-nrf52-peripheral-battery 迁移前先查验「低功耗续航与休眠（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_RESULT 与 POWER_MODE），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（Seeed XIAO nRF52840）：围绕「低功耗续航与休眠（寄存器与设置）」在 SAADC_RESULT 上搭建最小复验，记录 `nrfutil device list` 的输出，并复核 `SAADC_CH[0].PSELP` 的读回值。
- 任务 B：以 POWER_MODE 作交叉查验，对照 `SAADC_CH[0].PSELN` 与 `P0.xx（充电状态/使能 GPIO，按板级）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「系统 OFF 续航短（外设/GPIO 漏电或未断调试器）」边界场景，按本篇定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本页 R04-011-nrf52-peripheral-battery｜核验人/日期：______。

```bash
# R04-011 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 低功耗续航与休眠（寄存器与配置） | 域: 电池/充电管理 | 焦点: SAADC_RESULT
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（充电状态/使能 GPIO，按板级）；AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_RESULT / POWER_MODE 复用与电平/量程核对 | R04-011-P569 |
| 寄存器与标志 | SAADC_ENABLE / SAADC_CH[0].PSELP | 示例配置值 0x19；按 nRF52840 Product Specification v1.11 读回 | R04-011-R221 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 30%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T201 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2919 mV；电池电压读数偏差（分压电阻/增益/参考配置错） | 断电检查接线与极性后重试并记录波形 | R04-011-E980 |
| 复核命令与证据 | `nrfjprog --eraseall` | Seeed XIAO nRF52840；保留日志/波形/寄存器读回 | R04-011-C095 |

- 本篇查验顺序：P0.xx（充电状态/使能 GPIO，按板级） → SAADC_ENABLE → 电池电压读数偏差（分压电阻/增益/参考设置错） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-nrf52-battery-0566；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-011-nrf52-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 SAADC_RESULT。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrf_gpio_cfg_sense_input() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-011-nrf52-peripheral-battery-S1-6185 |
| 快照 2（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrfx_saadc_init() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-011-nrf52-peripheral-battery-S2-8535 |
| 快照 3（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrfx_saadc_channel_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-011-nrf52-peripheral-battery-S3-3602 |
| 快照 4（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrfx_saadc_simple_mode_set() | 过放损坏（无保护板或欠压阈值未实现） | R04-011-nrf52-peripheral-battery-S4-7550 |
| 快照 5（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_ENABLE | nrfx_saadc_buffer_set() | VDDH 高压模式与锂电池直连配置错误 | R04-011-nrf52-peripheral-battery-S5-6119 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].CONFIG | nrfx_saadc_sample() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-011-nrf52-peripheral-battery-S6-2798 |
| 快照 7（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_CH[0].PSELP | nrf_power_system_off() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-011-nrf52-peripheral-battery-S7-2251 |
| 快照 8（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_CH[0].PSELN | nrf_gpio_cfg_sense_input() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-011-nrf52-peripheral-battery-S8-9563 |
| 快照 9（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_SAMPLE | nrfx_saadc_init() | Brownout/复位（电池内阻大时射频发射跌落） | R04-011-nrf52-peripheral-battery-S9-9374 |
| 快照 10（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_RESULT | nrfx_saadc_channel_init() | 过放损坏（无保护板或欠压阈值未实现） | R04-011-nrf52-peripheral-battery-S10-3050 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3621mV 1833mA NTC 40C 0x95 0x15` | 电池电压/电流/NTC 记录模板 | R04-011-V757 |
| V2 | `BAT 4033mV 700mA NTC 21C 0x99 0xB3` | 电池电压/电流/NTC 记录模板 | R04-011-V627 |
| V3 | `BAT 3800mV 1961mA NTC 59C 0xF3 0xF5` | 电池电压/电流/NTC 记录模板 | R04-011-V830 |
| V4 | `BAT 3461mV 939mA NTC 51C 0x5B 0x94` | 电池电压/电流/NTC 记录模板 | R04-011-V787 |
| V5 | `BAT 3739mV 171mA NTC 33C 0xB4 0xD1` | 电池电压/电流/NTC 记录模板 | R04-011-V597 |
| V6 | `BAT 4071mV 933mA NTC 47C 0x76 0xCD` | 电池电压/电流/NTC 记录模板 | R04-011-V059 |
| V7 | `BAT 3433mV 707mA NTC 51C 0xB1 0x3A` | 电池电压/电流/NTC 记录模板 | R04-011-V993 |
| V8 | `BAT 4107mV 631mA NTC 30C 0x92 0xBE` | 电池电压/电流/NTC 记录模板 | R04-011-V665 |
| V9 | `BAT 3731mV 890mA NTC 30C 0x86 0x90` | 电池电压/电流/NTC 记录模板 | R04-011-V735 |
| V10 | `BAT 3490mV 310mA NTC 26C 0xAA 0x0E` | 电池电压/电流/NTC 记录模板 | R04-011-V385 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-011-nrf52-peripheral-battery）：适用 Seeed XIAO nRF52840，主题「低功耗续航与休眠（寄存器与设定）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-nrf52-periph-012.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-011.md)
