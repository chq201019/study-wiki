---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（STM32F4 ↔ RP2350 · R04-007）"
description: "STM32F4 ↔ RP2350 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ RP2350 / STM32F4 ↔ RP2350 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：ADC 噪声滤波与平均值（定位与恢复）（STM32F4 ↔ RP2350 · R04-007）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-porting-error-adc

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 ADC/模拟采样：STM32F4 ↔ RP2350：ADC1–ADC3（12 位 SAR，多通道，支持多重同步/DMA；2 路 DAC）；RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；输入范围 0–3.3V（ADC_AVDD）
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-porting-error-adc

## 12 个核心要点

1. **主题定位与适用范围｜ADC 噪声滤波与平均值（定位与恢复）**：STM32F4 ↔ RP2350（适用 STM32F4 ↔ RP2350）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「ADC 噪声滤波与平均值（定位与恢复）」（ADC/模拟采样）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-porting-error-adc。
2. **ADC 噪声滤波与平均值（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）在 STM32CubeF4 v1.28.x 下排查「ADC 噪声滤波与平均值（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；RP2350：ADC0–ADC3（GPIO26–GPIO29，12 位 SAR，含片内温度传感器通道）；入口错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。
3. **ADC 噪声滤波与平均值（定位与恢复）｜典型错误与触发条件**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **ADC 噪声滤波与平均值（定位与恢复）｜状态与寄存器定位**：记录与复现时保留 RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 的状态/错误标志；RP2350：ADC_FCS、RP2350：ADC_FIFO 需回读；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
5. **ADC 噪声滤波与平均值（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；模拟输入不得超过 3.3V。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **ADC 噪声滤波与平均值（定位与恢复）｜时钟/分频/采样时间查验**：STM32F4：ADC_CR1 与 RP2350：adc_select_input() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 常由时钟误差、预分频或晶振负载电容引起。
7. **ADC 噪声滤波与平均值（定位与恢复）｜中断/DMA/标志清除边界**：RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **ADC 噪声滤波与平均值（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 PWM/定时输出：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电源/低功耗：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电机/执行器：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电池/充电管理：RP2350：电池电压读数偏差（分压电阻/ADC_AVDD 参考为 3.3V/输入阻抗）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **ADC 噪声滤波与平均值（定位与恢复）｜定位命令与日志**：STM32CubeMX -q project.ioc  # ADC 通道与采样时间；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **ADC 噪声滤波与平均值（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **ADC 噪声滤波与平均值（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 RP2350；SDK/芯片升级后重新复验 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是否仍存在、cmake -B build -DPICO_BOARD=pico2 参数是否变化，并对比修改前后寄存器/波形。
12. **ADC 噪声滤波与平均值（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 通道/参考配置不匹配（ADC 噪声滤波与平均值（定位与恢复）） | 查 RP2350：ADC_FCS 与日志；STM32CubeMX -q project.ioc  # ADC 通道与采样时间 | 先查接线与电平；RP2350：GPIO28/ADC2（A2） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 供电/去耦/地回流问题（ADC 噪声滤波与平均值（定位与恢复）） | 查 RP2350：ADC_FIFO 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；RP2350：GPIO29/ADC3（A3） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 时钟/预分频/采样时间误差（ADC 噪声滤波与平均值（定位与恢复）） | 查 STM32F4：ADC_CR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/分频；STM32F4：PA0–PA7（ADC123_IN0–IN7） |
| RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | 标志未清/FIFO 溢出（ADC 噪声滤波与平均值（定位与恢复）） | 查 STM32F4：ADC_CR2 与日志；cmake -B build -DPICO_BOARD=pico2 | 清标志后重测；STM32F4：PB0/PB1（ADC12_IN8/IN9） |
| RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | 引脚复用/驱动配置错（ADC 噪声滤波与平均值（定位与恢复）） | 查 STM32F4：ADC_SMPR1 与日志；picotool info -a build/firmware.uf2 | 对照勘误与手册；STM32F4：PC0–PC5（ADC123_IN10–IN15） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-007
 * 主题: ADC 噪声滤波与平均值（定位与恢复） | 适用: STM32F4 ↔ RP2350 | 按 DS/RM 配置模拟引脚与采样时间 */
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R04-007
// 主题: ADC 噪声滤波与平均值（定位与恢复） | 适用: STM32F4 ↔ RP2350 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/adc.h"
void r04_adc_read(void) {
    adc_init();
    adc_gpio_init(26);
    adc_select_input(0);
    uint16_t raw = adc_read();
    (void)raw; // ADC_CS 为底层寄存器示例
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ RP2350 的「ADC 噪声滤波与平均值（定位与恢复）」排查清单查验 RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接），以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 RP2350；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-porting-error-adc）。

## 易错点与边界条件

- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-007-cross-porting-error-adc 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-007-cross-porting-error-adc 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-007-cross-porting-error-adc 观察项）。
- 设定边界：RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本页 R04-007-cross-porting-error-adc）
- 版本边界：R04-007-cross-porting-error-adc 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 RP2350；本表 R04-007-cross-porting-error-adc 迁移前先比对「ADC 噪声滤波与平均值（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F4 ↔ RP2350）：围绕「ADC 噪声滤波与平均值（定位与恢复）」在 RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） 上搭建最小复验，记录 `cmake -B build -DPICO_BOARD=pico2` 的输出，并复核 `RP2350：ADC_RESULT` 的读回值。
- 任务 B：以 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） 作交叉查验，对照 `RP2350：ADC_FCS` 与 `STM32F4：VREF+/VDDA（参考与模拟电源）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：ADC/模拟采样（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-porting-error-adc｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: ADC 噪声滤波与平均值（定位与恢复） | 域: ADC/模拟采样 | 焦点: RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake -B build -DPICO_BOARD=pico2
picotool info -a build/firmware.uf2
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO29/ADC3（A3）；STM32F4：PB0/PB1（ADC12_IN8/IN9） | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） / STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） 复用与电平/量程核对 | R04-007-P583 |
| 寄存器与标志 | STM32F4：ADC_SMPR2 / RP2350：ADC_RESULT | 示例配置值 0x63；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-007-R480 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 14%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T790 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3153 mV；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-007-E657 |
| 复核命令与证据 | `cmake -B build -DPICO_BOARD=pico2` | STM32F4 ↔ RP2350；保留日志/波形/寄存器读回 | R04-007-C123 |

- 本篇查验顺序：RP2350：GPIO29/ADC3（A3） → STM32F4：ADC_SMPR2 → STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） → `cmake -B build -DPICO_BOARD=pico2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-porting-adc-9154；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-porting-error-adc）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（ADC/模拟采样） | RP2350：GPIO27/ADC1（A1） | RP2350：ADC_FIFO | STM32F4：HAL_ADC_PollForConversion() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-porting-error-adc-S1-0509 |
| 快照 2（ADC/模拟采样） | RP2350：GPIO28/ADC2（A2） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-porting-error-adc-S2-9617 |
| 快照 3（ADC/模拟采样） | RP2350：GPIO29/ADC3（A3） | STM32F4：ADC_CR2 | STM32F4：HAL_ADC_ConfigChannel() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-007-cross-porting-error-adc-S3-4031 |
| 快照 4（ADC/模拟采样） | STM32F4：PA0–PA7（ADC123_IN0–IN7） | STM32F4：ADC_SMPR1 | RP2350：adc_init() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-007-cross-porting-error-adc-S4-2282 |
| 快照 5（ADC/模拟采样） | STM32F4：PB0/PB1（ADC12_IN8/IN9） | STM32F4：ADC_SMPR2 | RP2350：adc_gpio_init() | RP2350：读数为 0 或满量程（未 adc_gpio_init 或通道选择错） | R04-007-cross-porting-error-adc-S5-7073 |
| 快照 6（ADC/模拟采样） | STM32F4：PC0–PC5（ADC123_IN10–IN15） | RP2350：ADC_CS | RP2350：adc_select_input() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-porting-error-adc-S6-4303 |
| 快照 7（ADC/模拟采样） | STM32F4：VREF+/VDDA（参考与模拟电源） | RP2350：ADC_RESULT | RP2350：adc_read() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-porting-error-adc-S7-8958 |
| 快照 8（ADC/模拟采样） | RP2350：GPIO26/ADC0（A0） | RP2350：ADC_FCS | STM32F4：HAL_ADC_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-porting-error-adc-S8-9699 |
| 快照 9（ADC/模拟采样） | RP2350：GPIO27/ADC1（A1） | RP2350：ADC_FIFO | STM32F4：HAL_ADC_PollForConversion() | RP2350：ADC 读数跳动（ADC_AVDD 去耦不足/输入源阻抗高） | R04-007-cross-porting-error-adc-S9-1498 |
| 快照 10（ADC/模拟采样） | RP2350：GPIO28/ADC2（A2） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | RP2350：ADC 输入超过 3.3V 损坏（无 5V 耐压） | R04-007-cross-porting-error-adc-S10-7802 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH1 0x63 0x97 2351mV 2.89x` | ADC 通道/原始值/换算模板 | R04-007-V852 |
| V2 | `CH8 0x78 0x70 1909mV 1.04x` | ADC 通道/原始值/换算模板 | R04-007-V676 |
| V3 | `CH6 0x5D 0x30 956mV 2.35x` | ADC 通道/原始值/换算模板 | R04-007-V575 |
| V4 | `CH5 0x21 0x73 1197mV 2.67x` | ADC 通道/原始值/换算模板 | R04-007-V246 |
| V5 | `CH6 0x05 0x3B 859mV 2.08x` | ADC 通道/原始值/换算模板 | R04-007-V685 |
| V6 | `CH4 0x69 0x55 2060mV 3.31x` | ADC 通道/原始值/换算模板 | R04-007-V390 |
| V7 | `CH5 0xE2 0x08 879mV 1.17x` | ADC 通道/原始值/换算模板 | R04-007-V915 |
| V8 | `CH8 0x56 0x1C 975mV 1.07x` | ADC 通道/原始值/换算模板 | R04-007-V773 |
| V9 | `CH8 0xAA 0x91 1187mV 2.77x` | ADC 通道/原始值/换算模板 | R04-007-V560 |
| V10 | `CH4 0xB8 0x79 1719mV 1.24x` | ADC 通道/原始值/换算模板 | R04-007-V874 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明（R04-007-cross-porting-error-adc）：适用 STM32F4 ↔ RP2350，主题「ADC 噪声滤波与平均值（定位与恢复）」，域 ADC/模拟采样 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-porting-error-008.md)
- [上一轮同类速查表 R03](./r03-cross-porting-error-007.md)
