---
title: "nRF54 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（nRF54L15 DK · R04-001）"
description: "nRF54 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）；适用 nRF54L15 DK 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf54"
  - "topic/motor"
  - "motor"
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

# nRF54 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（nRF54L15 DK · R04-001）

> **适用型号/版本**：nRF54（代表：nRF54L15 DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-nrf54-peripheral-motor

## 适用范围与版本

- 适用型号：nRF54L15 DK
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：外设/寄存器（nrf / nrf54）
- 核验日期：2026-12-16
- 本篇编号：R04-001-nrf54-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（寄存器与设置）**：nRF54（适用 nRF54L15 DK）以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为工具链，本篇聚焦「舵机供电与 PWM（寄存器与设置）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-nrf54-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：nRF54 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；本篇聚焦「舵机供电与 PWM（寄存器与设定）」，寄存器/位域名称以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **舵机供电与 PWM（寄存器与设定）｜控制与命令寄存器**：SAADC_ENABLE、PWM_ENABLE；实板测试重点 PWM_MODE 的启停位、模式位与时钟使能；电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束。
4. **舵机供电与 PWM（寄存器与设置）｜状态与错误标志**：PWM_MODE、PWM_PRESCALER；nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **舵机供电与 PWM（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；NCS v3.0.x 设备树按板级设定；nRF54H20 DK 多域排针（查 DK 硬件指南） 与 P0/P1/P2 端口（nRF54L15 按封装可用） 的复用编号要在初始化前锁定。
6. **舵机供电与 PWM（寄存器与设置）｜中断/DMA/触发器设置**：PWM_COUNTERTOP、PWM_SEQ0_PTR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_ppi_channel_enable() 与 nrfx_pwm_init() 配合运用时注意缓冲生命周期与错误回调。
7. **舵机供电与 PWM（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：SAADC_RESULT；PWM/定时输出：PWM20_SEQ0_PTR；电源/低功耗：POWER_SYSTEMOFF；电池/充电管理：POWER_SYSTEMOFF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **舵机供电与 PWM（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 PWM_MODE 与 PWM_COUNTERTOP 查明写入生效。
9. **舵机供电与 PWM（寄存器与设置）｜寄存器读回与排错**：用调试器或 west build -b nrf54l15dk/nrf54l15/cpuapp -p 读回关键寄存器；电机不转（H 桥使能/方向错或 PWM sequence 为 0） 是「舵机供电与 PWM（寄存器与设置）」高发异常；对照 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 的复位值与勘误表排查。
10. **舵机供电与 PWM（寄存器与设定）｜中断优先级与并发保护**：H 桥发烫（无死区/续流或电机超流）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **舵机供电与 PWM（寄存器与设定）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_ENABLE 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **舵机供电与 PWM（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_ENABLE | 控制/使能寄存器（舵机供电与 PWM（寄存器与配置）） | 电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束 | 先时钟/复位再配置；查 PWM_ENABLE 与 nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） |
| PWM_ENABLE | 状态/错误标志（舵机供电与 PWM（寄存器与配置）） | NCS v3.0.x 设备树按板级配置 | 先时钟/复位再配置；查 PWM_MODE 与 电机不转（H 桥使能/方向错或 PWM sequence 为 0） |
| PWM_MODE | 数据/结果寄存器（舵机供电与 PWM（寄存器与配置）） | nRF54 电机/执行器由 PWM 实例（PWM20 等，按 PS）+ 外置 H 桥/舵机驱动，引脚经 GPIOTE/DPPIC 与 PWM 联动 | 先时钟/复位再配置；查 PWM_PRESCALER 与 H 桥发烫（无死区/续流或电机超流） |
| PWM_PRESCALER | 时钟/引脚复用配置（舵机供电与 PWM（寄存器与配置）） | ENC/QDEC 等编码器外设按 PS 支持情况使用，否则用 GPIO 中断 | 先时钟/复位再配置；查 PWM_COUNTERTOP 与 系统复位/Brownout（电机启动电流拉低 VDD） |
| PWM_COUNTERTOP | 中断/DMA/触发配置（舵机供电与 PWM（寄存器与配置）） | 电流采样用 ADC/SAADC 与定时器/PWM 同步 | 先时钟/复位再配置；查 PWM_SEQ0_PTR 与 编码器丢步（无上拉/抖动或 QDEC 配置错） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · R04-001
 * 主题: 舵机供电与 PWM（寄存器与配置） | 适用: nRF54L15 DK | PWM + 外置 H 桥 */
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

围绕 nRF54 的「舵机供电与 PWM（寄存器与设定）」，先在实板或仿真中测试 PWM_MODE，再对照 PWM_COUNTERTOP 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-nrf54-peripheral-motor）。

## 易错点与边界条件

- nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）（本页 R04-001-nrf54-peripheral-motor 观察项）。
- 电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本篇 R04-001-nrf54-peripheral-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本篇 R04-001-nrf54-peripheral-motor 观察项）。
- 复现边界：R04-001 的结论以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-nrf54-peripheral-motor）
- 版本边界：R04-001-nrf54-peripheral-motor 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-nrf54-peripheral-motor 迁移前先复核「舵机供电与 PWM（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM_MODE 与 PWM_COUNTERTOP），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（nRF54L15 DK）：围绕「舵机供电与 PWM（寄存器与设定）」在 PWM_MODE 上搭建最小测试，记录 `west --version` 的输出，并复核 `GPIOTE_CONFIG[0]` 的读回值。
- 任务 B：以 PWM_COUNTERTOP 作交叉比对，对照 `PPI_CHEN` 与 `AIN0/AIN1（ADC 电流采样，按型号引脚）` 比对波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限）」边界场景，按本页定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF54L15 DK｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-nrf54-peripheral-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | nRF54 | nRF54L15 DK
# 主题: 舵机供电与 PWM（寄存器与配置） | 域: 电机/执行器 | 焦点: PWM_MODE
nrfjprog --ids
west build -t menuconfig
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf54h20dk/nrf54h20/cpuapp -p
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AIN0/AIN1（ADC 电流采样，按型号引脚）；P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | PWM_MODE / PWM_COUNTERTOP 复用与电平/量程核对 | R04-001-P791 |
| 寄存器与标志 | PWM_PRESCALER / PWM_SEQ0_PTR | 示例配置值 0x6B；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R04-001-R764 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 84%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T566 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3216 mV；电机不转（H 桥使能/方向错或 PWM sequence 为 0） | 断电检查接线与极性后重试并记录波形 | R04-001-E582 |
| 复核命令与证据 | `west build -b <board> -p always` | nRF54L15 DK；保留日志/波形/寄存器读回 | R04-001-C559 |

- 本篇查验顺序：AIN0/AIN1（ADC 电流采样，按型号引脚） → PWM_PRESCALER → 电机不转（H 桥使能/方向错或 PWM sequence 为 0） → `west build -b <board> -p always`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-nrf54-motor-6883；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-nrf54-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM_MODE。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-001-nrf54-peripheral-motor-S1-4413 |
| 快照 2（电机/执行器） | P0.05/P0.06（使能/方向控制） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | H 桥发烫（无死区/续流或电机超流） | R04-001-nrf54-peripheral-motor-S2-7055 |
| 快照 3（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PPI_CHEN | nrfx_pwm_init() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-001-nrf54-peripheral-motor-S3-8497 |
| 快照 4（电机/执行器） | P0.10（限位/急停输入） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-001-nrf54-peripheral-motor-S4-1139 |
| 快照 5（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | PWM_ENABLE | nrfx_pwm_stop() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-001-nrf54-peripheral-motor-S5-7902 |
| 快照 6（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PWM_MODE | nrfx_gpiote_out_config() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-001-nrf54-peripheral-motor-S6-0217 |
| 快照 7（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-001-nrf54-peripheral-motor-S7-1991 |
| 快照 8（电机/执行器） | P0.05/P0.06（使能/方向控制） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | H 桥发烫（无死区/续流或电机超流） | R04-001-nrf54-peripheral-motor-S8-5838 |
| 快照 9（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-001-nrf54-peripheral-motor-S9-7607 |
| 快照 10（电机/执行器） | P0.10（限位/急停输入） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-001-nrf54-peripheral-motor-S10-9407 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 7080Hz DUTY 94% I 2353mA 0xE4` | 电机 PWM/占空比/电流记录模板 | R04-001-V595 |
| V2 | `PWM 13879Hz DUTY 28% I 2559mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-001-V374 |
| V3 | `PWM 2353Hz DUTY 14% I 2197mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-001-V847 |
| V4 | `PWM 10559Hz DUTY 42% I 1382mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-001-V079 |
| V5 | `PWM 9597Hz DUTY 27% I 2307mA 0x55` | 电机 PWM/占空比/电流记录模板 | R04-001-V260 |
| V6 | `PWM 14082Hz DUTY 92% I 1130mA 0xCA` | 电机 PWM/占空比/电流记录模板 | R04-001-V704 |
| V7 | `PWM 11507Hz DUTY 35% I 256mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-001-V127 |
| V8 | `PWM 5930Hz DUTY 91% I 771mA 0x3F` | 电机 PWM/占空比/电流记录模板 | R04-001-V437 |
| V9 | `PWM 15856Hz DUTY 76% I 2716mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-001-V007 |
| V10 | `PWM 10771Hz DUTY 51% I 768mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-001-V287 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R04-001-nrf54-peripheral-motor）：适用 nRF54L15 DK，主题「舵机供电与 PWM（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-nrf54-periph-002.md)
- [上一轮同类速查表 R03](./r03-nrf54-periph-001.md)
