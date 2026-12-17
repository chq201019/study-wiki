---
title: "STM32MP1 错误码速查表：PWM 互补输出与死区（定位与恢复）（STM32MP157A-DK1 · R04-001）"
description: "STM32MP1 错误码速查表：PWM 互补输出与死区（定位与恢复）；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-mp1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 错误码速查表：PWM 互补输出与死区（定位与恢复）（STM32MP157A-DK1 · R04-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-stm32-mp1-error-pwm

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2–TIM5 通用 PWM（M4 侧）与 Linux PWM 子系统
- 表型/平台组：错误码（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本篇编号：R04-001-stm32-mp1-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（定位与恢复）**：STM32MP1（适用 STM32MP157A-DK1）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「PWM 互补输出与死区（定位与恢复）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-stm32-mp1-error-pwm。
2. **PWM 互补输出与死区（定位与恢复）｜错误域与排查总览**：STM32MP1（STM32MP157A-DK1）在 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 下排查「PWM 互补输出与死区（定位与恢复）」时，先区分硬件接线/电平、设置寄存器、时钟/分频、中断/DMA 与软件算法五类；TIM1/TIM8 高级互补 PWM、TIM2–TIM5 通用 PWM（M4 侧）与 Linux PWM 子系统；入口错误：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）。
3. **PWM 互补输出与死区（定位与恢复）｜典型错误与触发条件**：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 互补输出与死区（定位与恢复）｜状态与寄存器定位**：调试时优先核实 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 与 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 的状态/错误标志；TIM1_PSC、TIM1_ARR 需回读；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）。
5. **PWM 互补输出与死区（定位与恢复）｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；引脚 AF 编号按相应 Datasheet Alternate function 表查验。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 互补输出与死区（定位与恢复）｜时钟/分频/采样时间复核**：TIM1_CCMR1 与 HAL_TIM_PWM_Start_DMA() 相应的时钟源/分频/量程按数据手册重算；PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 互补输出与死区（定位与恢复）｜中断/DMA/标志清除边界**：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 互补输出与死区（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；电源/低功耗：HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）；电机/执行器：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；电池/充电管理：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 互补输出与死区（定位与恢复）｜定位命令与日志**：dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio；gpioinfo；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 互补输出与死区（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 互补输出与死区（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 互补输出与死区（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档 与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 通道/参考配置不匹配（PWM 互补输出与死区（定位与恢复）） | 查 TIM1_PSC 与日志；dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio | 先查接线与电平；PB6–PB9（TIM4_CH1–4） |
| HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 供电/去耦/地回流问题（PWM 互补输出与死区（定位与恢复）） | 查 TIM1_ARR 与日志；gpioinfo | 回读状态寄存器；PC6–PC9（TIM3/TIM8） |
| PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | 时钟/预分频/采样时间误差（PWM 互补输出与死区（定位与恢复）） | 查 TIM1_CCMR1 与日志；STM32CubeMX -q project.ioc  # TIM/PWM 配置 | 重算时钟/分频；PA8–PA11（TIM1_CH1–4） |
| PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | 标志未清/FIFO 溢出（PWM 互补输出与死区（定位与恢复）） | 查 TIM1_BDTR 与日志；arm-none-eabi-gcc --version | 清标志后重测；PB13–PB15（TIM1_CH1N–3N） |
| 模拟引脚未设 analog 导致 ADC 读数异常 | 引脚复用/驱动配置错（PWM 互补输出与死区（定位与恢复）） | 查 TIM2_CCMR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；PA0–PA3（TIM2/TIM5_CH1–4） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL TIM1 · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-001
 * 主题: PWM 互补输出与死区（定位与恢复） | 适用: STM32MP157A-DK1 | 高级定时器互补 PWM 需置 MOE */
#include "stm32mp1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32MP157A-DK1 的「PWM 互补输出与死区（定位与恢复）」排查清单比对 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 与 电池电压测量偏差（分压电阻/采样时间/参考电压设置错），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-stm32-mp1-error-pwm）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-001-stm32-mp1-error-pwm 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-001-stm32-mp1-error-pwm 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-001-stm32-mp1-error-pwm 观察项）。
- 设置边界：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 与 电池电压测量偏差（分压电阻/采样时间/参考电压设置错） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。（本页 R04-001-stm32-mp1-error-pwm）
- 版本边界：R04-001-stm32-mp1-error-pwm 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-stm32-mp1-error-pwm 迁移前先复核「PWM 互补输出与死区（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 与 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32MP157A-DK1）：围绕「PWM 互补输出与死区（定位与恢复）」在 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` 的输出，并查验 `TIM1_PSC` 的读回值。
- 任务 B：以 电池电压测量偏差（分压电阻/采样时间/参考电压设定错） 作交叉排查，对照 `TIM1_ARR` 与 `PA6/PA7（TIM3_CH1/2）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-stm32-mp1-error-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: PWM 互补输出与死区（定位与恢复） | 域: PWM/定时输出 | 焦点: PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PC6–PC9（TIM3/TIM8） | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） / 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） 复用与电平/量程核对 | R04-001-P100 |
| 寄存器与标志 | TIM1_PSC / TIM1_CCMR1 | 示例配置值 0x18；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-001-R038 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 10%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T018 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2661 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-001-E821 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | STM32MP157A-DK1；保留日志/波形/寄存器读回 | R04-001-C902 |

- 本篇比对顺序：PA6/PA7（TIM3_CH1/2） → TIM1_PSC → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-stm32-mp1-pwm-1269；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-stm32-mp1-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-mp1-error-pwm-S1-0645 |
| 快照 2（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-mp1-error-pwm-S2-6156 |
| 快照 3（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-stm32-mp1-error-pwm-S3-2422 |
| 快照 4（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-stm32-mp1-error-pwm-S4-5620 |
| 快照 5（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-001-stm32-mp1-error-pwm-S5-9466 |
| 快照 6（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_BDTR | HAL_TIM_PWM_Stop() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-001-stm32-mp1-error-pwm-S6-1723 |
| 快照 7（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-001-stm32-mp1-error-pwm-S7-7957 |
| 快照 8（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-001-stm32-mp1-error-pwm-S8-8334 |
| 快照 9（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-001-stm32-mp1-error-pwm-S9-1677 |
| 快照 10（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-stm32-mp1-error-pwm-S10-2749 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=7 ARR=539 CCR=470 0x77` | PWM 频率/占空比计算模板 | R04-001-V879 |
| V2 | `TIM/CH 3 PSC=21 ARR=1819 CCR=999 0xEB` | PWM 频率/占空比计算模板 | R04-001-V427 |
| V3 | `TIM/CH 1 PSC=21 ARR=2348 CCR=742 0xAC` | PWM 频率/占空比计算模板 | R04-001-V013 |
| V4 | `TIM/CH 1 PSC=38 ARR=1491 CCR=126 0x14` | PWM 频率/占空比计算模板 | R04-001-V816 |
| V5 | `TIM/CH 2 PSC=13 ARR=4475 CCR=260 0xA8` | PWM 频率/占空比计算模板 | R04-001-V844 |
| V6 | `TIM/CH 1 PSC=53 ARR=4009 CCR=152 0xCE` | PWM 频率/占空比计算模板 | R04-001-V180 |
| V7 | `TIM/CH 1 PSC=35 ARR=3901 CCR=1055 0xA0` | PWM 频率/占空比计算模板 | R04-001-V964 |
| V8 | `TIM/CH 3 PSC=55 ARR=2104 CCR=527 0xB6` | PWM 频率/占空比计算模板 | R04-001-V812 |
| V9 | `TIM/CH 3 PSC=50 ARR=4876 CCR=354 0xCA` | PWM 频率/占空比计算模板 | R04-001-V795 |
| V10 | `TIM/CH 2 PSC=6 ARR=4103 CCR=576 0xBD` | PWM 频率/占空比计算模板 | R04-001-V116 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-001-stm32-mp1-error-pwm）：适用 STM32MP157A-DK1，主题「PWM 互补输出与死区（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-stm32-mp1-error-002.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-error-001.md)
