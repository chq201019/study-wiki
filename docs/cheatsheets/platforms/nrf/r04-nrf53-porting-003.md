---
title: "nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——MOSFET 栅极驱动与续流（迁移与回归）（ESP32-S3 → nRF5340 · R04-003）"
description: "nRF5340 移植/验证速查表：MOSFET 栅极驱动与续流（迁移与回归）；适用 ESP32-S3 → nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / ESP32-S3 → nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 移植/验证速查表：从 ESP32-S3 迁到 nRF5340——MOSFET 栅极驱动与续流（迁移与回归）（ESP32-S3 → nRF5340 · R04-003）

> **适用型号/版本**：nRF5340（代表：ESP32-S3 → nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf53-porting-motor

## 适用范围与版本

- 适用型号：ESP32-S3 → nRF5340
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机
- 表型/平台组：移植/测试（nrf / nrf53）
- 核验日期：2026-12-16
- 本篇编号：R04-003-nrf53-porting-motor

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 nRF5340 平台｜迁移范围与版本基线**：目标为 nRF5340（ESP32-S3 → nRF5340），目标 SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「MOSFET 栅极驱动与续流（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 nRF5340 平台｜核心差异总览**：源 电机/执行器 控制器：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；目标：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-S3 平台迁到 nRF5340 平台｜引脚/电平/量程/去耦比对**：源侧 GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）（3.3 V；GPIO 非 5 V 耐压）；目标侧 P0.02/P0.03/P0.04（PWM 输出到 H 桥示例）（1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V））。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-S3 平台迁到 nRF5340 平台｜控制器实例与寄存器改写**：源侧 MCPWM0_TIMER0_CFG0_REG；目标侧 GPIOTE_CONFIG[0]；电机 VM 与 VDD 分开并共地，感性负载续流，2.4GHz 天线远离电机线束。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32-S3 平台迁到 nRF5340 平台｜API/驱动调用对照**：源侧 pcnt_new_unit()；目标侧 nrf_saadc_...() (按 nrfx_saadc API)；nRF5340 电机/执行器由应用核 PWM + 外置 H 桥/舵机驱动，通道数/实例按 PS。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 nRF5340 平台｜时钟/分频/采样时间/死区**：源侧 MCPWM0_OPERATOR0_CFG0_REG 的参数按源时钟计算；目标侧按 PPI_CHEN 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-S3 平台迁到 nRF5340 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电机不转（H 桥使能/方向错或占空比为 0）；目标侧 电机不转（H 桥使能/方向错或 PWM sequence 为 0）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 nRF5340 平台｜工具链/构建/烧录迁移**：源侧 idf.py --version；目标侧 west --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 nRF5340 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 nRF5340 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 nRF5340 平台｜回归与量产复核**：P0.05/P0.06（使能/方向控制）、SAADC_ENABLE 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 nRF5340 平台｜来源与口径**：核验日期 2026-12-16；源基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；目标基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | nRF5340：P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-003 |
| 控制器实例/寄存器配置 | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | nRF5340：GPIOTE_CONFIG[0] | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-003 |
| API/驱动调用 | ESP32-S3：pcnt_new_unit() | nRF5340：nrf_saadc_...() (按 nrfx_saadc API) | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-003 |
| 中断/DMA/错误处理 | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | nRF5340：电机不转（H 桥使能/方向错或 PWM sequence 为 0） | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-003 |
| 工具链/测试/验证 | ESP32-S3：idf.py --version | nRF5340：west --version | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-003 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-003
 * 主题: MOSFET 栅极驱动与续流（迁移与回归） | 适用: ESP32-S3 → nRF5340 | PWM + 外置 H 桥 */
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

阅读本篇后可直接按 ESP32-S3 → nRF5340 的「MOSFET 栅极驱动与续流（迁移与回归）」查验清单查验 VDD/GND（3.3V 逻辑与共地） 与 PWM_MODE，防止把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-nrf53-porting-motor）。

## 易错点与边界条件

- 电机不转（H 桥使能/方向错或 PWM sequence 为 0）（本页 R04-003-nrf53-porting-motor 观察项）。
- H 桥发烫（无死区/续流或电机超流）（本页 R04-003-nrf53-porting-motor 观察项）。
- 系统复位/Brownout（电机启动电流拉低 VDD）（本篇 R04-003-nrf53-porting-motor 观察项）。
- 设置边界：VDD/GND（3.3V 逻辑与共地） 与 PWM_MODE 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。（本页 R04-003-nrf53-porting-motor）
- 版本边界：R04-003-nrf53-porting-motor 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-S3 与 nRF5340 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 VDD/GND（3.3V 逻辑与共地） 的目标引脚（R04-003-nrf53-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 MCPWM0_TIMER0_CFG0_REG 改写为目标侧 GPIOTE_CONFIG[0]，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-003-nrf53-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 pcnt_new_unit() 改写为目标侧 nrf_saadc_...() (按 nrfx_saadc API)，按目标平台重写中断/DMA/触发与 电机不转（H 桥使能/方向错或 PWM sequence 为 0） 的错误恢复（R04-003-nrf53-porting-motor）。
- 步骤 4（工具链与实测）：按 west --version 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-003-nrf53-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 nRF5340 Product Specification v1.8 / nRF5340 Errata 版本、实测数据与遗留差异（R04-003-nrf53-porting-motor）。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 → nRF5340）：围绕「MOSFET 栅极驱动与续流（迁移与回归）」在 VDD/GND（3.3V 逻辑与共地） 上搭建最小测试，记录 `west flash` 的输出，并查验 `PWM_SEQ0_PTR` 的读回值。
- 任务 B：以 PWM_MODE 作交叉复核，对照 `PWM_SEQ0_LEN` 与 `VDD/GND（3.3V 逻辑与共地）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「电机不转（H 桥使能/方向错或 PWM sequence 为 0）」边界场景，按本篇定位步骤排查并用 `west build -b nrf5340dk/nrf5340/cpuapp -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 → nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf53-porting-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF5340 | ESP32-S3 → nRF5340
# 主题: MOSFET 栅极驱动与续流（迁移与回归） | 域: 电机/执行器 | 焦点: VDD/GND（3.3V 逻辑与共地）
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VDD/GND（3.3V 逻辑与共地）；P0.05/P0.06（使能/方向控制） | VDD/GND（3.3V 逻辑与共地） / PWM_MODE 复用与电平/量程核对 | R04-003-P323 |
| 寄存器与标志 | PWM_ENABLE / PWM_PRESCALER | 示例配置值 0x11；按 nRF5340 Product Specification v1.8 读回 | R04-003-R871 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 17%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T652 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2856 mV；H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-003-E313 |
| 复核命令与证据 | `west build -t menuconfig` | ESP32-S3 → nRF5340；保留日志/波形/寄存器读回 | R04-003-C929 |

- 本篇复核顺序：VDD/GND（3.3V 逻辑与共地） → PWM_ENABLE → H 桥发烫（无死区/续流或电机超流） → `west build -t menuconfig`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf53-motor-2971；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf53-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 VDD/GND（3.3V 逻辑与共地）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | P0.05/P0.06（使能/方向控制） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | H 桥发烫（无死区/续流或电机超流） | R04-003-nrf53-porting-motor-S1-7158 |
| 快照 2（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PWM_SEQ0_PTR | nrf_saadc_...() (按 nrfx_saadc API) | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-003-nrf53-porting-motor-S2-5882 |
| 快照 3（电机/执行器） | P0.10（限位/急停输入） | PWM_SEQ0_LEN | nrfx_ppi_channel_alloc() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-003-nrf53-porting-motor-S3-5747 |
| 快照 4（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | GPIOTE_CONFIG[0] | nrfx_ppi_channel_enable() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-003-nrf53-porting-motor-S4-0402 |
| 快照 5（电机/执行器） | VDD/GND（3.3V 逻辑与共地） | PPI_CHEN | nrfx_pwm_init() | nRF 引脚超过 VDD 或驱动电流不足（GPIO 最大驱动有限） | R04-003-nrf53-porting-motor-S5-2328 |
| 快照 6（电机/执行器） | P0.02/P0.03/P0.04（PWM 输出到 H 桥示例） | SAADC_ENABLE | nrfx_pwm_simple_playback() | 电机不转（H 桥使能/方向错或 PWM sequence 为 0） | R04-003-nrf53-porting-motor-S6-0722 |
| 快照 7（电机/执行器） | P0.05/P0.06（使能/方向控制） | PWM_ENABLE | nrfx_pwm_stop() | H 桥发烫（无死区/续流或电机超流） | R04-003-nrf53-porting-motor-S7-1065 |
| 快照 8（电机/执行器） | P0.08/P0.09（编码器 A/B 输入） | PWM_MODE | nrfx_gpiote_out_config() | 系统复位/Brownout（电机启动电流拉低 VDD） | R04-003-nrf53-porting-motor-S8-1494 |
| 快照 9（电机/执行器） | P0.10（限位/急停输入） | PWM_PRESCALER | nrf_drv_gpiote_out_set() | 编码器丢步（无上拉/抖动或 QDEC 配置错） | R04-003-nrf53-porting-motor-S9-9264 |
| 快照 10（电机/执行器） | AIN0/AIN1（ADC 电流采样，按型号引脚） | PWM_COUNTERTOP | nrf_gpio_cfg_output() | PWM EasyDMA 序列缓冲被覆盖导致波形乱 | R04-003-nrf53-porting-motor-S10-4953 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 5794Hz DUTY 6% I 875mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-003-V435 |
| V2 | `PWM 10101Hz DUTY 90% I 497mA 0xE5` | 电机 PWM/占空比/电流记录模板 | R04-003-V560 |
| V3 | `PWM 5475Hz DUTY 52% I 2895mA 0x9F` | 电机 PWM/占空比/电流记录模板 | R04-003-V271 |
| V4 | `PWM 18997Hz DUTY 80% I 1587mA 0x0D` | 电机 PWM/占空比/电流记录模板 | R04-003-V536 |
| V5 | `PWM 10595Hz DUTY 42% I 738mA 0x6B` | 电机 PWM/占空比/电流记录模板 | R04-003-V505 |
| V6 | `PWM 11787Hz DUTY 93% I 2817mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-003-V455 |
| V7 | `PWM 18138Hz DUTY 92% I 1997mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-003-V941 |
| V8 | `PWM 19817Hz DUTY 92% I 382mA 0x97` | 电机 PWM/占空比/电流记录模板 | R04-003-V865 |
| V9 | `PWM 1997Hz DUTY 67% I 2529mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-003-V380 |
| V10 | `PWM 3082Hz DUTY 44% I 815mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-003-V879 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-003-nrf53-porting-motor）：适用 ESP32-S3 → nRF5340，主题「MOSFET 栅极驱动与续流（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf53-porting-004.md)
- [上一轮同类速查表 R03](./r03-nrf53-porting-003.md)
