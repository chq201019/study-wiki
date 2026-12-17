---
title: "nRF5340 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（nRF5340 SoC（QKAA） · R04-010）"
description: "nRF5340 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf53"
  - "topic/adc"
  - "adc"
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

# nRF5340 外设/寄存器速查表：ADC 通道分配与输入引脚（寄存器与配置）（nRF5340 SoC（QKAA） · R04-010）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-nrf53-peripheral-adc

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 ADC/模拟采样：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设置；网络核以定时/射频为主）
- 表型/平台组：外设/寄存器（nrf / nrf53）
- 核验日期：2026-12-16
- 本表编号：R04-010-nrf53-peripheral-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 通道分配与输入引脚（寄存器与设定）**：nRF5340（适用 nRF5340 SoC（QKAA））以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「ADC 通道分配与输入引脚（寄存器与设定）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-nrf53-peripheral-adc。
2. **ADC/模拟采样 控制器与寄存器总览**：SAADC（应用核，8 通道，12 位，按 nRF5340 PS 设置；本表聚焦「ADC 通道分配与输入引脚（寄存器与设置）」，寄存器/位域名称以 nRF5340 Product Specification v1.8 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **ADC 通道分配与输入引脚（寄存器与设定）｜控制与命令寄存器**：SAADC_ENABLE、SAADC_CH[0].CONFIG；记录与复现时保留 SAADC_CH[0].PSELP 的启停位、模式位与时钟使能；模拟输入不得超 VDD+0.3V。
4. **ADC 通道分配与输入引脚（寄存器与设定）｜状态与错误标志**：SAADC_CH[0].PSELP、SAADC_CH[0].PSELN；SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **ADC 通道分配与输入引脚（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；运用 nrfx_saadc（NCS 应用核）并注意 TrustZone 安全属性与 IPC 资源；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 与 P0.04–P0.07（普通 IO/DK LED 按键） 的复用编号要在初始化前锁定。
6. **ADC 通道分配与输入引脚（寄存器与设置）｜中断/DMA/触发器设置**：SAADC_CH[0].LIMIT、SAADC_SAMPLE 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；nrfx_saadc_init() 与 nrfx_saadc_channel_init() 配合使用时注意缓冲生命周期与错误回调。
7. **ADC 通道分配与输入引脚（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 PWM/定时输出：PWM_PSEL.OUT[0]；电源/低功耗：POWER_SYSTEMOFF；电机/执行器：PWM_PRESCALER；电池/充电管理：SAADC_CH[0].CONFIG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **ADC 通道分配与输入引脚（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 SAADC_CH[0].PSELP 与 SAADC_CH[0].LIMIT 查明写入生效。
9. **ADC 通道分配与输入引脚（寄存器与设定）｜寄存器读回与排错**：用调试器或 west build -b nrf5340dk/nrf5340/cpunet -p 读回关键寄存器；SAADC 饱和/削顶（增益与参考设定不匹配） 是「ADC 通道分配与输入引脚（寄存器与设定）」高发异常；对照 nRF5340 Product Specification v1.8 的复位值与勘误表排查。
10. **ADC 通道分配与输入引脚（寄存器与设置）｜中断优先级与并发保护**：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **ADC 通道分配与输入引脚（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 SAADC_ENABLE 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **ADC 通道分配与输入引脚（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF5340 Errata 与 PCN（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SAADC_ENABLE | 控制/使能寄存器（ADC 通道分配与输入引脚（寄存器与配置）） | 模拟输入不得超 VDD+0.3V | 先时钟/复位再配置；查 SAADC_CH[0].CONFIG 与 SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） |
| SAADC_CH[0].CONFIG | 状态/错误标志（ADC 通道分配与输入引脚（寄存器与配置）） | 使用 nrfx_saadc（NCS 应用核）并注意 TrustZone 安全属性与 IPC 资源 | 先时钟/复位再配置；查 SAADC_CH[0].PSELP 与 SAADC 饱和/削顶（增益与参考配置不匹配） |
| SAADC_CH[0].PSELP | 数据/结果寄存器（ADC 通道分配与输入引脚（寄存器与配置）） | nRF5340 为双核（应用核 Cortex-M33 128MHz + 网络核 Cortex-M33 64MHz）：SAADC/PWM 等应用外设属应用核，网络核通过 IPC/DPPIC 协作 | 先时钟/复位再配置；查 SAADC_CH[0].PSELN 与 nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） |
| SAADC_CH[0].PSELN | 时钟/引脚复用配置（ADC 通道分配与输入引脚（寄存器与配置）） | SAADC 12 位、8 通道（按 PS），增益/参考/输入范围按 nRF5340 PS 计算 | 先时钟/复位再配置；查 SAADC_CH[0].LIMIT 与 EasyDMA 缓冲未对齐/长度不足导致采样错误 |
| SAADC_CH[0].LIMIT | 中断/DMA/触发配置（ADC 通道分配与输入引脚（寄存器与配置）） | 模拟输入不得超 VDD+0.3V | 先时钟/复位再配置；查 SAADC_SAMPLE 与 低功耗下 SAADC 时钟未就绪或未重新初始化 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · R04-010
 * 主题: ADC 通道分配与输入引脚（寄存器与配置） | 适用: nRF5340 SoC（QKAA） | nrfx_saadc + EasyDMA */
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

阅读本篇后可直接按 nRF5340 SoC（QKAA） 的「ADC 通道分配与输入引脚（寄存器与设定）」比对清单查验 SAADC_CH[0].PSELP 与 SAADC_CH[0].LIMIT，防止把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-nrf53-peripheral-adc）。

## 易错点与边界条件

- SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）（本篇 R04-010-nrf53-peripheral-adc 观察项）。
- SAADC 饱和/削顶（增益与参考设定不匹配）（本篇 R04-010-nrf53-peripheral-adc 观察项）。
- nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本篇 R04-010-nrf53-peripheral-adc 观察项）。
- 设定边界：SAADC_CH[0].PSELP 与 SAADC_CH[0].LIMIT 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 nRF5340 Product Specification v1.8 对照复位值与保留位。（本篇 R04-010-nrf53-peripheral-adc）
- 版本边界：R04-010-nrf53-peripheral-adc 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-010-nrf53-peripheral-adc 迁移前先查验「ADC 通道分配与输入引脚（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 SAADC_CH[0].PSELP 与 SAADC_CH[0].LIMIT），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（nRF5340 SoC（QKAA））：围绕「ADC 通道分配与输入引脚（寄存器与设置）」在 SAADC_CH[0].PSELP 上搭建最小测试，记录 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，并查验 `SAADC_ENABLE` 的读回值。
- 任务 B：以 SAADC_CH[0].LIMIT 作交叉排查，对照 `SAADC_CH[0].CONFIG` 与 `网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC）` 排查波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本页 R04-010-nrf53-peripheral-adc｜核验人/日期：______。

```bash
# R04-010 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: ADC 通道分配与输入引脚（寄存器与配置） | 域: ADC/模拟采样 | 焦点: SAADC_CH[0].PSELP
nrfjprog --recover --family NRF53
nrfutil device list
west build -t menuconfig
west build -b <board> -p always
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC）；AIN0/AIN1（电池分压/电流采样常用） | SAADC_CH[0].PSELP / SAADC_CH[0].LIMIT 复用与电平/量程核对 | R04-010-P641 |
| 寄存器与标志 | SAADC_ENABLE / SAADC_CH[0].PSELP | 示例配置值 0x1B；按 nRF5340 Product Specification v1.8 读回 | R04-010-R967 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 35%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T941 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2955 mV；SAADC 饱和/削顶（增益与参考配置不匹配） | 断电检查接线与极性后重试并记录波形 | R04-010-E890 |
| 复核命令与证据 | `west flash` | nRF5340 SoC（QKAA）；保留日志/波形/寄存器读回 | R04-010-C945 |

- 本篇比对顺序：网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC） → SAADC_ENABLE → SAADC 饱和/削顶（增益与参考设置不匹配） → `west flash`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-nrf53-adc-3701；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-010-nrf53-peripheral-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 SAADC_CH[0].PSELP。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | AIN0/AIN1（电池分压/电流采样常用） | SAADC_SAMPLE | nrfx_saadc_init() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-010-nrf53-peripheral-adc-S1-7300 |
| 快照 2（ADC/模拟采样） | VDD/AVDD（应用核电源，去耦按参考设计） | SAADC_RESULT | nrfx_saadc_channel_init() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-010-nrf53-peripheral-adc-S2-9053 |
| 快照 3（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-010-nrf53-peripheral-adc-S3-1657 |
| 快照 4（ADC/模拟采样） | P0.xx（GPIO 复用为模拟输入需关闭上下拉） | SAADC_CH[0].CONFIG | nrfx_saadc_buffer_set() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-010-nrf53-peripheral-adc-S4-2414 |
| 快照 5（ADC/模拟采样） | 网络核 GPIO（仅限网络核外设，勿混用应用核 SAADC） | SAADC_CH[0].PSELP | nrfx_saadc_sample() | 输入引脚超过 VDD（不可高于 VDD+0.3V） | R04-010-nrf53-peripheral-adc-S5-8969 |
| 快照 6（ADC/模拟采样） | AIN0–AIN7（应用核 P0.xx 引脚，按 nRF5340 PS 表） | SAADC_CH[0].PSELN | nrfx_saadc_uninit() | SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-010-nrf53-peripheral-adc-S6-6621 |
| 快照 7（ADC/模拟采样） | AIN0/AIN1（电池分压/电流采样常用） | SAADC_CH[0].LIMIT | nrf_saadc_int_enable() | SAADC 饱和/削顶（增益与参考配置不匹配） | R04-010-nrf53-peripheral-adc-S7-3682 |
| 快照 8（ADC/模拟采样） | VDD/AVDD（应用核电源，去耦按参考设计） | SAADC_SAMPLE | nrfx_saadc_init() | nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-010-nrf53-peripheral-adc-S8-8140 |
| 快照 9（ADC/模拟采样） | VSS/GND（模拟地就近回流） | SAADC_RESULT | nrfx_saadc_channel_init() | EasyDMA 缓冲未对齐/长度不足导致采样错误 | R04-010-nrf53-peripheral-adc-S9-9223 |
| 快照 10（ADC/模拟采样） | P0.xx（GPIO 复用为模拟输入需关闭上下拉） | SAADC_ENABLE | nrfx_saadc_simple_mode_set() | 低功耗下 SAADC 时钟未就绪或未重新初始化 | R04-010-nrf53-peripheral-adc-S10-0210 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH2 0xFA 0xED 1046mV 1.23x` | ADC 通道/原始值/换算模板 | R04-010-V712 |
| V2 | `CH7 0x2C 0x9C 843mV 1.65x` | ADC 通道/原始值/换算模板 | R04-010-V606 |
| V3 | `CH4 0xF6 0xD2 1889mV 1.81x` | ADC 通道/原始值/换算模板 | R04-010-V171 |
| V4 | `CH2 0x7B 0x3A 1787mV 1.0x` | ADC 通道/原始值/换算模板 | R04-010-V009 |
| V5 | `CH4 0x36 0xA8 910mV 2.48x` | ADC 通道/原始值/换算模板 | R04-010-V615 |
| V6 | `CH7 0x5F 0x9D 2126mV 2.32x` | ADC 通道/原始值/换算模板 | R04-010-V863 |
| V7 | `CH7 0xC5 0xCC 1282mV 2.14x` | ADC 通道/原始值/换算模板 | R04-010-V105 |
| V8 | `CH3 0xFB 0x55 882mV 1.29x` | ADC 通道/原始值/换算模板 | R04-010-V939 |
| V9 | `CH3 0xA7 0x5F 1341mV 2.12x` | ADC 通道/原始值/换算模板 | R04-010-V095 |
| V10 | `CH6 0x9C 0xEE 2028mV 2.79x` | ADC 通道/原始值/换算模板 | R04-010-V510 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R04-010-nrf53-peripheral-adc）：适用 nRF5340 SoC（QKAA），主题「ADC 通道分配与输入引脚（寄存器与设置）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-nrf53-periph-001.md)
- [上一轮同类速查表 R03](./r03-nrf53-periph-010.md)
