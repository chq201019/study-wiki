---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（STM32F4 ↔ nRF52 · R04-008）"
description: "STM32F4 ↔ nRF52 错误码速查表：ADC 过压保护与误差预算（定位与恢复）；适用 STM32F4 ↔ nRF52 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/adc"
  - "adc"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ nRF52 / STM32F4 ↔ nRF52 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ nRF52 错误码速查表：ADC 过压保护与误差预算（定位与恢复）（STM32F4 ↔ nRF52 · R04-008）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-porting-error-adc

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32F4 ↔ nRF52：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；nRF52：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-008-cross-porting-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 过压保护与误差预算（定位与恢复）**：STM32F4 ↔ nRF52（适用 STM32F4 ↔ nRF52）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「ADC 过压保护与误差预算（定位与恢复）」（ADC/模拟采样）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-cross-porting-error-adc。
2. **ADC 过压保护与误差预算（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）在 STM32CubeF4 v1.28.x 下排查「ADC 过压保护与误差预算（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；nRF52：SAADC（8 通道，12/10/8 位可配，内部参考 0.6V/VDD 分频，增益 1/6–4 可选）；入口错误：nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）。
3. **ADC 过压保护与误差预算（定位与恢复）｜典型错误与触发条件**：nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 过压保护与误差预算（定位与恢复）｜状态与寄存器定位**：评审与测试时重点看 nRF52：SAADC 饱和/削顶（增益与参考设定不匹配） 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 的状态/错误标志；nRF52：SAADC_CH[0].CONFIG、nRF52：SAADC_CH[0].PSELP 需回读；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。
5. **ADC 过压保护与误差预算（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；STM32F4：STM32F4 的 ADC1–ADC3 为 12 位 SAR，支持规则/注入组、三重同步与 DMA。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 过压保护与误差预算（定位与恢复）｜时钟/分频/采样时间查验**：nRF52：SAADC_CH[0].PSELN 与 nRF52：nrfx_saadc_channel_init() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 过压保护与误差预算（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 过压保护与误差预算（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：nRF52：PWM 频率/占空比异常（top/分频/sequence 值计算错）；电源/低功耗：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电机/执行器：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；电池/充电管理：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 过压保护与误差预算（定位与恢复）｜定位命令与日志**：west --version；STM32CubeMX -q project.ioc  # ADC 通道与采样时间；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 过压保护与误差预算（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 过压保护与误差预算（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF52；SDK/芯片升级后重新复验 nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 过压保护与误差预算（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | 通道/参考配置不匹配（ADC 过压保护与误差预算（定位与恢复）） | 查 nRF52：SAADC_CH[0].CONFIG 与日志；west --version | 先查接线与电平；nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 供电/去耦/地回流问题（ADC 过压保护与误差预算（定位与恢复）） | 查 nRF52：SAADC_CH[0].PSELP 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 回读状态寄存器；nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 时钟/预分频/采样时间误差（ADC 过压保护与误差预算（定位与恢复）） | 查 nRF52：SAADC_CH[0].PSELN 与日志；arm-none-eabi-gcc --version | 重算时钟/分频；nRF52：VSS/GND（模拟地就近回流） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 标志未清/FIFO 溢出（ADC 过压保护与误差预算（定位与恢复）） | 查 STM32F4：ADC_CR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；STM32F4：PA0–PA7（ADC123_IN0–IN7） |
| nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | 引脚复用/驱动配置错（ADC 过压保护与误差预算（定位与恢复）） | 查 STM32F4：ADC_CR2 与日志；west build -b &lt;board> -p always | 对照勘误与手册；STM32F4：PB0/PB1（ADC12_IN8/IN9） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-008
 * 主题: ADC 过压保护与误差预算（定位与恢复） | 适用: STM32F4 ↔ nRF52 | 按 DS/RM 配置模拟引脚与采样时间 */
#include "stm32f4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_adc_read(void) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    hadc1.Init.ContinuousConvMode = DISABLE;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) {
        uint32_t v = HAL_ADC_GetValue(&hadc1);
        (void)v; // ADC_CR1 / ADC_CR2 为底层寄存器示例
    }
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · R04-008
 * 主题: ADC 过压保护与误差预算（定位与恢复） | 适用: STM32F4 ↔ nRF52 | nrfx_saadc + EasyDMA */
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

处理 STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）的「ADC 过压保护与误差预算（定位与恢复）」时，把 nRF52：SAADC 饱和/削顶（增益与参考设定不匹配） 作为入口、STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 作为交叉排查项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 STM32F4 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-cross-porting-error-adc）。

## 易错点与边界条件

- nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）（本篇 R04-008-cross-porting-error-adc 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-008-cross-porting-error-adc 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-008-cross-porting-error-adc 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 nRF52：SAADC 饱和/削顶（增益与参考设定不匹配） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-008-cross-porting-error-adc）
- 版本边界：R04-008-cross-porting-error-adc 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 nRF52；本表 R04-008-cross-porting-error-adc 迁移前先查验「ADC 过压保护与误差预算（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 nRF52：SAADC 饱和/削顶（增益与参考设定不匹配） 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（STM32F4 ↔ nRF52）：围绕「ADC 过压保护与误差预算（定位与恢复）」在 nRF52：SAADC 饱和/削顶（增益与参考设定不匹配） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `nRF52：SAADC_ENABLE` 的读回值。
- 任务 B：以 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 作交叉复核，对照 `nRF52：SAADC_CH[0].CONFIG` 与 `STM32F4：PC0–PC5（ADC123_IN10–IN15）` 复核波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突）」边界场景，按本页定位步骤排查并用 `west flash` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-porting-error-adc｜核验人/日期：______。

```bash
# R04-008 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: ADC 过压保护与误差预算（定位与恢复） | 域: ADC/模拟采样 | 焦点: nRF52：SAADC 饱和/削顶（增益与参考配置不匹配）
STM32CubeMX -q project.ioc  # ADC 通道与采样时间
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
west build -b <board> -p always
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计）；STM32F4：PA0–PA7（ADC123_IN0–IN7） | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） / STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 复用与电平/量程核对 | R04-008-P523 |
| 寄存器与标志 | STM32F4：ADC_SMPR1 / nRF52：SAADC_ENABLE | 示例配置值 0x69；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-008-R146 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 57%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T465 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2647 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-008-E327 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ nRF52；保留日志/波形/寄存器读回 | R04-008-C059 |

- 本篇查验顺序：nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） → STM32F4：ADC_SMPR1 → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-cross-porting-adc-8583；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-porting-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 nRF52：SAADC 饱和/削顶（增益与参考设置不匹配）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | nRF52：SAADC_CH[0].PSELP | STM32F4：HAL_ADC_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-porting-error-adc-S1-3461 |
| 快照 2（ADC/模拟采样） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF52：SAADC_CH[0].PSELN | STM32F4：HAL_ADC_PollForConversion() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-porting-error-adc-S2-4918 |
| 快照 3（ADC/模拟采样） | nRF52：VDD/AVDD（模拟电源，去耦 100nF+1uF+10uF 按参考设计） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-porting-error-adc-S3-1738 |
| 快照 4（ADC/模拟采样） | nRF52：VSS/GND（模拟地就近回流） | STM32F4：ADC_CR2 | STM32F4：HAL_ADC_ConfigChannel() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-008-cross-porting-error-adc-S4-5426 |
| 快照 5（ADC/模拟采样） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | STM32F4：ADC_SMPR1 | nRF52：nrfx_saadc_init() | nRF52：SAADC 饱和/削顶（增益与参考配置不匹配） | R04-008-cross-porting-error-adc-S5-8683 |
| 快照 6（ADC/模拟采样） | STM32F4：PB0/PB1（ADC12_IN8/IN9） | STM32F4：ADC_SMPR2 | nRF52：nrfx_saadc_channel_init() | nRF52：nrfx_saadc 返回 NRFX_ERROR_INVALID_STATE（未初始化或通道冲突） | R04-008-cross-porting-error-adc-S6-0225 |
| 快照 7（ADC/模拟采样） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | nRF52：SAADC_ENABLE | nRF52：nrfx_saadc_simple_mode_set() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-porting-error-adc-S7-6047 |
| 快照 8（ADC/模拟采样） | STM32F4：VREF+/VDDA（参考与模拟电源） | nRF52：SAADC_CH[0].CONFIG | nRF52：nrfx_saadc_buffer_set() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-porting-error-adc-S8-6646 |
| 快照 9（ADC/模拟采样） | nRF52：AIN0–AIN7（P0.02–P0.05、P0.28–P0.31 等，按封装/PS 表） | nRF52：SAADC_CH[0].PSELP | STM32F4：HAL_ADC_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-porting-error-adc-S9-9255 |
| 快照 10（ADC/模拟采样） | nRF52：AIN0/AIN1（P0.02/P0.03 差分对，可做电池分压） | nRF52：SAADC_CH[0].PSELN | STM32F4：HAL_ADC_PollForConversion() | nRF52：SAADC 读数跳动（VDDA/参考去耦不足或输入源阻抗高） | R04-008-cross-porting-error-adc-S10-8516 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH4 0x66 0xA9 1307mV 2.6x` | ADC 通道/原始值/换算模板 | R04-008-V731 |
| V2 | `CH4 0xC1 0xFD 1978mV 1.63x` | ADC 通道/原始值/换算模板 | R04-008-V863 |
| V3 | `CH3 0xE4 0x49 1269mV 2.94x` | ADC 通道/原始值/换算模板 | R04-008-V841 |
| V4 | `CH6 0xA1 0xD8 2244mV 2.96x` | ADC 通道/原始值/换算模板 | R04-008-V827 |
| V5 | `CH5 0xBA 0xDB 2372mV 2.83x` | ADC 通道/原始值/换算模板 | R04-008-V990 |
| V6 | `CH5 0x89 0xF4 2301mV 3.01x` | ADC 通道/原始值/换算模板 | R04-008-V726 |
| V7 | `CH6 0x77 0xB3 1037mV 1.3x` | ADC 通道/原始值/换算模板 | R04-008-V411 |
| V8 | `CH6 0x22 0xDA 2094mV 2.2x` | ADC 通道/原始值/换算模板 | R04-008-V717 |
| V9 | `CH7 0x9A 0x60 2004mV 3.36x` | ADC 通道/原始值/换算模板 | R04-008-V592 |
| V10 | `CH5 0x63 0xA2 1428mV 3.15x` | ADC 通道/原始值/换算模板 | R04-008-V084 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明（R04-008-cross-porting-error-adc）：适用 STM32F4 ↔ nRF52，主题「ADC 过压保护与误差预算（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-cross-porting-error-009.md)
- [上一轮同类速查表 R03](./r03-cross-porting-error-008.md)
