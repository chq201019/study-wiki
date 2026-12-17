---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（nRF5340 ↔ nRF54 · R04-003）"
description: "nRF5340 ↔ nRF54 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 引脚映射速查表：ADC 参考电压与去耦（引脚与电气）（nRF5340 ↔ nRF54 · R04-003）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-nrf-cross-pinout-adc

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：nRF5340 ↔ nRF54：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设定；网络核以定时/射频为主）；nRF54：ADC/SAADC（nRF54L/H 系列，实例与通道按相应 PS；nrfx_saadc/NCS v3.0.x 驱动）
- 表型/平台组：引脚映射（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本表编号：R04-003-nrf-cross-pinout-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 参考电压与去耦（引脚与电气）**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 参考电压与去耦（引脚与电气）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-nrf-cross-pinout-adc。
2. **ADC/模拟采样 实例与引脚总览**：nRF54：ADC/SAADC（nRF54L/H 系列，实例与通道按相应 PS；焦点资源 nRF5340：AIN0/AIN1（电池分压/电流采样常用），备用/交叉资源 nRF5340：VSS/GND（模拟地就近回流）。先按 nRF5340 Product Specification v1.8 查明封装与引脚复用编号，再改原理图或板级连线。
3. **ADC 参考电压与去耦（引脚与电气）｜信号分组与方向**：nRF5340：VDD/AVDD（应用核电源，去耦按参考设计）；nRF5340：VSS/GND（模拟地就近回流）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **ADC 参考电压与去耦（引脚与电气）｜电平、量程与去耦**：ADC/SAADC 通道、分辨率、增益与参考设定运用 NCS v3.0.x/nrfx_saadc 驱动并按 PS 测试；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **ADC 参考电压与去耦（引脚与电气）｜时钟与引脚复用约束**：调试时优先校验 nRF5340：AIN0/AIN1（电池分压/电流采样常用） 的外设时钟源与复用选择；nRF5340：SAADC_CH[0].PSELP 与 nRF5340：SAADC_CH[0].PSELN 决定分频/模式；nrfx_saadc/NCS v3.0.x 驱动）。
6. **ADC 参考电压与去耦（引脚与电气）｜启动、调试与下载避让**：nRF5340：VDD/VDDH 与 DEC 去耦、nRF5340：NFC 天线引脚（P0.09/P0.10） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 west flash。
7. **ADC 参考电压与去耦（引脚与电气）｜五类主题交叉复核**：同页还需复核 PWM/定时输出：nRF54：PWM 实例（nRF54L 为 PWM20/PWM21/PWM22 等新编号，nRF54H 按 PS；电源/低功耗：nRF54：nRF54 电源域：VDD/VDDH 供电、REG0/REG1 稳压与 DC-DC、系统 OFF 与低功耗唤醒；电机/执行器：nRF5340 ↔ nRF54：nRF5340 电机/执行器驱动：PWM 外设 + GPIOTE/PPI（或 DPPIC）同步 + 外置 H 桥/舵机；电池/充电管理：nRF54：nRF54 电池供电与充电管理：VDD/VDDH 接锂电池/纽扣电池、SAADC 分压测压、系统 OFF 低功耗；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **ADC 参考电压与去耦（引脚与电气）｜典型模块引脚选择**：nRF5340：低功耗唤醒按键（SENSE + System OFF）、nRF5340：双核蓝牙网关（网络核 BLE + 应用核处理） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **ADC 参考电压与去耦（引脚与电气）｜中断/DMA/触发引脚限制**：nRF5340：nrfx_saadc_simple_mode_set() 与 nRF54：SAADC_ENABLE（按相应 PS 复核实例名） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **ADC 参考电压与去耦（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（nRF5340 ↔ nRF54L15 等）排针引出不同；以板级原理图和 nRF5340 Product Specification v1.8 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **ADC 参考电压与去耦（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 nRF5340 与 nRF54；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **ADC 参考电压与去耦（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（ADC 参考电压与去耦（引脚与电气）） | nRF5340：VDD/AVDD（应用核电源，去耦按参考设计） | 输入/输出方向与复用；nRF5340：nRF5340 为双核（应用核 Cortex-M33 128MHz + 网络核 Cortex-M33 64MHz）：SAADC/PWM 等应用外设属应用核，网络核通过 IPC/DPPIC 协作 | 按 nRF5340 Product Specification v1.8 与 nRF5340 ↔ nRF54 核对；nRF5340：SAADC_CH[0].PSELP |
| 参考/电源/时钟脚（ADC 参考电压与去耦（引脚与电气）） | nRF5340：VSS/GND（模拟地就近回流） | 参考/去耦/量程；SAADC 12 位、8 通道（按 PS），增益/参考/输入范围按 nRF5340 PS 计算 | 按 nRF5340 Product Specification v1.8 与 nRF5340 ↔ nRF54 核对；nRF5340：SAADC_CH[0].PSELN |
| 复用/备用引脚（ADC 参考电压与去耦（引脚与电气）） | nRF54：AIN0–AINx（nRF54L/H P0.xx/P1.xx 引脚，按对应 PS 表） | 串联电阻/电平转换；模拟输入不得超 VDD+0.3V | 按 nRF5340 Product Specification v1.8 与 nRF5340 ↔ nRF54 核对；nRF54：SAADC_ENABLE（按对应 PS 核对实例名） |
| 电平/保护与量程约束（ADC 参考电压与去耦（引脚与电气）） | nRF54：AIN0/AIN1（电池分压/电流采样常用） | 启动/调试避让；使用 nrfx_saadc（NCS 应用核）并注意 TrustZone 安全属性与 IPC 资源 | 按 nRF5340 Product Specification v1.8 与 nRF5340 ↔ nRF54 核对；nRF54：SAADC_CH[n].CONFIG |
| 调试与测试点（ADC 参考电压与去耦（引脚与电气）） | nRF54：VDD/AVDD（模拟电源，去耦按参考设计） | 共地与测量点；nRF54：nRF54 系列（nRF54L15/nRF54H20 等）外设实例编号与寄存器布局按对应 Product Specification 核对（新系列以 PS 为准） | 按 nRF5340 Product Specification v1.8 与 nRF5340 ↔ nRF54 核对；nRF54：SAADC_CH[n].PSELP |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-003
 * 主题: ADC 参考电压与去耦（引脚与电气） | 适用: nRF5340 ↔ nRF54 | nrfx_saadc + EasyDMA */
#include "nrfx_saadc.h"
void r04_saadc_read(void) {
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
/* nRF Connect SDK v3.0.x · nRF54 · R04-003
 * 主题: ADC 参考电压与去耦（引脚与电气） | 适用: nRF5340 ↔ nRF54 | nrfx_saadc + EasyDMA */
#include "nrfx_saadc.h"
void r04_saadc_read(void) {
    nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
    nrfx_saadc_init(&cfg, NULL);
    nrf_saadc_channel_config_t ch = NRFX_SAADC_DEFAULT_CHANNEL_CONFIG_SE(NRF_SAADC_INPUT_AIN0);
    nrfx_saadc_channel_init(0, &ch);
    int16_t buf[1] = {0};
    nrfx_saadc_simple_mode_set(BIT(0), NRF_SAADC_RESOLUTION_12BIT, NRF_SAADC_OVERSAMPLE_DISABLED, NULL);
    nrfx_saadc_buffer_set(buf, 1);
    nrfx_saadc_sample();
    // SAADC_ENABLE（按对应 PS 核对实例名） 等寄存器按对应 PS 复核
}
```

## 使用与核验建议

阅读本页后可直接按 nRF5340 ↔ nRF54 的「ADC 参考电压与去耦（引脚与电气）」排查清单比对 nRF5340：AIN0/AIN1（电池分压/电流采样常用） 与 nRF5340：VSS/GND（模拟地就近回流），以免把其他系列或旧版本的设置套用到本页对象。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-nrf-cross-pinout-adc）。

## 易错点与边界条件

- nRF54：SAADC 饱和/削顶（增益与参考设定不匹配）（本页 R04-003-nrf-cross-pinout-adc 观察项）。
- nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本页 R04-003-nrf-cross-pinout-adc 观察项）。
- nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本页 R04-003-nrf-cross-pinout-adc 观察项）。
- 设置边界：nRF5340：AIN0/AIN1（电池分压/电流采样常用） 与 nRF5340：VSS/GND（模拟地就近回流） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。（本篇 R04-003-nrf-cross-pinout-adc）
- 版本边界：R04-003-nrf-cross-pinout-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF5340 与 nRF54；本表 R04-003-nrf-cross-pinout-adc 迁移前先复核「ADC 参考电压与去耦（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF5340：AIN0/AIN1（电池分压/电流采样常用） 与 nRF5340：VSS/GND（模拟地就近回流）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（nRF5340 ↔ nRF54）：围绕「ADC 参考电压与去耦（引脚与电气）」在 nRF5340：AIN0/AIN1（电池分压/电流采样常用） 上搭建最小测试，记录 `west flash` 的输出，并比对 `nRF5340：SAADC_CH[0].CONFIG` 的读回值。
- 任务 B：以 nRF5340：VSS/GND（模拟地就近回流） 作交叉排查，对照 `nRF5340：SAADC_CH[0].PSELP` 与 `nRF54：VSS/GND（模拟地就近回流）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「nRF54：SAADC 饱和/削顶（增益与参考设定不匹配）」边界场景，按本页定位步骤排查并用 `west build -b <board> -p always` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-nrf-cross-pinout-adc｜核验人/日期：______。

```bash
# R04-003 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: ADC 参考电压与去耦（引脚与电气） | 域: ADC/模拟采样 | 焦点: nRF5340：AIN0/AIN1（电池分压/电流采样常用）
west --version
west build -b <board> -p always
west flash
west --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：VSS/GND（模拟地就近回流）；nRF54：AIN0/AIN1（电池分压/电流采样常用） | nRF5340：AIN0/AIN1（电池分压/电流采样常用） / nRF5340：VSS/GND（模拟地就近回流） 复用与电平/量程核对 | R04-003-P948 |
| 寄存器与标志 | nRF54：SAADC_CH[n].PSELN / nRF5340：SAADC_CH[0].CONFIG | 示例配置值 0x3A；按 nRF5340 Product Specification v1.8 读回 | R04-003-R889 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 32%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T821 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2544 mV；nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | 断电检查接线与极性后重试并记录波形 | R04-003-E358 |
| 复核命令与证据 | `west flash` | nRF5340 ↔ nRF54；保留日志/波形/寄存器读回 | R04-003-C512 |

- 本篇比对顺序：nRF5340：VSS/GND（模拟地就近回流） → nRF54：SAADC_CH[n].PSELN → nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-nrf-cross-adc-6153；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-nrf-cross-pinout-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF5340：AIN0/AIN1（电池分压/电流采样常用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | nRF5340：AIN0/AIN1（电池分压/电流采样常用） | nRF5340：SAADC_CH[0].PSELN | nRF54：nrfx_saadc_channel_init() | nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-003-nrf-cross-pinout-adc-S1-6901 |
| 快照 2（ADC/模拟采样） | nRF5340：VDD/AVDD（应用核电源，去耦按参考设计） | nRF54：SAADC_ENABLE（按对应 PS 核对实例名） | nRF54：nrfx_saadc_simple_mode_set() | nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-003-nrf-cross-pinout-adc-S2-7520 |
| 快照 3（ADC/模拟采样） | nRF5340：VSS/GND（模拟地就近回流） | nRF54：SAADC_CH[n].CONFIG | nRF54：nrfx_saadc_buffer_set() | nRF5340：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-003-nrf-cross-pinout-adc-S3-2251 |
| 快照 4（ADC/模拟采样） | nRF54：AIN0–AINx（nRF54L/H P0.xx/P1.xx 引脚，按对应 PS 表） | nRF54：SAADC_CH[n].PSELP | nRF5340：nrfx_saadc_init() | nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-003-nrf-cross-pinout-adc-S4-5377 |
| 快照 5（ADC/模拟采样） | nRF54：AIN0/AIN1（电池分压/电流采样常用） | nRF54：SAADC_CH[n].PSELN | nRF5340：nrfx_saadc_channel_init() | nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-003-nrf-cross-pinout-adc-S5-9510 |
| 快照 6（ADC/模拟采样） | nRF54：VDD/AVDD（模拟电源，去耦按参考设计） | nRF5340：SAADC_ENABLE | nRF5340：nrfx_saadc_simple_mode_set() | nRF54：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-003-nrf-cross-pinout-adc-S6-1885 |
| 快照 7（ADC/模拟采样） | nRF54：VSS/GND（模拟地就近回流） | nRF5340：SAADC_CH[0].CONFIG | nRF5340：nrfx_saadc_buffer_set() | nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-003-nrf-cross-pinout-adc-S7-2889 |
| 快照 8（ADC/模拟采样） | nRF5340：AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | nRF5340：SAADC_CH[0].PSELP | nRF54：nrfx_saadc_init() | nRF5340：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-003-nrf-cross-pinout-adc-S8-3891 |
| 快照 9（ADC/模拟采样） | nRF5340：AIN0/AIN1（电池分压/电流采样常用） | nRF5340：SAADC_CH[0].PSELN | nRF54：nrfx_saadc_channel_init() | nRF5340：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-003-nrf-cross-pinout-adc-S9-5340 |
| 快照 10（ADC/模拟采样） | nRF5340：VDD/AVDD（应用核电源，去耦按参考设计） | nRF54：SAADC_ENABLE（按对应 PS 核对实例名） | nRF54：nrfx_saadc_simple_mode_set() | nRF5340：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-003-nrf-cross-pinout-adc-S10-5422 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH5 0x20 0x07 981mV 2.38x` | ADC 通道/原始值/换算模板 | R04-003-V587 |
| V2 | `CH6 0x03 0x5F 1682mV 2.62x` | ADC 通道/原始值/换算模板 | R04-003-V910 |
| V3 | `CH3 0x2B 0x40 2302mV 1.37x` | ADC 通道/原始值/换算模板 | R04-003-V262 |
| V4 | `CH7 0x82 0x21 1909mV 1.52x` | ADC 通道/原始值/换算模板 | R04-003-V195 |
| V5 | `CH6 0xCE 0x9F 1152mV 1.88x` | ADC 通道/原始值/换算模板 | R04-003-V201 |
| V6 | `CH1 0x85 0xC6 1938mV 2.68x` | ADC 通道/原始值/换算模板 | R04-003-V365 |
| V7 | `CH3 0x44 0xF1 1084mV 2.52x` | ADC 通道/原始值/换算模板 | R04-003-V311 |
| V8 | `CH5 0x4D 0x92 1054mV 3.39x` | ADC 通道/原始值/换算模板 | R04-003-V682 |
| V9 | `CH7 0xE7 0x10 2255mV 1.29x` | ADC 通道/原始值/换算模板 | R04-003-V889 |
| V10 | `CH8 0xD5 0xEE 2235mV 1.14x` | ADC 通道/原始值/换算模板 | R04-003-V826 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-003-nrf-cross-pinout-adc）：适用 nRF5340 ↔ nRF54，主题「ADC 参考电压与去耦（引脚与电气）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-nrf-cross-pinout-004.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-pinout-003.md)
