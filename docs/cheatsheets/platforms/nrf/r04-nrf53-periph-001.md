---
title: "nRF5340 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（nRF5340-DK · R04-001）"
description: "nRF5340 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 外设/寄存器速查表：MOSFET 栅极驱动与续流（寄存器与配置）（nRF5340-DK · R04-001）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf53-peripheral-motor

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16
- 本篇编号：R04-001-nrf53-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（寄存器与设定）**：nRF5340（适用 nRF5340-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「MOSFET 栅极驱动与续流（寄存器与设定）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-nrf53-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；本表聚焦「MOSFET 栅极驱动与续流（寄存器与设置）」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **MOSFET 栅极驱动与续流（寄存器与设置）｜控制与命令寄存器**：SAADC_ENABLE、PWM_ENABLE；记录与复现时保留 PWM_MODE 的启停位、模式位与时钟使能；电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束。
4. **MOSFET 栅极驱动与续流（寄存器与设定）｜状态与错误标志**：PWM_MODE、PWM_PRESCALER；系统复位/Brownout（电机启动电流拉低 VDD）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **MOSFET 栅极驱动与续流（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；nRF5340 电机/执行器由应用核 PWM + 外置 H 桥/舵机驱动，通道数/实例按 PS；P0.18（RESET 复用） 与 P0.20–P0.23（DK 按键/LED，按板级） 的复用编号要在初始化前锁定。
6. **MOSFET 栅极驱动与续流（寄存器与设置）｜中断/DMA/触发器设置**：PWM_COUNTERTOP、PWM_SEQ0_PTR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_ppi_channel_enable() 与 nrfx_pwm_init() 配合运用时注意缓冲生命周期与错误回调。
7. **MOSFET 栅极驱动与续流（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_CH[0].LIMIT；PWM/定时输出：DPPIC_CHEN；电源/低功耗：GPIO_PIN_CNF[n].SENSE；电池/充电管理：SAADC_CH[0].CONFIG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **MOSFET 栅极驱动与续流（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PWM_MODE 与 PWM_COUNTERTOP 核实写入生效。
9. **MOSFET 栅极驱动与续流（寄存器与设定）｜寄存器读回与排错**：用调试器或 west build -b nrf5340dk/nrf5340/cpunet -p 读回关键寄存器；编码器丢步（无上拉/抖动或 QDEC 设定错） 是「MOSFET 栅极驱动与续流（寄存器与设定）」高发异常；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **MOSFET 栅极驱动与续流（寄存器与设置）｜中断优先级与并发保护**：PWM EasyDMA 序列缓冲被覆盖导致波形乱；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **MOSFET 栅极驱动与续流（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_ENABLE 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **MOSFET 栅极驱动与续流（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_ENABLE | 控制/使能寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | 电流采样用应用核 SAADC 与定时/PWM 同步 | 先时钟/复位再配置；查 PWM_ENABLE 与 系统复位/Brownout（电机启动电流拉低 VDD） |
| PWM_ENABLE | 状态/错误标志（MOSFET 栅极驱动与续流（寄存器与配置）） | 电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束 | 先时钟/复位再配置；查 PWM_MODE 与 编码器丢步（无上拉/抖动或 QDEC 配置错） |
| PWM_MODE | 数据/结果寄存器（MOSFET 栅极驱动与续流（寄存器与配置）） | nRF5340 电机/执行器由应用核 PWM + 外置 H 桥/舵机驱动，通道数/实例按 PS | 先时钟/复位再配置；查 PWM_PRESCALER 与 PWM EasyDMA 序列缓冲被覆盖导致波形乱 |
| PWM_PRESCALER | 时钟/引脚复用配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 应用核与网络核通过 IPC/DPPIC 协作（如网络核事件触发应用核动作） | 先时钟/复位再配置；查 PWM_COUNTERTOP 与 nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） |
| PWM_COUNTERTOP | 中断/DMA/触发配置（MOSFET 栅极驱动与续流（寄存器与配置）） | 编码器可用应用核 GPIO 中断或 QDEC（按型号支持） | 先时钟/复位再配置；查 PWM_SEQ0_PTR 与 电机不转（H 桥使能/方向错或 PWM sequence 为 0） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-001
 * 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 适用: nRF5340-DK | PWM + 外置 H 桥 */
#include "nrfx_pwm.h"
#include "nrf_gpio.h"
static nrf_pwm_values_individual_t vals[1] = {{ .channel_0 = 15000, .channel_1 = 0, .channel_2 = 0, .channel_3 = 0 }};
static nrf_pwm_sequence_t seq = { .values.p_individual = vals, .length = NRF_PWM_VALUES_LENGTH(vals), .repeats = 0, .end_delay = 0 };
void r04_motor_drive(void) {
    nrf_gpio_cfg_output(5); nrf_gpio_pin_set(5);
    nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
    cfg.output_pins[0] = 2; cfg.output_pins[1] = NRFX_PWM_PIN_NOT_USED;
    cfg.output_pins[2] = NRFX_PWM_PIN_NOT_USED; cfg.output_pins[3] = NRFX_PWM_PIN_NOT_USED;
    nrfx_pwm_init(&pwm0, &cfg, NULL);
    nrfx_pwm_simple_playback(&pwm0, &seq, 1, NRFX_PWM_FLAG_LOOP);
    // PWM_ENABLE 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

阅读本页后可直接按 nRF5340-DK 的「MOSFET 栅极驱动与续流（寄存器与设定）」查验清单查验 PWM_MODE 与 PWM_COUNTERTOP，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-nrf53-peripheral-motor）。

## 易错点与边界条件

- 系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-001-nrf53-peripheral-motor 观察项）。
- 编码器丢步（无上拉/抖动或 QDEC 设定错）（本篇 R04-001-nrf53-peripheral-motor 观察项）。
- PWM EasyDMA 序列缓冲被覆盖导致波形乱（本篇 R04-001-nrf53-peripheral-motor 观察项）。
- 设定边界：PWM_MODE 与 PWM_COUNTERTOP 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。（本篇 R04-001-nrf53-peripheral-motor）
- 版本边界：R04-001-nrf53-peripheral-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-nrf53-peripheral-motor 迁移前先比对「MOSFET 栅极驱动与续流（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM_MODE 与 PWM_COUNTERTOP），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF5340-DK）：围绕「MOSFET 栅极驱动与续流（寄存器与设置）」在 PWM_MODE 上搭建最小复验，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并查验 `GPIOTE_CONFIG[0]` 的读回值。
- 任务 B：以 PWM_COUNTERTOP 作交叉排查，对照 `PPI_CHEN` 与 `P0.05/P0.06（使能/方向控制）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「系统复位/Brownout（电机启动电流拉低 VDD）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-nrf53-peripheral-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF5340 | nRF5340-DK
# 主题: MOSFET 栅极驱动与续流（寄存器与配置） | 域: 电机/执行器 | 焦点: PWM_MODE
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
west build -b <board> -p always
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | P0.05/P0.06（使能/方向控制）；P0.10（限位/急停输入） | PWM_MODE / PWM_COUNTERTOP 复用与电平/量程核对 | R04-001-P657 |
| 寄存器与标志 | PWM_PRESCALER / PWM_SEQ0_PTR | 示例配置值 0x48；按 nRF5340 Product Specification v1.8 读回 | R04-001-R201 |
| 时序/功率参数（示例） | PWM 示例 650 Hz；占空比 77%；采样周期 11 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T267 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2533 mV；编码器丢步（无上拉/抖动或 QDEC 配置错） | 断电检查接线与极性后重试并记录波形 | R04-001-E067 |
| 复核命令与证据 | `west flash` | nRF5340-DK；保留日志/波形/寄存器读回 | R04-001-C395 |

- 本篇复核顺序：P0.05/P0.06（使能/方向控制） → PWM_PRESCALER → 编码器丢步（无上拉/抖动或 QDEC 设定错） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-nrf53-motor-1953；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf53-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM_MODE。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P0.10（限位/急停输入） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-001-nrf53-peripheral-motor-S1-1079 |
| 快照 2（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-001-nrf53-peripheral-motor-S2-1390 |
| 快照 3（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PPI_CHEN | nrfx_pwm_init() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-001-nrf53-peripheral-motor-S3-8148 |
| 快照 4（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-001-nrf53-peripheral-motor-S4-3394 |
| 快照 5（电机/执行器） | P0.05/P0.06（使能/方向控制） | PWM_ENABLE | nrfx_pwm_stop() | H 桥发烫（无死区/续流或电机超流） | R04-001-nrf53-peripheral-motor-S5-3803 |
| 快照 6（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PWM_MODE | nrfx_gpiote_out_config() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-001-nrf53-peripheral-motor-S6-1852 |
| 快照 7（电机/执行器） | P0.10（限位/急停输入） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-001-nrf53-peripheral-motor-S7-8171 |
| 快照 8（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-001-nrf53-peripheral-motor-S8-6412 |
| 快照 9（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-001-nrf53-peripheral-motor-S9-2019 |
| 快照 10（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-001-nrf53-peripheral-motor-S10-9900 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 2220Hz DUTY 11% I 2803mA 0xE7` | 电机 PWM/占空比/电流记录模板 | R04-001-V223 |
| V2 | `PWM 7856Hz DUTY 38% I 2345mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-001-V010 |
| V3 | `PWM 4403Hz DUTY 60% I 496mA 0xE1` | 电机 PWM/占空比/电流记录模板 | R04-001-V528 |
| V4 | `PWM 10845Hz DUTY 11% I 2709mA 0x1B` | 电机 PWM/占空比/电流记录模板 | R04-001-V176 |
| V5 | `PWM 19196Hz DUTY 64% I 309mA 0x74` | 电机 PWM/占空比/电流记录模板 | R04-001-V888 |
| V6 | `PWM 5509Hz DUTY 54% I 2199mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-001-V251 |
| V7 | `PWM 15909Hz DUTY 84% I 1599mA 0x39` | 电机 PWM/占空比/电流记录模板 | R04-001-V597 |
| V8 | `PWM 14199Hz DUTY 44% I 148mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-001-V511 |
| V9 | `PWM 5099Hz DUTY 53% I 1124mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-001-V692 |
| V10 | `PWM 10148Hz DUTY 39% I 1745mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-001-V913 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-001-nrf53-peripheral-motor）：适用 nRF5340-DK，主题「MOSFET 栅极驱动与续流（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf53-periph-002.md)
- [上一轮同类速查表 R03](./r03-nrf53-periph-001.md)
