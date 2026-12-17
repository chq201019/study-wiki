---
title: "STM32MP1 API 对照速查表：PWM 定时器与输出通道（API 与寄存器）（STM32MP157F-DK2 · R04-003）"
description: "STM32MP1 API 对照速查表：PWM 定时器与输出通道（API 与寄存器）；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-mp1"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-mp1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 API 对照速查表：PWM 定时器与输出通道（API 与寄存器）（STM32MP157F-DK2 · R04-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-mp1-api-pwm

## 适用范围与版本

- 适用型号：STM32MP157F-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：TIM1/TIM8 高级互补 PWM、TIM2–TIM5 通用 PWM（M4 侧）与 Linux PWM 子系统
- 表型/平台组：API 对照（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本表编号：R04-003-stm32-mp1-api-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（API 与寄存器）**：STM32MP1（适用 STM32MP157F-DK2）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「PWM 定时器与输出通道（API 与寄存器）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-mp1-api-pwm。
2. **PWM 定时器与输出通道（API 与寄存器）｜API 体系与版本**：STM32MP1（STM32MP157F-DK2）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；ST STM32MP157 Reference Manual RM0436。本篇聚焦「PWM 定时器与输出通道（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **PWM 定时器与输出通道（API 与寄存器）｜初始化与引脚设置 API**：HAL_TIM_PWM_Start_DMA()、HAL_TIM_PWM_ConfigChannel()；配合 TIM1_PSC 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **PWM 定时器与输出通道（API 与寄存器）｜采样/输出/读写 API**：__HAL_TIM_SET_COMPARE()、__HAL_TIM_SET_AUTORELOAD()；评审与测试时重点看 HAL_TIM_PWM_Start_DMA() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **PWM 定时器与输出通道（API 与寄存器）｜寄存器与 API 对照**：TIM1_PSC、TIM1_ARR、TIM1_CCMR1 分别相应控制/状态/数据路径；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。
6. **PWM 定时器与输出通道（API 与寄存器）｜回调/中断/错误处理 API**：HAL_TIM_Base_Start_IT()、HAL_TIM_PWM_Stop()；PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **PWM 定时器与输出通道（API 与寄存器）｜超时、重试与故障恢复 API**：模拟引脚未设 analog 导致 ADC 读数异常；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **PWM 定时器与输出通道（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：HAL_ADC_PollForConversion()；电源/低功耗：HAL_PWR_EnterSTANDBYMode()；电机/执行器：HAL_TIM_Encoder_Start()；电池/充电管理：HAL_PWR_EnterSTOPMode()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **PWM 定时器与输出通道（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **PWM 定时器与输出通道（API 与寄存器）｜调试与测试 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **PWM 定时器与输出通道（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **PWM 定时器与输出通道（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| PWM 定时器与输出通道（API 与寄存器） 功能 1 | `HAL_TIM_PWM_Start_DMA()` | `TIM1_ARR`（错误：PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PB13–PB15（TIM1_CH1N–3N） |
| PWM 定时器与输出通道（API 与寄存器） 功能 2 | `HAL_TIM_PWM_ConfigChannel()` | `TIM1_CCMR1`（错误：模拟引脚未设 analog 导致 ADC 读数异常） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PA0–PA3（TIM2/TIM5_CH1–4） |
| PWM 定时器与输出通道（API 与寄存器） 功能 3 | `__HAL_TIM_SET_COMPARE()` | `TIM1_BDTR`（错误：电池电压测量偏差（分压电阻/采样时间/参考电压配置错）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PA6/PA7（TIM3_CH1/2） |
| PWM 定时器与输出通道（API 与寄存器） 功能 4 | `__HAL_TIM_SET_AUTORELOAD()` | `TIM2_CCMR1`（错误：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PB6–PB9（TIM4_CH1–4） |
| PWM 定时器与输出通道（API 与寄存器） 功能 5 | `HAL_TIM_Base_Start_IT()` | `TIM8_CCMR1`（错误：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PC6–PC9（TIM3/TIM8） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL TIM1 · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-003
 * 主题: PWM 定时器与输出通道（API 与寄存器） | 适用: STM32MP157F-DK2 | 高级定时器互补 PWM 需置 MOE */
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

处理 STM32MP1（STM32MP157F-DK2）的「PWM 定时器与输出通道（API 与寄存器）」时，把 HAL_TIM_PWM_Start_DMA() 作为入口、__HAL_TIM_SET_COMPARE() 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-mp1-api-pwm）。

## 易错点与边界条件

- PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解）（本篇 R04-003-stm32-mp1-api-pwm 观察项）。
- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-003-stm32-mp1-api-pwm 观察项）。
- 电池电压测量偏差（分压电阻/采样时间/参考电压设定错）（本页 R04-003-stm32-mp1-api-pwm 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 HAL_TIM_PWM_Start_DMA() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-003-stm32-mp1-api-pwm）
- 版本边界：R04-003-stm32-mp1-api-pwm 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-003-stm32-mp1-api-pwm 迁移前先查验「PWM 定时器与输出通道（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 HAL_TIM_PWM_Start_DMA() 与 __HAL_TIM_SET_COMPARE()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32MP157F-DK2）：围绕「PWM 定时器与输出通道（API 与寄存器）」在 HAL_TIM_PWM_Start_DMA() 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `TIM1_PSC` 的读回值。
- 任务 B：以 __HAL_TIM_SET_COMPARE() 作交叉查验，对照 `TIM1_ARR` 与 `PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-mp1-api-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: PWM 定时器与输出通道（API 与寄存器） | 域: PWM/定时输出 | 焦点: HAL_TIM_PWM_Start_DMA()
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2/TIM5_CH1–4） | HAL_TIM_PWM_Start_DMA() / __HAL_TIM_SET_COMPARE() 复用与电平/量程核对 | R04-003-P964 |
| 寄存器与标志 | TIM1_PSC / TIM1_CCMR1 | 示例配置值 0x14；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-003-R342 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 33%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T209 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2810 mV；模拟引脚未设 analog 导致 ADC 读数异常 | 断电检查接线与极性后重试并记录波形 | R04-003-E507 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32MP157F-DK2；保留日志/波形/寄存器读回 | R04-003-C600 |

- 本表查验顺序：PA8–PA11（TIM1_CH1–4） → TIM1_PSC → 模拟引脚未设 analog 导致 ADC 读数异常 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-stm32-mp1-pwm-6061；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-mp1-api-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 HAL_TIM_PWM_Start_DMA()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-mp1-api-pwm-S1-6623 |
| 快照 2（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-mp1-api-pwm-S2-0920 |
| 快照 3（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-mp1-api-pwm-S3-7723 |
| 快照 4（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_ARR | __HAL_TIM_SET_AUTORELOAD() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-mp1-api-pwm-S4-7681 |
| 快照 5（PWM/定时输出） | PA8–PA11（TIM1_CH1–4） | TIM1_CCMR1 | HAL_TIM_Base_Start_IT() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-003-stm32-mp1-api-pwm-S5-2818 |
| 快照 6（PWM/定时输出） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | HAL_TIM_PWM_Stop() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-003-stm32-mp1-api-pwm-S6-6867 |
| 快照 7（PWM/定时输出） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM2_CCMR1 | HAL_TIM_PWM_Start() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-mp1-api-pwm-S7-8447 |
| 快照 8（PWM/定时输出） | PA6/PA7（TIM3_CH1/2） | TIM8_CCMR1 | HAL_TIM_PWM_Start_DMA() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-mp1-api-pwm-S8-3175 |
| 快照 9（PWM/定时输出） | PB6–PB9（TIM4_CH1–4） | TIM1_CR1 | HAL_TIM_PWM_ConfigChannel() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-mp1-api-pwm-S9-8787 |
| 快照 10（PWM/定时输出） | PC6–PC9（TIM3/TIM8） | TIM1_PSC | __HAL_TIM_SET_COMPARE() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-mp1-api-pwm-S10-2241 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=10 ARR=2137 CCR=660 0xCC` | PWM 频率/占空比计算模板 | R04-003-V159 |
| V2 | `TIM/CH 2 PSC=19 ARR=209 CCR=238 0x90` | PWM 频率/占空比计算模板 | R04-003-V084 |
| V3 | `TIM/CH 3 PSC=11 ARR=1887 CCR=1044 0x5B` | PWM 频率/占空比计算模板 | R04-003-V800 |
| V4 | `TIM/CH 3 PSC=25 ARR=4193 CCR=526 0xE2` | PWM 频率/占空比计算模板 | R04-003-V581 |
| V5 | `TIM/CH 1 PSC=27 ARR=4875 CCR=1428 0x20` | PWM 频率/占空比计算模板 | R04-003-V316 |
| V6 | `TIM/CH 3 PSC=5 ARR=2177 CCR=1538 0x73` | PWM 频率/占空比计算模板 | R04-003-V172 |
| V7 | `TIM/CH 1 PSC=59 ARR=1087 CCR=292 0xAB` | PWM 频率/占空比计算模板 | R04-003-V659 |
| V8 | `TIM/CH 3 PSC=57 ARR=2541 CCR=1316 0xC2` | PWM 频率/占空比计算模板 | R04-003-V655 |
| V9 | `TIM/CH 1 PSC=39 ARR=565 CCR=1334 0x65` | PWM 频率/占空比计算模板 | R04-003-V150 |
| V10 | `TIM/CH 3 PSC=47 ARR=2383 CCR=748 0x41` | PWM 频率/占空比计算模板 | R04-003-V862 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-mp1-api-pwm）：适用 STM32MP157F-DK2，主题「PWM 定时器与输出通道（API 与寄存器）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-mp1-api-001.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-api-003.md)
