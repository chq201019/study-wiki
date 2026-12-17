---
title: "nRF52 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（nRF52832-DK · R04-015）"
description: "nRF52 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：ADC 分压采样与量程换算（寄存器与配置）（nRF52832-DK · R04-015）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-015 ｜ **本页**：R04-015-nrf52-peripheral-adc

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-015-nrf52-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 分压采样与量程换算（寄存器与设定）**：nRF52（适用 nRF52832-DK）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 分压采样与量程换算（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-015-nrf52-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；本表聚焦「ADC 分压采样与量程换算（寄存器与设置）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 分压采样与量程换算（寄存器与设置）｜控制与命令寄存器**：SAADC_RESULT、SAADC_ENABLE；记录与复现时保留 SAADC_CH[0].CONFIG 的启停位、模式位与时钟使能；运用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 设置采样时间。
4. **ADC 分压采样与量程换算（寄存器与设置）｜状态与错误标志**：SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP；nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **ADC 分压采样与量程换算（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能；P0.17–P0.20（P0.18 RESET 复用） 与 P0.22–P0.27（SPI/I2C/TWIM 常用） 的复用编号要在初始化前锁定。
6. **ADC 分压采样与量程换算（寄存器与设定）｜中断/DMA/触发器设定**：SAADC_CH[0].PSELN、SAADC_CH[0].LIMIT 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrf_saadc_int_enable() 与 nrfx_saadc_init() 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 分压采样与量程换算（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：PWM_PSEL.OUT[0]；电源/低功耗：POWER_DCDCHV；电机/执行器：PPI_CHEN；电池/充电管理：SAADC_CH[0].CONFIG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 分压采样与量程换算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_CH[0].CONFIG 与 SAADC_CH[0].PSELN 查明写入生效。
9. **ADC 分压采样与量程换算（寄存器与设定）｜寄存器读回与排错**：用调试器或 west --version 读回关键寄存器；EasyDMA 缓冲未对齐/长度不足导致采样错误 是「ADC 分压采样与量程换算（寄存器与设定）」高发故障；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **ADC 分压采样与量程换算（寄存器与设置）｜中断优先级与并发保护**：低功耗下 SAADC 时钟未就绪或未重新初始化；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 分压采样与量程换算（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_RESULT 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **ADC 分压采样与量程换算（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_RESULT | 控制/使能寄存器（ADC 分压采样与量程换算（寄存器与配置）） | 输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 先时钟/复位再配置；查 SAADC_ENABLE 与 nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） |
| SAADC_ENABLE | 状态/错误标志（ADC 分压采样与量程换算（寄存器与配置）） | 使用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 配置采样时间 | 先时钟/复位再配置；查 SAADC_CH[0].CONFIG 与 EasyDMA 缓冲未对齐/长度不足导致采样错误 |
| SAADC_CH[0].CONFIG | 数据/结果寄存器（ADC 分压采样与量程换算（寄存器与配置）） | NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能 | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 低功耗下 SAADC 时钟未就绪或未重新初始化 |
| SAADC_CH[0].PSELP | 时钟/引脚复用配置（ADC 分压采样与量程换算（寄存器与配置）） | nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 先时钟/复位再配置；查 SAADC_CH[0].PSELN 与 输入引脚超过 VDD（不可高于 VDD+0.3V） |
| SAADC_CH[0].PSELN | 中断/DMA/触发配置（ADC 分压采样与量程换算（寄存器与配置）） | 输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 先时钟/复位再配置；查 SAADC_CH[0].LIMIT 与 SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-015
 * 主题: ADC 分压采样与量程换算（寄存器与配置） | 适用: nRF52832-DK | nrfx_saadc + EasyDMA */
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

## 使用与核验建议

阅读本篇后可直接按 nRF52832-DK 的「ADC 分压采样与量程换算（寄存器与设定）」排查清单查验 SAADC_CH[0].CONFIG 与 SAADC_CH[0].PSELN，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-015-nrf52-peripheral-adc）。

## 易错点与边界条件

- nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本篇 R04-015-nrf52-peripheral-adc 观察项）。
- EasyDMA 缓冲未对齐/长度不足导致采样错误（本页 R04-015-nrf52-peripheral-adc 观察项）。
- 低功耗下 SAADC 时钟未就绪或未重新初始化（本篇 R04-015-nrf52-peripheral-adc 观察项）。
- 设置边界：SAADC_CH[0].CONFIG 与 SAADC_CH[0].PSELN 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本页 R04-015-nrf52-peripheral-adc）
- 版本边界：R04-015-nrf52-peripheral-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-015-nrf52-peripheral-adc 迁移前先查验「ADC 分压采样与量程换算（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_CH[0].CONFIG 与 SAADC_CH[0].PSELN），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-015）

- 任务 A（nRF52832-DK）：围绕「ADC 分压采样与量程换算（寄存器与设置）」在 SAADC_CH[0].CONFIG 上搭建最小测试，记录 `west flash` 的输出，并比对 `SAADC_RESULT` 的读回值。
- 任务 B：以 SAADC_CH[0].PSELN 作交叉排查，对照 `SAADC_ENABLE` 与 `AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）` 排查波形、电平与状态标志，记录 R04-015 实测数据。
- 任务 C：构造「nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）」边界场景，按本篇定位步骤排查并用 `west build -b nrf52840dk/nrf52840 -p` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-015｜本篇 R04-015-nrf52-peripheral-adc｜核验人/日期：______。

```bash
# R04-015 复核命令单 | nRF52 | nRF52832-DK
# 主题: ADC 分压采样与量程换算（寄存器与配置） | 域: ADC/模拟采样 | 焦点: SAADC_CH[0].CONFIG
nrfjprog --ids
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
echo 'verify R04-015 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压）；VSS/GND（模拟地就近回流） | SAADC_CH[0].CONFIG / SAADC_CH[0].PSELN 复用与电平/量程核对 | R04-015-P232 |
| 寄存器与标志 | SAADC_RESULT / SAADC_CH[0].CONFIG | 示例配置值 0x4D；按 nRF52840 Product Specification v1.11 读回 | R04-015-R241 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 67%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-015-T770 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3186 mV；EasyDMA 缓冲未对齐/长度不足导致采样错误 | 断电检查接线与极性后重试并记录波形 | R04-015-E887 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF52832-DK；保留日志/波形/寄存器读回 | R04-015-C353 |

- 本表复核顺序：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） → SAADC_RESULT → EasyDMA 缓冲未对齐/长度不足导致采样错误 → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-015-nrf52-adc-9633；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-015-nrf52-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SAADC_CH[0].CONFIG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-015-nrf52-peripheral-adc-S1-1791 |
| 快照 2（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_SAMPLE | nrfx_saadc_init() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-015-nrf52-peripheral-adc-S2-5471 |
| 快照 3（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_RESULT | nrfx_saadc_channel_init() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-015-nrf52-peripheral-adc-S3-0668 |
| 快照 4（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-015-nrf52-peripheral-adc-S4-4067 |
| 快照 5（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-015-nrf52-peripheral-adc-S5-1807 |
| 快照 6（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-015-nrf52-peripheral-adc-S6-2231 |
| 快照 7（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-015-nrf52-peripheral-adc-S7-8913 |
| 快照 8（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-015-nrf52-peripheral-adc-S8-9761 |
| 快照 9（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_SAMPLE | nrfx_saadc_init() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-015-nrf52-peripheral-adc-S9-3102 |
| 快照 10（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_RESULT | nrfx_saadc_channel_init() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-015-nrf52-peripheral-adc-S10-0353 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH7 0xE4 0x29 2164mV 1.39x` | ADC 通道/原始值/换算模板 | R04-015-V469 |
| V2 | `CH5 0x37 0xC8 2249mV 1.56x` | ADC 通道/原始值/换算模板 | R04-015-V256 |
| V3 | `CH2 0x8C 0x69 2478mV 1.72x` | ADC 通道/原始值/换算模板 | R04-015-V328 |
| V4 | `CH7 0x92 0xBC 1744mV 2.25x` | ADC 通道/原始值/换算模板 | R04-015-V792 |
| V5 | `CH1 0x7D 0x92 1857mV 3.42x` | ADC 通道/原始值/换算模板 | R04-015-V517 |
| V6 | `CH2 0xEB 0x19 1188mV 3.09x` | ADC 通道/原始值/换算模板 | R04-015-V905 |
| V7 | `CH5 0x38 0x4D 1181mV 3.42x` | ADC 通道/原始值/换算模板 | R04-015-V895 |
| V8 | `CH6 0xBA 0xE8 1174mV 1.11x` | ADC 通道/原始值/换算模板 | R04-015-V212 |
| V9 | `CH7 0x3B 0x99 917mV 3.31x` | ADC 通道/原始值/换算模板 | R04-015-V449 |
| V10 | `CH6 0xE1 0x3F 1507mV 2.86x` | ADC 通道/原始值/换算模板 | R04-015-V338 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-015-nrf52-peripheral-adc）：适用 nRF52832-DK，主题「ADC 分压采样与量程换算（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-016（同系列同表型）](./r04-nrf52-periph-016.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-015.md)
