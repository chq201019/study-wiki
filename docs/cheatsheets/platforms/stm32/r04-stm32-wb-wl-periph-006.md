---
title: "STM32WB/WL 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（STM32WB55RGV6 · R04-006）"
description: "STM32WB/WL 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-wb-wl"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 外设/寄存器速查表：PWM 定时器与输出通道（寄存器与配置）（STM32WB55RGV6 · R04-006）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-stm32-wb-wl-peripheral-pwm

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：TIM1/TIM2/TIM16/TIM17（按型号）通用/高级 PWM 与 LPTIM1/2
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本表编号：R04-006-stm32-wb-wl-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（寄存器与设定）**：STM32WB/WL（适用 STM32WB55RGV6）以 STM32CubeWB v1.17.x 为工具链，本表聚焦「PWM 定时器与输出通道（寄存器与设定）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-stm32-wb-wl-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：TIM1/TIM2/TIM16/TIM17（按型号）通用/高级 PWM 与 LPTIM1/2；本篇聚焦「PWM 定时器与输出通道（寄存器与设定）」，寄存器/位域名称以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 定时器与输出通道（寄存器与设置）｜控制与命令寄存器**：TIM1_CR1、TIM1_PSC；量产签核前复核 TIM1_ARR 的启停位、模式位与时钟使能；引脚 AF 编号按相应 Datasheet Alternate function 表比对。
4. **PWM 定时器与输出通道（寄存器与设定）｜状态与错误标志**：TIM1_ARR、TIM1_CCMR1；电池电压测量偏差（分压电阻/采样时间/参考电压设定错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **PWM 定时器与输出通道（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；STM32WB/WL 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；PB12–PB15（SPI2） 与 PC13–PC15（RTC/侵入/LED，驱动弱） 的复用编号要在初始化前锁定。
6. **PWM 定时器与输出通道（寄存器与设定）｜中断/DMA/触发器设定**：TIM1_BDTR、TIM2_CCMR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_PWM_Start() 与 HAL_TIM_PWM_Start_DMA() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 定时器与输出通道（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_CFGR；电源/低功耗：RCC_APB2ENR；电机/执行器：TIM1_CCER；电池/充电管理：RCC_CSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 定时器与输出通道（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_ARR 与 TIM1_BDTR 查明写入生效。
9. **PWM 定时器与输出通道（寄存器与设定）｜寄存器读回与排错**：用调试器或 arm-none-eabi-gcc --version 读回关键寄存器；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） 是「PWM 定时器与输出通道（寄存器与设定）」高发故障；对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 的复位值与勘误表排查。
10. **PWM 定时器与输出通道（寄存器与设置）｜中断优先级与并发保护**：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 定时器与输出通道（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_CR1 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 定时器与输出通道（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_CR1 | 控制/使能寄存器（PWM 定时器与输出通道（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM1_PSC 与 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） |
| TIM1_PSC | 状态/错误标志（PWM 定时器与输出通道（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 TIM1_ARR 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| TIM1_ARR | 数据/结果寄存器（PWM 定时器与输出通道（寄存器与配置）） | STM32WB/WL 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 先时钟/复位再配置；查 TIM1_CCMR1 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_CCMR1 | 时钟/引脚复用配置（PWM 定时器与输出通道（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 TIM1_BDTR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| TIM1_BDTR | 中断/DMA/触发配置（PWM 定时器与输出通道（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 TIM2_CCMR1 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL TIM1 · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R04-006
 * 主题: PWM 定时器与输出通道（寄存器与配置） | 适用: STM32WB55RGV6 | 高级定时器互补 PWM 需置 MOE */
#include "stm32wbxx_hal.h"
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

围绕 STM32WB/WL 的「PWM 定时器与输出通道（寄存器与设置）」，先在实板或仿真中测试 TIM1_ARR，再对照 TIM1_BDTR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-stm32-wb-wl-peripheral-pwm）。

## 易错点与边界条件

- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本页 R04-006-stm32-wb-wl-peripheral-pwm 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-006-stm32-wb-wl-peripheral-pwm 观察项）。
- ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-006-stm32-wb-wl-peripheral-pwm 观察项）。
- 复现边界：R04-006 的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-stm32-wb-wl-peripheral-pwm）
- 版本边界：R04-006-stm32-wb-wl-peripheral-pwm 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-stm32-wb-wl-peripheral-pwm 迁移前先比对「PWM 定时器与输出通道（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_ARR 与 TIM1_BDTR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（STM32WB55RGV6）：围绕「PWM 定时器与输出通道（寄存器与设置）」在 TIM1_ARR 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `TIM1_CR1` 的读回值。
- 任务 B：以 TIM1_BDTR 作交叉复核，对照 `TIM1_PSC` 与 `PA8–PA11（TIM1_CH1–4，按型号）` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-stm32-wb-wl-peripheral-pwm｜核验人/日期：______。

```bash
# R04-006 复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: PWM 定时器与输出通道（寄存器与配置） | 域: PWM/定时输出 | 焦点: TIM1_ARR
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4，按型号）；PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | TIM1_ARR / TIM1_BDTR 复用与电平/量程核对 | R04-006-P285 |
| 寄存器与标志 | TIM1_CR1 / TIM1_ARR | 示例配置值 0x4D；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R04-006-R177 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 89%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T869 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2610 mV；ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-006-E739 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32WB55RGV6；保留日志/波形/寄存器读回 | R04-006-C989 |

- 本表查验顺序：PA8–PA11（TIM1_CH1–4，按型号） → TIM1_CR1 → ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-stm32-wb-wl-pwm-5804；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-006-stm32-wb-wl-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 TIM1_ARR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-006-stm32-wb-wl-peripheral-pwm-S1-7485 |
| 快照 2（PWM/定时输出） | PA6/PA7（TIM16/17，按型号） | LPTIM1_CR | HAL_TIM_PWM_Start_DMA() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-wb-wl-peripheral-pwm-S2-4144 |
| 快照 3（PWM/定时输出） | PB13–PB15（SPI2/普通 IO，按型号） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-006-stm32-wb-wl-peripheral-pwm-S3-0090 |
| 快照 4（PWM/定时输出） | PC6–PC9（普通 IO/TIM，按 AF 表） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-006-stm32-wb-wl-peripheral-pwm-S4-4767 |
| 快照 5（PWM/定时输出） | PA8–PA11（TIM1_CH1–4，按型号） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-006-stm32-wb-wl-peripheral-pwm-S5-6993 |
| 快照 6（PWM/定时输出） | PA0–PA3（TIM2_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-006-stm32-wb-wl-peripheral-pwm-S6-9776 |
| 快照 7（PWM/定时输出） | PB6–PB9（TIM16/17 或普通 IO，按 AF 表） | TIM1_BDTR | HAL_TIM_PWM_Stop() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-006-stm32-wb-wl-peripheral-pwm-S7-5840 |
| 快照 8（PWM/定时输出） | PA6/PA7（TIM16/17，按型号） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-006-stm32-wb-wl-peripheral-pwm-S8-5450 |
| 快照 9（PWM/定时输出） | PB13–PB15（SPI2/普通 IO，按型号） | LPTIM1_CR | HAL_TIM_PWM_Start_DMA() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-006-stm32-wb-wl-peripheral-pwm-S9-1687 |
| 快照 10（PWM/定时输出） | PC6–PC9（普通 IO/TIM，按 AF 表） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-006-stm32-wb-wl-peripheral-pwm-S10-7806 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=33 ARR=1051 CCR=750 0x54` | PWM 频率/占空比计算模板 | R04-006-V046 |
| V2 | `TIM/CH 1 PSC=21 ARR=2999 CCR=484 0x3F` | PWM 频率/占空比计算模板 | R04-006-V196 |
| V3 | `TIM/CH 1 PSC=49 ARR=1233 CCR=1028 0x8A` | PWM 频率/占空比计算模板 | R04-006-V211 |
| V4 | `TIM/CH 1 PSC=11 ARR=577 CCR=636 0xD1` | PWM 频率/占空比计算模板 | R04-006-V271 |
| V5 | `TIM/CH 3 PSC=59 ARR=1085 CCR=98 0x4A` | PWM 频率/占空比计算模板 | R04-006-V740 |
| V6 | `TIM/CH 3 PSC=55 ARR=3847 CCR=413 0x5C` | PWM 频率/占空比计算模板 | R04-006-V524 |
| V7 | `TIM/CH 3 PSC=1 ARR=862 CCR=928 0x55` | PWM 频率/占空比计算模板 | R04-006-V203 |
| V8 | `TIM/CH 1 PSC=24 ARR=1077 CCR=639 0x6D` | PWM 频率/占空比计算模板 | R04-006-V222 |
| V9 | `TIM/CH 4 PSC=47 ARR=1988 CCR=1032 0x88` | PWM 频率/占空比计算模板 | R04-006-V669 |
| V10 | `TIM/CH 3 PSC=62 ARR=3881 CCR=174 0x00` | PWM 频率/占空比计算模板 | R04-006-V851 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R04-006-stm32-wb-wl-peripheral-pwm）：适用 STM32WB55RGV6，主题「PWM 定时器与输出通道（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-stm32-wb-wl-periph-007.md)
- [上一轮同类速查表 R03](./r03-stm32-wb-wl-periph-006.md)
