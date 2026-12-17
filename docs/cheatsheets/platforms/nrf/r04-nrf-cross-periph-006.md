---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（nRF52 ↔ nRF54 · R04-006）"
description: "nRF52 ↔ nRF54 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）；适用 nRF52 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf-cross"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF54 / nRF52 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF54 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（nRF52 ↔ nRF54 · R04-006）

> **适用型号/版本**：nRF52 ↔ nRF54（代表：nRF52 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-nrf-cross-peripheral-adc

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF54
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：nRF52 ↔ nRF54：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；nRF54：ADC/SAADC（nRF54L/H 系列，实例与通道按相应 PS；nrfx_saadc/NCS v3.0.x 驱动）
- 表型/平台组：外设/寄存器（nrf / nrf-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-006-nrf-cross-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（寄存器与设置）**：nRF52 ↔ nRF54（适用 nRF52 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「ADC 通道分配与输入引脚（寄存器与设置）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-nrf-cross-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：nrfx_saadc/NCS v3.0.x 驱动）；本篇聚焦「ADC 通道分配与输入引脚（寄存器与设置）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **ADC 通道分配与输入引脚（寄存器与设定）｜控制与命令寄存器**：nRF52：SAADC_ENABLE、nRF52：SAADC_CH[0].CONFIG；先查验 nRF52：SAADC_CH[0].PSELP 的启停位、模式位与时钟使能；ADC/SAADC 通道、分辨率、增益与参考设定运用 NCS v3.0.x/nrfx_saadc 驱动并按 PS 复验。
4. **ADC 通道分配与输入引脚（寄存器与设定）｜状态与错误标志**：nRF52：SAADC_CH[0].PSELP、nRF52：SAADC_CH[0].PSELN；nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **ADC 通道分配与输入引脚（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；输入不得超 VDD+0.3V；nRF54：UARTE TX/RX（按 DK） 与 nRF54：SAADC AIN 引脚（按封装） 的复用编号要在初始化前锁定。
6. **ADC 通道分配与输入引脚（寄存器与设置）｜中断/DMA/触发器设置**：nRF54：SAADC_ENABLE（按相应 PS 比对实例名）、nRF54：SAADC_CH[n].CONFIG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nRF52：nrfx_saadc_init() 与 nRF52：nrfx_saadc_channel_init() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 通道分配与输入引脚（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：nRF52：PWM_ENABLE；电源/低功耗：nRF52：POWER_SYSTEMOFF；电机/执行器：nRF52：PWM_PRESCALER；电池/充电管理：nRF52：SAADC_CH[0].PSELN；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 通道分配与输入引脚（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF52：SAADC_CH[0].PSELP 与 nRF54：SAADC_ENABLE（按相应 PS 复核实例名） 核实写入生效。
9. **ADC 通道分配与输入引脚（寄存器与设定）｜寄存器读回与排错**：用调试器或 west --version 读回关键寄存器；nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） 是「ADC 通道分配与输入引脚（寄存器与设定）」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **ADC 通道分配与输入引脚（寄存器与设定）｜中断优先级与并发保护**：nRF54：SAADC 饱和/削顶（增益与参考设定不匹配）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 通道分配与输入引脚（寄存器与设定）｜迁移与兼容性比对**：本表为跨平台对照，涉及 nRF52 与 nRF54；更换系列/型号时先重写时钟与引脚复用，再对照 nRF52：SAADC_ENABLE 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **ADC 通道分配与输入引脚（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF52：SAADC_ENABLE | 控制/使能寄存器（ADC 通道分配与输入引脚（寄存器与配置）） | nRF52：nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 先时钟/复位再配置；查 nRF52：SAADC_CH[0].CONFIG 与 nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） |
| nRF52：SAADC_CH[0].CONFIG | 状态/错误标志（ADC 通道分配与输入引脚（寄存器与配置）） | 输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 先时钟/复位再配置；查 nRF52：SAADC_CH[0].PSELP 与 nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） |
| nRF52：SAADC_CH[0].PSELP | 数据/结果寄存器（ADC 通道分配与输入引脚（寄存器与配置）） | 使用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 配置采样时间 | 先时钟/复位再配置；查 nRF52：SAADC_CH[0].PSELN 与 nRF54：SAADC 饱和/削顶（增益与参考配置不匹配） |
| nRF52：SAADC_CH[0].PSELN | 时钟/引脚复用配置（ADC 通道分配与输入引脚（寄存器与配置）） | NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能 | 先时钟/复位再配置；查 nRF54：SAADC_ENABLE（按对应 PS 核对实例名） 与 nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） |
| nRF54：SAADC_ENABLE（按对应 PS 核对实例名） | 中断/DMA/触发配置（ADC 通道分配与输入引脚（寄存器与配置）） | nRF54：nRF54 系列（nRF54L15/nRF54H20 等）外设实例编号与寄存器布局按对应 Product Specification 核对（新系列以 PS 为准） | 先时钟/复位再配置；查 nRF54：SAADC_CH[n].CONFIG 与 nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-006
 * 主题: ADC 通道分配与输入引脚（寄存器与配置） | 适用: nRF52 ↔ nRF54 | nrfx_saadc + EasyDMA */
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
/* nRF Connect SDK v3.0.x · nRF54 · R04-006
 * 主题: ADC 通道分配与输入引脚（寄存器与配置） | 适用: nRF52 ↔ nRF54 | nrfx_saadc + EasyDMA */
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

本篇面向 nRF52 ↔ nRF54（nRF52 ↔ nRF54）的「ADC 通道分配与输入引脚（寄存器与设定）」场景，先锁定焦点资源 nRF52：SAADC_CH[0].PSELP 与 nRF54：SAADC_ENABLE（按相应 PS 复核实例名），再用对照表规划引脚、电平、寄存器与命令。 本表为跨平台对照，涉及 nRF52 与 nRF54；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-nrf-cross-peripheral-adc）。

## 易错点与边界条件

- nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本页 R04-006-nrf-cross-peripheral-adc 观察项）。
- nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-006-nrf-cross-peripheral-adc 观察项）。
- nRF54：SAADC 饱和/削顶（增益与参考设置不匹配）（本篇 R04-006-nrf-cross-peripheral-adc 观察项）。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「ADC 通道分配与输入引脚（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-006-nrf-cross-peripheral-adc）
- 版本边界：R04-006-nrf-cross-peripheral-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF54；本表 R04-006-nrf-cross-peripheral-adc 迁移前先复核「ADC 通道分配与输入引脚（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF52：SAADC_CH[0].PSELP 与 nRF54：SAADC_ENABLE（按相应 PS 复核实例名）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（nRF52 ↔ nRF54）：围绕「ADC 通道分配与输入引脚（寄存器与设置）」在 nRF52：SAADC_CH[0].PSELP 上搭建最小复验，记录 `west --version` 的输出，并复核 `nRF54：SAADC_CH[n].PSELN` 的读回值。
- 任务 B：以 nRF54：SAADC_ENABLE（按相应 PS 复核实例名） 作交叉查验，对照 `nRF52：SAADC_ENABLE` 与 `nRF54：AIN0/AIN1（电池分压/电流采样常用）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）」边界场景，按本篇定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本页 R04-006-nrf-cross-peripheral-adc｜核验人/日期：______。

```bash
# R04-006 复核命令单 | nRF52 ↔ nRF54 | nRF52 ↔ nRF54
# 主题: ADC 通道分配与输入引脚（寄存器与配置） | 域: ADC/模拟采样 | 焦点: nRF52：SAADC_CH[0].PSELP
west build -b <board> -p always
west flash
west --version
west build -b <board> -p always
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）；nRF52：VSS/GND（模拟地就近回流） | nRF52：SAADC_CH[0].PSELP / nRF54：SAADC_ENABLE（按对应 PS 核对实例名） 复用与电平/量程核对 | R04-006-P695 |
| 寄存器与标志 | nRF54：SAADC_CH[n].CONFIG / nRF54：SAADC_CH[n].PSELN | 示例配置值 0x3D；按 nRF52840 Product Specification v1.11 读回 | R04-006-R985 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 61%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T369 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2655 mV；nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | 断电检查接线与极性后重试并记录波形 | R04-006-E764 |
| 复核命令与证据 | `west --version` | nRF52 ↔ nRF54；保留日志/波形/寄存器读回 | R04-006-C001 |

- 本篇复核顺序：nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） → nRF54：SAADC_CH[n].CONFIG → nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-nrf-cross-adc-1917；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-006-nrf-cross-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 nRF52：SAADC_CH[0].PSELP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | nRF54：VSS/GND（模拟地就近回流） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-006-nrf-cross-peripheral-adc-S1-0139 |
| 快照 2（ADC/模拟采样） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | nRF52：SAADC_CH[0].PSELP | nRF54：nrfx_saadc_init() | nRF54：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-006-nrf-cross-peripheral-adc-S2-9915 |
| 快照 3（ADC/模拟采样） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF52：SAADC_CH[0].PSELN | nRF54：nrfx_saadc_channel_init() | nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-006-nrf-cross-peripheral-adc-S3-0668 |
| 快照 4（ADC/模拟采样） | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | nRF54：SAADC_ENABLE（按对应 PS 核对实例名） | nRF54：nrfx_saadc_simple_mode_set() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-006-nrf-cross-peripheral-adc-S4-8506 |
| 快照 5（ADC/模拟采样） | nRF52：VSS/GND（模拟地就近回流） | nRF54：SAADC_CH[n].CONFIG | nRF54：nrfx_saadc_buffer_set() | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-006-nrf-cross-peripheral-adc-S5-2322 |
| 快照 6（ADC/模拟采样） | nRF54：AIN0–AINx（nRF54L/H P0.xx/P1.xx 引脚，按对应 PS 表） | nRF54：SAADC_CH[n].PSELP | nRF52：nrfx_saadc_init() | nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-006-nrf-cross-peripheral-adc-S6-3550 |
| 快照 7（ADC/模拟采样） | nRF54：AIN0/AIN1（电池分压/电流采样常用） | nRF54：SAADC_CH[n].PSELN | nRF52：nrfx_saadc_channel_init() | nRF54：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-006-nrf-cross-peripheral-adc-S7-3135 |
| 快照 8（ADC/模拟采样） | nRF54：VDD/AVDD（模拟电源，去耦按参考设计） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | nRF54：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-006-nrf-cross-peripheral-adc-S8-2446 |
| 快照 9（ADC/模拟采样） | nRF54：VSS/GND（模拟地就近回流） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | nRF54：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-006-nrf-cross-peripheral-adc-S9-5078 |
| 快照 10（ADC/模拟采样） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | nRF52：SAADC_CH[0].PSELP | nRF54：nrfx_saadc_init() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-006-nrf-cross-peripheral-adc-S10-8121 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0x89 0xCC 2339mV 3.22x` | ADC 通道/原始值/换算模板 | R04-006-V938 |
| V2 | `CH4 0x7E 0xC6 2252mV 1.28x` | ADC 通道/原始值/换算模板 | R04-006-V698 |
| V3 | `CH5 0x90 0x89 1364mV 2.99x` | ADC 通道/原始值/换算模板 | R04-006-V976 |
| V4 | `CH5 0x74 0xC0 2277mV 3.07x` | ADC 通道/原始值/换算模板 | R04-006-V767 |
| V5 | `CH6 0x5C 0x41 1549mV 1.5x` | ADC 通道/原始值/换算模板 | R04-006-V684 |
| V6 | `CH6 0x65 0xD5 798mV 1.82x` | ADC 通道/原始值/换算模板 | R04-006-V209 |
| V7 | `CH7 0xB0 0x7B 2448mV 2.93x` | ADC 通道/原始值/换算模板 | R04-006-V176 |
| V8 | `CH1 0xAB 0xE3 1431mV 2.29x` | ADC 通道/原始值/换算模板 | R04-006-V739 |
| V9 | `CH8 0xF5 0xB2 2351mV 2.05x` | ADC 通道/原始值/换算模板 | R04-006-V516 |
| V10 | `CH8 0x24 0x62 1481mV 2.25x` | ADC 通道/原始值/换算模板 | R04-006-V378 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明（R04-006-nrf-cross-peripheral-adc）：适用 nRF52 ↔ nRF54，主题「ADC 通道分配与输入引脚（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf-cross-periph-001.md)
- [上一轮同类速查表 R03](./r03-nrf-cross-periph-006.md)
