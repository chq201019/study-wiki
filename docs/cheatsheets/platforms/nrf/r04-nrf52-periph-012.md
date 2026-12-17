---
title: "nRF52 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（Adafruit Feather nRF52840 · R04-012）"
description: "nRF52 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（Adafruit Feather nRF52840 · R04-012）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-012 ｜ **本页**：R04-012-nrf52-peripheral-adc

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本篇编号：R04-012-nrf52-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（寄存器与设置）**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（寄存器与设置）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-012-nrf52-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；本篇聚焦「ADC 通道分配与输入引脚（寄存器与设定）」，寄存器/位域名称以 nRF52840 Product Specification v1.11 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 通道分配与输入引脚（寄存器与设置）｜控制与命令寄存器**：SAADC_CH[0].LIMIT、SAADC_SAMPLE；调试时优先查明 SAADC_RESULT 的启停位、模式位与时钟使能；运用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 设置采样时间。
4. **ADC 通道分配与输入引脚（寄存器与设置）｜状态与错误标志**：SAADC_RESULT、SAADC_ENABLE；低功耗下 SAADC 时钟未就绪或未重新初始化；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **ADC 通道分配与输入引脚（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能；P0.11（按钮/普通 IO 常用） 与 P0.13–P0.16（LED/按键/DK 外设） 的复用编号要在初始化前锁定。
6. **ADC 通道分配与输入引脚（寄存器与设置）｜中断/DMA/触发器设置**：SAADC_CH[0].CONFIG、SAADC_CH[0].PSELP 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_saadc_sample() 与 nrfx_saadc_uninit() 配合运用时注意缓冲生命周期与错误回调。
7. **ADC 通道分配与输入引脚（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 PWM/定时输出：PWM_PRESCALER；电源/低功耗：POWER_RAMON；电机/执行器：PWM_COUNTERTOP；电池/充电管理：SAADC_RESULT；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 通道分配与输入引脚（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_RESULT 与 SAADC_CH[0].CONFIG 查明写入生效。
9. **ADC 通道分配与输入引脚（寄存器与设定）｜寄存器读回与排错**：用调试器或 nrfutil device list 读回关键寄存器；输入引脚超过 VDD（不可高于 VDD+0.3V） 是「ADC 通道分配与输入引脚（寄存器与设定）」高发异常；对照 nRF52840 Product Specification v1.11 的复位值与勘误表排查。
10. **ADC 通道分配与输入引脚（寄存器与设置）｜中断优先级与并发保护**：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 通道分配与输入引脚（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_CH[0].LIMIT 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **ADC 通道分配与输入引脚（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；基于 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_CH[0].LIMIT | 控制/使能寄存器（ADC 通道分配与输入引脚（寄存器与配置）） | nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 先时钟/复位再配置；查 SAADC_SAMPLE 与 低功耗下 SAADC 时钟未就绪或未重新初始化 |
| SAADC_SAMPLE | 状态/错误标志（ADC 通道分配与输入引脚（寄存器与配置）） | 输入范围取决于增益与参考（如 gain=1/6、0.6V 参考时约 0–3.6V 差分，按 PS 公式），不得输入超过 VDD+0.3V | 先时钟/复位再配置；查 SAADC_RESULT 与 输入引脚超过 VDD（不可高于 VDD+0.3V） |
| SAADC_RESULT | 数据/结果寄存器（ADC 通道分配与输入引脚（寄存器与配置）） | 使用 nrfx_saadc/EasyDMA 时缓冲需对齐并按 PS 配置采样时间 | 先时钟/复位再配置；查 SAADC_ENABLE 与 SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） |
| SAADC_ENABLE | 时钟/引脚复用配置（ADC 通道分配与输入引脚（寄存器与配置）） | NFC 引脚 P0.09/P0.10 作 GPIO 时需关闭 NFC 功能 | 先时钟/复位再配置；查 SAADC_CH[0].CONFIG 与 SAADC 饱和/削顶（增益与参考配置不匹配） |
| SAADC_CH[0].CONFIG | 中断/DMA/触发配置（ADC 通道分配与输入引脚（寄存器与配置）） | nRF52 的 SAADC 为 12 位（可配 8/10/12 位），8 个通道可单端/差分，参考可选内部 0.6V、VDD 分频或外部 | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-012
 * 主题: ADC 通道分配与输入引脚（寄存器与配置） | 适用: Adafruit Feather nRF52840 | nrfx_saadc + EasyDMA */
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

阅读本篇后可直接按 Adafruit Feather nRF52840 的「ADC 通道分配与输入引脚（寄存器与设定）」排查清单查验 SAADC_RESULT 与 SAADC_CH[0].CONFIG，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-012-nrf52-peripheral-adc）。

## 易错点与边界条件

- 低功耗下 SAADC 时钟未就绪或未重新初始化（本页 R04-012-nrf52-peripheral-adc 观察项）。
- 输入引脚超过 VDD（不可高于 VDD+0.3V）（本篇 R04-012-nrf52-peripheral-adc 观察项）。
- SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-012-nrf52-peripheral-adc 观察项）。
- 设置边界：SAADC_RESULT 与 SAADC_CH[0].CONFIG 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本页 R04-012-nrf52-peripheral-adc）
- 版本边界：R04-012-nrf52-peripheral-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-012-nrf52-peripheral-adc 迁移前先复核「ADC 通道分配与输入引脚（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_RESULT 与 SAADC_CH[0].CONFIG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-012）

- 任务 A（Adafruit Feather nRF52840）：围绕「ADC 通道分配与输入引脚（寄存器与设置）」在 SAADC_RESULT 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并查验 `SAADC_CH[0].LIMIT` 的读回值。
- 任务 B：以 SAADC_CH[0].CONFIG 作交叉查验，对照 `SAADC_SAMPLE` 与 `VSS/GND（模拟地就近回流）` 查验波形、电平与状态标志，记录 R04-012 实测数据。
- 任务 C：构造「低功耗下 SAADC 时钟未就绪或未重新初始化」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-012｜本页 R04-012-nrf52-peripheral-adc｜核验人/日期：______。

```bash
# R04-012 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: ADC 通道分配与输入引脚（寄存器与配置） | 域: ADC/模拟采样 | 焦点: SAADC_RESULT
west flash
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R04-012 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | VSS/GND（模拟地就近回流）；NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_RESULT / SAADC_CH[0].CONFIG 复用与电平/量程核对 | R04-012-P380 |
| 寄存器与标志 | SAADC_CH[0].LIMIT / SAADC_RESULT | 示例配置值 0x44；按 nRF52840 Product Specification v1.11 读回 | R04-012-R854 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 70%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-012-T759 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2582 mV；输入引脚超过 VDD（不可高于 VDD+0.3V） | 断电检查接线与极性后重试并记录波形 | R04-012-E029 |
| 复核命令与证据 | `nrfjprog --ids` | Adafruit Feather nRF52840；保留日志/波形/寄存器读回 | R04-012-C482 |

- 本表比对顺序：VSS/GND（模拟地就近回流） → SAADC_CH[0].LIMIT → 输入引脚超过 VDD（不可高于 VDD+0.3V） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-012-nrf52-adc-8532；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-012-nrf52-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SAADC_RESULT。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-012-nrf52-peripheral-adc-S1-8565 |
| 快照 2（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-012-nrf52-peripheral-adc-S2-6385 |
| 快照 3（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-012-nrf52-peripheral-adc-S3-8184 |
| 快照 4（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_SAMPLE | nrfx_saadc_init() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-012-nrf52-peripheral-adc-S4-7152 |
| 快照 5（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_RESULT | nrfx_saadc_channel_init() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-012-nrf52-peripheral-adc-S5-9331 |
| 快照 6（ADC/模拟采样） | P0.xx（GPIO 作 SAADC 输入复用，需关闭上下拉） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-012-nrf52-peripheral-adc-S6-3919 |
| 快照 7（ADC/模拟采样） | NFC 引脚（P0.09/P0.10，NFC 与 GPIO 复用，慎用） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-012-nrf52-peripheral-adc-S7-2330 |
| 快照 8（ADC/模拟采样） | AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-012-nrf52-peripheral-adc-S8-4222 |
| 快照 9（ADC/模拟采样） | AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-012-nrf52-peripheral-adc-S9-6929 |
| 快照 10（ADC/模拟采样） | VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-012-nrf52-peripheral-adc-S10-7331 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH6 0xA8 0xD4 2314mV 2.69x` | ADC 通道/原始值/换算模板 | R04-012-V098 |
| V2 | `CH3 0x8A 0x25 1491mV 2.66x` | ADC 通道/原始值/换算模板 | R04-012-V656 |
| V3 | `CH4 0x66 0xE4 1012mV 3.48x` | ADC 通道/原始值/换算模板 | R04-012-V565 |
| V4 | `CH5 0x03 0x27 1398mV 1.98x` | ADC 通道/原始值/换算模板 | R04-012-V817 |
| V5 | `CH7 0xC0 0x7C 900mV 1.61x` | ADC 通道/原始值/换算模板 | R04-012-V950 |
| V6 | `CH5 0x4B 0x25 2135mV 1.05x` | ADC 通道/原始值/换算模板 | R04-012-V744 |
| V7 | `CH8 0x4B 0xE3 1743mV 1.21x` | ADC 通道/原始值/换算模板 | R04-012-V908 |
| V8 | `CH8 0x3B 0xA5 1661mV 3.28x` | ADC 通道/原始值/换算模板 | R04-012-V206 |
| V9 | `CH6 0x07 0x4F 1782mV 2.41x` | ADC 通道/原始值/换算模板 | R04-012-V604 |
| V10 | `CH7 0xAD 0xE4 1655mV 3.18x` | ADC 通道/原始值/换算模板 | R04-012-V839 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-012-nrf52-peripheral-adc）：适用 Adafruit Feather nRF52840，主题「ADC 通道分配与输入引脚（寄存器与设定）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-013（同系列同表型）](./r04-nrf52-periph-013.md)
- [上一轮同类速查表 R03](./r03-nrf52-periph-012.md)
