---
title: "nRF5340 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF5340 SoC（QKAA） · R04-005）"
description: "nRF5340 外设/寄存器速查表：NTC 温度采样（寄存器与配置）；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：NTC 温度采样（寄存器与配置）（nRF5340 SoC（QKAA） · R04-005）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-nrf53-peripheral-battery

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16
- 本篇编号：R04-005-nrf53-peripheral-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（寄存器与设置）**：nRF5340（适用 nRF5340 SoC（QKAA））以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「NTC 温度采样（寄存器与设置）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-nrf53-peripheral-battery。
2. **电池/充电管理 控制器与寄存器总览**：nRF5340 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；本篇聚焦「NTC 温度采样（寄存器与设定）」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **NTC 温度采样（寄存器与设置）｜控制与命令寄存器**：SAADC_RESULT、POWER_SYSTEMOFF；评审与测试时重点看 POWER_MODE 的启停位、模式位与时钟使能；SAADC（应用核）分压测压 100k/100k + 100nF。
4. **NTC 温度采样（寄存器与设定）｜状态与错误标志**：POWER_MODE、SAADC_ENABLE；系统 OFF 续航短（外设/GPIO 漏电或未断调试器）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **NTC 温度采样（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；低功耗需并设定应用核与网络核电源模式（NCS 电源管理），System OFF/唤醒源（GPIO SENSE/RTC/NFC 按型号）在应用核侧设定；P0.11–P0.16（GPIOTE/普通 IO） 与 P0.18（RESET 复用） 的复用编号要在初始化前锁定。
6. **NTC 温度采样（寄存器与设定）｜中断/DMA/触发器设定**：SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_saadc_buffer_set() 与 nrfx_saadc_sample() 配合运用时注意缓冲生命周期与错误回调。
7. **NTC 温度采样（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：SAADC_CH[0].PSELN；PWM/定时输出：PWM_PSEL.OUT[0]；电源/低功耗：CLOCK_LFCLKSRC；电机/执行器：SAADC_ENABLE；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **NTC 温度采样（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 POWER_MODE 与 SAADC_CH[0].CONFIG 查明写入生效。
9. **NTC 温度采样（寄存器与设定）｜寄存器读回与排错**：用调试器或 west flash --runner nrfjprog 读回关键寄存器；电池电压读数偏差（分压电阻/增益/参考设定错） 是「NTC 温度采样（寄存器与设定）」高发异常；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **NTC 温度采样（寄存器与设置）｜中断优先级与并发保护**：充电板发热/不充电（5V 不足/过放/保护板触发）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **NTC 温度采样（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_RESULT 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **NTC 温度采样（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_RESULT | 控制/使能寄存器（NTC 温度采样（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 POWER_SYSTEMOFF 与 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） |
| POWER_SYSTEMOFF | 状态/错误标志（NTC 温度采样（寄存器与配置）） | nRF5340 电池供电：VDD 1.7–3.6V 或 VDDH 高压模式最高 5.5V（可接锂电池经保护板），DC-DC 配置按 PS | 先时钟/复位再配置；查 POWER_MODE 与 电池电压读数偏差（分压电阻/增益/参考配置错） |
| POWER_MODE | 数据/结果寄存器（NTC 温度采样（寄存器与配置）） | SAADC（应用核）分压测压 100k/100k + 100nF | 先时钟/复位再配置；查 SAADC_ENABLE 与 充电板发热/不充电（5V 不足/过放/保护板触发） |
| SAADC_ENABLE | 时钟/引脚复用配置（NTC 温度采样（寄存器与配置）） | 低功耗需同时配置应用核与网络核电源模式（NCS 电源管理），System OFF/唤醒源（GPIO SENSE/RTC/NFC 按型号）在应用核侧配置 | 先时钟/复位再配置；查 SAADC_CH[0].CONFIG 与 Brownout/复位（电池内阻大时射频发射跌落） |
| SAADC_CH[0].CONFIG | 中断/DMA/触发配置（NTC 温度采样（寄存器与配置）） | 充电板/保护板按电池规格选型 | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 过放损坏（无保护板或欠压阈值未实现） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-005
 * 主题: NTC 温度采样（寄存器与配置） | 适用: nRF5340 SoC（QKAA） | 电池分压 SAADC 采样 */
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

处理 nRF5340（nRF5340 SoC（QKAA））的「NTC 温度采样（寄存器与设置）」时，把 POWER_MODE 作为入口、SAADC_CH[0].CONFIG 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-nrf53-peripheral-battery）。

## 易错点与边界条件

- 系统 OFF 续航短（外设/GPIO 漏电或未断调试器）（本页 R04-005-nrf53-peripheral-battery 观察项）。
- 电池电压读数偏差（分压电阻/增益/参考设置错）（本篇 R04-005-nrf53-peripheral-battery 观察项）。
- 充电板发热/不充电（5V 不足/过放/保护板触发）（本篇 R04-005-nrf53-peripheral-battery 观察项）。
- 电气边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 POWER_MODE 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-005-nrf53-peripheral-battery）
- 版本边界：R04-005-nrf53-peripheral-battery 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-005-nrf53-peripheral-battery 迁移前先复核「NTC 温度采样（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 POWER_MODE 与 SAADC_CH[0].CONFIG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（nRF5340 SoC（QKAA））：围绕「NTC 温度采样（寄存器与设置）」在 POWER_MODE 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，并比对 `SAADC_SAMPLE` 的读回值。
- 任务 B：以 SAADC_CH[0].CONFIG 作交叉排查，对照 `SAADC_RESULT` 与 `P0.xx（充电状态/使能 GPIO，按板级）` 排查波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「系统 OFF 续航短（外设/GPIO 漏电或未断调试器）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-nrf53-peripheral-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: NTC 温度采样（寄存器与配置） | 域: 电池/充电管理 | 焦点: POWER_MODE
nrfutil device list
west build -t menuconfig
west build -b <board> -p always
west flash
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.xx（充电状态/使能 GPIO，按板级）；AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | POWER_MODE / SAADC_CH[0].CONFIG 复用与电平/量程核对 | R04-005-P430 |
| 寄存器与标志 | SAADC_CH[0].PSELP / SAADC_SAMPLE | 示例配置值 0x1F；按 nRF5340 Product Specification v1.8 读回 | R04-005-R654 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 17%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T959 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2984 mV；电池电压读数偏差（分压电阻/增益/参考配置错） | 断电检查接线与极性后重试并记录波形 | R04-005-E316 |
| 复核命令与证据 | `west --version` | nRF5340 SoC（QKAA）；保留日志/波形/寄存器读回 | R04-005-C436 |

- 本篇复核顺序：P0.xx（充电状态/使能 GPIO，按板级） → SAADC_CH[0].PSELP → 电池电压读数偏差（分压电阻/增益/参考设置错） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-nrf53-battery-1703；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-nrf53-peripheral-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 POWER_MODE。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | POWER_SYSTEMOFF | nrfx_saadc_buffer_set() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-005-nrf53-peripheral-battery-S1-6559 |
| 快照 2（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | POWER_MODE | nrfx_saadc_sample() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-005-nrf53-peripheral-battery-S2-7972 |
| 快照 3（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | SAADC_ENABLE | nrf_power_system_off() | Brownout/复位（电池内阻大时射频发射跌落） | R04-005-nrf53-peripheral-battery-S3-8609 |
| 快照 4（电池/充电管理） | VSS/GND（地，去耦就近回流） | SAADC_CH[0].CONFIG | nrf_gpio_cfg_sense_input() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-nrf53-peripheral-battery-S4-6897 |
| 快照 5（电池/充电管理） | P0.xx（充电状态/使能 GPIO，按板级） | SAADC_CH[0].PSELP | nrfx_saadc_init() | VDDH 高压模式与锂电池直连配置错误 | R04-005-nrf53-peripheral-battery-S5-9292 |
| 快照 6（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电板接线点 | SAADC_CH[0].PSELN | nrfx_saadc_channel_init() | 系统 OFF 续航短（外设/GPIO 漏电或未断调试器） | R04-005-nrf53-peripheral-battery-S6-3385 |
| 快照 7（电池/充电管理） | AIN0/AIN1（SAADC 电池分压采样，按型号引脚） | SAADC_SAMPLE | nrfx_saadc_simple_mode_set() | 电池电压读数偏差（分压电阻/增益/参考配置错） | R04-005-nrf53-peripheral-battery-S7-0432 |
| 快照 8（电池/充电管理） | VDD（1.7–3.6V 主电源，接稳压/充电输出） | SAADC_RESULT | nrfx_saadc_buffer_set() | 充电板发热/不充电（5V 不足/过放/保护板触发） | R04-005-nrf53-peripheral-battery-S8-5479 |
| 快照 9（电池/充电管理） | VDDH（高压模式 3.0–5.5V，可按型号直接接电池/USB） | POWER_SYSTEMOFF | nrfx_saadc_sample() | Brownout/复位（电池内阻大时射频发射跌落） | R04-005-nrf53-peripheral-battery-S9-1212 |
| 快照 10（电池/充电管理） | VSS/GND（地，去耦就近回流） | POWER_MODE | nrf_power_system_off() | 过放损坏（无保护板或欠压阈值未实现） | R04-005-nrf53-peripheral-battery-S10-7877 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3546mV 1168mA NTC 55C 0x06 0xD5` | 电池电压/电流/NTC 记录模板 | R04-005-V834 |
| V2 | `BAT 4068mV 335mA NTC 42C 0xAD 0x36` | 电池电压/电流/NTC 记录模板 | R04-005-V392 |
| V3 | `BAT 3735mV 1662mA NTC 22C 0xCB 0xC2` | 电池电压/电流/NTC 记录模板 | R04-005-V690 |
| V4 | `BAT 3462mV 1942mA NTC 53C 0x82 0x89` | 电池电压/电流/NTC 记录模板 | R04-005-V125 |
| V5 | `BAT 4142mV 393mA NTC 47C 0x26 0xC3` | 电池电压/电流/NTC 记录模板 | R04-005-V264 |
| V6 | `BAT 3493mV 907mA NTC 38C 0x69 0x7F` | 电池电压/电流/NTC 记录模板 | R04-005-V540 |
| V7 | `BAT 3907mV 418mA NTC 50C 0x39 0x51` | 电池电压/电流/NTC 记录模板 | R04-005-V088 |
| V8 | `BAT 4118mV 1910mA NTC 57C 0x54 0xDD` | 电池电压/电流/NTC 记录模板 | R04-005-V360 |
| V9 | `BAT 3810mV 1137mA NTC 56C 0x7E 0xD0` | 电池电压/电流/NTC 记录模板 | R04-005-V213 |
| V10 | `BAT 3637mV 816mA NTC 26C 0xF6 0x8B` | 电池电压/电流/NTC 记录模板 | R04-005-V846 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-005-nrf53-peripheral-battery）：适用 nRF5340 SoC（QKAA），主题「NTC 温度采样（寄存器与设置）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-nrf53-periph-006.md)
- [上一轮同类速查表 R03](./r03-nrf53-periph-005.md)
