---
title: "跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32F4 ↔ RP2040 · R04-006）"
description: "STM32F4 ↔ RP2040 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）；适用 STM32F4 ↔ RP2040 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RP2040 / STM32F4 ↔ RP2040 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台工具链命令｜STM32F4 ↔ RP2040 错误码速查表：MOSFET 栅极驱动与续流（定位与恢复）（STM32F4 ↔ RP2040 · R04-006）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-cross-toolchain-error-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32F4 ↔ RP2040：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；RP2040：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-006-cross-toolchain-error-motor

## 12 个核心要点

1. **主题定位与适用范围｜MOSFET 栅极驱动与续流（定位与恢复）**：STM32F4 ↔ RP2040（适用 STM32F4 ↔ RP2040）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「MOSFET 栅极驱动与续流（定位与恢复）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-006-cross-toolchain-error-motor。
2. **MOSFET 栅极驱动与续流（定位与恢复）｜错误域与排查总览**：STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）在 STM32CubeF4 v1.28.x 下排查「MOSFET 栅极驱动与续流（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；RP2040：PWM0–PWM7 或 PIO（精确脉冲/编码器）+ 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；入口错误：RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）。
3. **MOSFET 栅极驱动与续流（定位与恢复）｜典型错误与触发条件**：RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **MOSFET 栅极驱动与续流（定位与恢复）｜状态与寄存器定位**：实板测试重点 RP2040：H 桥发烫（无死区/续流或电机电流超限） 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 的状态/错误标志；STM32F4：TIM1_CCR1、RP2040：PWM_CH0_CSR 需回读；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）。
5. **MOSFET 栅极驱动与续流（定位与恢复）｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；电机 VM 与 Pico 3V3 务必分开供电并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **MOSFET 栅极驱动与续流（定位与恢复）｜时钟/分频/采样时间复核**：RP2040：PWM_CH0_CC 与 STM32F4：HAL_TIM_Encoder_Start() 相应的时钟源/分频/量程按数据手册重算；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接） 常由时钟误差、预分频或晶振负载电容引起。
7. **MOSFET 栅极驱动与续流（定位与恢复）｜中断/DMA/标志清除边界**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **MOSFET 栅极驱动与续流（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：RP2040：读数为 0 或满量程（未 adc_gpio_init 或通道选择错）；PWM/定时输出：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电源/低功耗：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）；电池/充电管理：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **MOSFET 栅极驱动与续流（定位与恢复）｜定位命令与日志**：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **MOSFET 栅极驱动与续流（定位与恢复）｜修复步骤（按顺序）**：先查明供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **MOSFET 栅极驱动与续流（定位与恢复）｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 RP2040；SDK/芯片升级后重新复验 RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **MOSFET 栅极驱动与续流（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | 通道/参考配置不匹配（MOSFET 栅极驱动与续流（定位与恢复）） | 查 STM32F4：TIM1_CCR1 与日志；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | 先查接线与电平；STM32F4：PA6/PA7（TIM3_CH1/2） |
| STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 供电/去耦/地回流问题（MOSFET 栅极驱动与续流（定位与恢复）） | 查 RP2040：PWM_CH0_CSR 与日志；STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器 | 回读状态寄存器；RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） |
| STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 时钟/预分频/采样时间误差（MOSFET 栅极驱动与续流（定位与恢复）） | 查 RP2040：PWM_CH0_CC 与日志；arm-none-eabi-gcc --version | 重算时钟/分频；RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） |
| STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 标志未清/FIFO 溢出（MOSFET 栅极驱动与续流（定位与恢复）） | 查 RP2040：PWM_CH0_TOP 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） |
| RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | 引脚复用/驱动配置错（MOSFET 栅极驱动与续流（定位与恢复）） | 查 RP2040：PWM_EN 与日志；cmake -B build -DPICO_BOARD=pico | 对照勘误与手册；RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-006
 * 主题: MOSFET 栅极驱动与续流（定位与恢复） | 适用: STM32F4 ↔ RP2040 | 互补 PWM + 死区 + 刹车 */
#include "stm32f4xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R04-006
// 主题: MOSFET 栅极驱动与续流（定位与恢复） | 适用: STM32F4 ↔ RP2040 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/pwm.h"
void r04_motor_drive(uint16_t level) {
    uint slice = pwm_gpio_to_slice_num(15);
    pwm_config cfg = pwm_get_default_config();
    pwm_config_set_wrap(&cfg, 19999);
    pwm_init(slice, &cfg, true);
    gpio_init(14); gpio_set_dir(14, GPIO_OUT); gpio_put(14, 1);
    pwm_set_gpio_level(15, level);
    // 经外置 H 桥驱动电机；PWM_CH0_CSR 为底层寄存器示例
}
```

## 使用与核验建议

围绕 STM32F4 ↔ RP2040 的「MOSFET 栅极驱动与续流（定位与恢复）」，先在实板或仿真中复验 RP2040：H 桥发烫（无死区/续流或电机电流超限），再对照 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 RP2040；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-cross-toolchain-error-motor）。

## 易错点与边界条件

- RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）（本篇 R04-006-cross-toolchain-error-motor 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-006-cross-toolchain-error-motor 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-006-cross-toolchain-error-motor 观察项）。
- 复现边界：R04-006 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-cross-toolchain-error-motor）
- 版本边界：R04-006-cross-toolchain-error-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RP2040；本表 R04-006-cross-toolchain-error-motor 迁移前先比对「MOSFET 栅极驱动与续流（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RP2040：H 桥发烫（无死区/续流或电机电流超限） 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32F4 ↔ RP2040）：围绕「MOSFET 栅极驱动与续流（定位与恢复）」在 RP2040：H 桥发烫（无死区/续流或电机电流超限） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32F4：TIM1_CCER` 的读回值。
- 任务 B：以 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 作交叉查验，对照 `STM32F4：TIM1_CCR1` 与 `STM32F4：PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落）」边界场景，按本页定位步骤排查并用 `picotool info -a build/firmware.uf2` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-cross-toolchain-error-motor｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: MOSFET 栅极驱动与续流（定位与恢复） | 域: 电机/执行器 | 焦点: RP2040：H 桥发烫（无死区/续流或电机电流超限）
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake -B build -DPICO_BOARD=pico
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2）；RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | RP2040：H 桥发烫（无死区/续流或电机电流超限） / STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 复用与电平/量程核对 | R04-006-P155 |
| 寄存器与标志 | STM32F4：TIM1_CR1 / STM32F4：TIM1_CCER | 示例配置值 0x6C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-006-R757 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 28%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T689 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2908 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-006-E560 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ RP2040；保留日志/波形/寄存器读回 | R04-006-C433 |

- 本表复核顺序：RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） → STM32F4：TIM1_CR1 → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-cross-toolchain-motor-0784；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-cross-toolchain-error-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RP2040：H 桥发烫（无死区/续流或电机电流超限）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-toolchain-error-motor-S1-0705 |
| 快照 2（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-toolchain-error-motor-S2-1069 |
| 快照 3（电机/执行器） | RP2040：GPIO0/GPIO1（PWM 输出到 H 桥 IN1/IN2） | RP2040：PWM_CH0_TOP | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-toolchain-error-motor-S3-6509 |
| 快照 4（电机/执行器） | RP2040：GPIO2/GPIO3（H 桥使能/方向或第二路 PWM） | RP2040：PWM_EN | STM32F4：HAL_TIMEx_PWMN_Start() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-006-cross-toolchain-error-motor-S4-0856 |
| 快照 5（电机/执行器） | RP2040：GPIO6/GPIO7（步进脉冲/方向或舵机） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | RP2040：H 桥发烫（无死区/续流或电机电流超限） | R04-006-cross-toolchain-error-motor-S5-7625 |
| 快照 6（电机/执行器） | RP2040：GPIO14/GPIO15（编码器 A/B 或限位输入） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | RP2040：Pico 复位（电机启动电流从 3V3 取电导致 VSYS/3V3 跌落） | R04-006-cross-toolchain-error-motor-S6-9540 |
| 快照 7（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | RP2040：pwm_set_wrap() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-cross-toolchain-error-motor-S7-9988 |
| 快照 8（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | RP2040：pwm_set_chan_level() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-cross-toolchain-error-motor-S8-1241 |
| 快照 9（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | RP2040：PWM_CH0_CSR | RP2040：pwm_set_enabled() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-cross-toolchain-error-motor-S9-4017 |
| 快照 10（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | RP2040：PWM_CH0_CC | RP2040：gpio_init() | RP2040：电机不转（H 桥使能/方向脚错或占空比为 0） | R04-006-cross-toolchain-error-motor-S10-8506 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 15698Hz DUTY 69% I 472mA 0xAE` | 电机 PWM/占空比/电流记录模板 | R04-006-V525 |
| V2 | `PWM 6984Hz DUTY 37% I 1035mA 0x8B` | 电机 PWM/占空比/电流记录模板 | R04-006-V532 |
| V3 | `PWM 7672Hz DUTY 50% I 2822mA 0x16` | 电机 PWM/占空比/电流记录模板 | R04-006-V176 |
| V4 | `PWM 14435Hz DUTY 37% I 729mA 0x07` | 电机 PWM/占空比/电流记录模板 | R04-006-V843 |
| V5 | `PWM 15622Hz DUTY 74% I 422mA 0x1E` | 电机 PWM/占空比/电流记录模板 | R04-006-V540 |
| V6 | `PWM 9329Hz DUTY 17% I 2238mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-006-V725 |
| V7 | `PWM 13322Hz DUTY 83% I 2456mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-006-V987 |
| V8 | `PWM 12338Hz DUTY 51% I 371mA 0x1A` | 电机 PWM/占空比/电流记录模板 | R04-006-V788 |
| V9 | `PWM 16356Hz DUTY 36% I 2294mA 0x86` | 电机 PWM/占空比/电流记录模板 | R04-006-V564 |
| V10 | `PWM 8271Hz DUTY 89% I 2439mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-006-V113 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明（R04-006-cross-toolchain-error-motor）：适用 STM32F4 ↔ RP2040，主题「MOSFET 栅极驱动与续流（定位与恢复）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-cross-toolchain-error-007.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-error-006.md)
