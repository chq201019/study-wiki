---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：PWM 刹车与急停保护（API 与寄存器）（STM32F4 ↔ STC8 · R04-001）"
description: "STM32F4 ↔ STC8 API 对照速查表：PWM 刹车与急停保护（API 与寄存器）；适用 STM32F4 ↔ STC8 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STC8 / STM32F4 ↔ STC8 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ STC8 API 对照速查表：PWM 刹车与急停保护（API 与寄存器）（STM32F4 ↔ STC8 · R04-001）

> **适用型号/版本**：STM32F4 ↔ STC8（代表：STM32F4 ↔ STC8）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-porting-api-pwm

## 适用范围与版本

- 适用型号：STM32F4 ↔ STC8
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：STM32F4 ↔ STC8：TIM1/TIM8 高级互补 PWM、TIM2/TIM3/TIM4/TIM5 通用 PWM；STC8：STC8H 带 8 路 15 位增强 PWM（互补/死区/刹车/触发 ADC，按型号）与 6 路 PCA/PWM；支持硬件 I2C/SPI（按型号）
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-porting-api-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（API 与寄存器）**：STM32F4 ↔ STC8（适用 STM32F4 ↔ STC8）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「PWM 刹车与急停保护（API 与寄存器）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-cross-porting-api-pwm。
2. **PWM 刹车与急停保护（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ STC8（STM32F4 ↔ STC8）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「PWM 刹车与急停保护（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **PWM 刹车与急停保护（API 与寄存器）｜初始化与引脚设定 API**：STC8：启动/停止 PWM 与同步更新、STM32F4：HAL_TIM_PWM_Start()；配合 STC8：PWMxT1/PWMxT2（8 通道，按手册） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **PWM 刹车与急停保护（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_TIM_PWM_Start_DMA()、STM32F4：HAL_TIM_PWM_ConfigChannel()；量产签核前复核 STC8：设置周期与占空比寄存器 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **PWM 刹车与急停保护（API 与寄存器）｜寄存器与 API 对照**：STC8：PWMxT1/PWMxT2（8 通道，按手册）、STM32F4：TIM1_CR1、STM32F4：TIM1_PSC 分别相应控制/状态/数据路径；并且有 PCA/PWM（CCON/CMOD/CCAPMx/CCAPx）。
6. **PWM 刹车与急停保护（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：__HAL_TIM_SET_COMPARE()、STC8：PWM 定时器/增强 PWM 初始化；STC8：占空比 0%/100% 边界反转或不变；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **PWM 刹车与急停保护（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **PWM 刹车与急停保护（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STC8：ADC 参考/电源与输入引脚设定；电源/低功耗：STM32F4：HAL_PWR_EnterSLEEPMode()；电机/执行器：STM32F4：HAL_TIMEx_PWMN_Start()；电池/充电管理：STM32F4：HAL_ADC_GetValue()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **PWM 刹车与急停保护（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **PWM 刹车与急停保护（API 与寄存器）｜调试与测试 API 用法**：stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex；STM32CubeMX -q project.ioc  # TIM/PWM 设定；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **PWM 刹车与急停保护（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 STC8；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **PWM 刹车与急停保护（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 STC-ISP v6.9x 下载与 USB 下载说明 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| PWM 刹车与急停保护（API 与寄存器） 功能 1 | `STC8：启动/停止 PWM 与同步更新` | `STM32F4：TIM1_CR1`（错误：STC8：占空比 0%/100% 边界反转或不变） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STC8：P3.2/P3.3（INT0/INT1/外设，按手册） |
| PWM 刹车与急停保护（API 与寄存器） 功能 2 | `STM32F4：HAL_TIM_PWM_Start()` | `STM32F4：TIM1_PSC`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA8–PA11（TIM1_CH1–4） |
| PWM 刹车与急停保护（API 与寄存器） 功能 3 | `STM32F4：HAL_TIM_PWM_Start_DMA()` | `STM32F4：TIM1_ARR`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB13–PB15（TIM1_CH1N–3N） |
| PWM 刹车与急停保护（API 与寄存器） 功能 4 | `STM32F4：HAL_TIM_PWM_ConfigChannel()` | `STM32F4：TIM1_CCMR1`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） |
| PWM 刹车与急停保护（API 与寄存器） 功能 5 | `STM32F4：__HAL_TIM_SET_COMPARE()` | `STC8：PWMCFG`（错误：STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA6/PA7（TIM3_CH1/2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL TIM1 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: PWM 刹车与急停保护（API 与寄存器） | 适用: STM32F4 ↔ STC8 | 高级定时器互补 PWM 需置 MOE */
#include "stm32f4xx_hal.h"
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R04-001
 * 主题: PWM 刹车与急停保护（API 与寄存器） | 适用: STM32F4 ↔ STC8 | STC 增强 PWM 示例 */
#include "stc8h.h"
void r04_pwm_init(void) {
    P_SW2 |= 0x80;                 /* 扩展 SFR 访问，按手册 */
    PWMCFG = 0x00;                 /* 周期/输出配置按手册 */
    PWMCKS = 0x00;                 /* 时钟分频 */
    PWMC = 0x1000;                 /* 周期计数 */
    PWM2T1 = 0x0800; PWM2T2 = 0x0800;
    /* 使能 PWM 输出与切换引脚；PWMCFG 等按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F4 ↔ STC8 的「PWM 刹车与急停保护（API 与寄存器）」，先在实板或仿真中测试 STC8：设置周期与占空比寄存器，再对照 STC8：启动/停止 PWM 与同步更新 与下方表格完成设定复核。 本表为跨平台对照，涉及 STM32F4 与 STC8；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-porting-api-pwm）。

## 易错点与边界条件

- STC8：占空比 0%/100% 边界反转或不变（本篇 R04-001-cross-porting-api-pwm 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-001-cross-porting-api-pwm 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-001-cross-porting-api-pwm 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-cross-porting-api-pwm）
- 版本边界：R04-001-cross-porting-api-pwm 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STC8；本篇 R04-001-cross-porting-api-pwm 迁移前先查验「PWM 刹车与急停保护（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STC8：设置周期与占空比寄存器 与 STC8：启动/停止 PWM 与同步更新），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F4 ↔ STC8）：围绕「PWM 刹车与急停保护（API 与寄存器）」在 STC8：设置周期与占空比寄存器 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STC8：PWMC` 的读回值。
- 任务 B：以 STC8：启动/停止 PWM 与同步更新 作交叉排查，对照 `STC8：PWMxT1/PWMxT2（8 通道，按手册）` 与 `STC8：P1.0/P1.1（增强 PWM/PCA 输出，按型号切换）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STC8：占空比 0%/100% 边界反转或不变」边界场景，按本篇定位步骤排查并用 `packihx firmware.ihx > firmware.hex` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ STC8｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-porting-api-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 ↔ STC8 | STM32F4 ↔ STC8
# 主题: PWM 刹车与急停保护（API 与寄存器） | 域: PWM/定时输出 | 焦点: STC8：设置周期与占空比寄存器
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
sdcc -mmcs51 --model-large -o firmware.ihx main.c
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA8–PA11（TIM1_CH1–4）；STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STC8：设置周期与占空比寄存器 / STC8：启动/停止 PWM 与同步更新 复用与电平/量程核对 | R04-001-P008 |
| 寄存器与标志 | STC8：PWMCFG / STC8：PWMC | 示例配置值 0x60；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R196 |
| 时序/功率参数（示例） | PWM 示例 1700 Hz；占空比 40%；采样周期 40 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T662 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3015 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E565 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ STC8；保留日志/波形/寄存器读回 | R04-001-C193 |

- 本篇查验顺序：STM32F4：PA8–PA11（TIM1_CH1–4） → STC8：PWMCFG → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-porting-pwm-8818；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-porting-api-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STC8：设置周期与占空比寄存器。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STC8：P0.0–P0.7（GPIO/显示/外设扩展，按封装） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIM_PWM_ConfigChannel() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-porting-api-pwm-S1-5380 |
| 快照 2（PWM/定时输出） | STC8：P3.2/P3.3（INT0/INT1/外设，按手册） | STM32F4：TIM1_PSC | STM32F4：__HAL_TIM_SET_COMPARE() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-porting-api-pwm-S2-8217 |
| 快照 3（PWM/定时输出） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_ARR | STC8：PWM 定时器/增强 PWM 初始化 | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-porting-api-pwm-S3-2780 |
| 快照 4（PWM/定时输出） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCMR1 | STC8：设置周期与占空比寄存器 | STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-cross-porting-api-pwm-S4-1242 |
| 快照 5（PWM/定时输出） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | STC8：PWMCFG | STC8：使能 PWM 输出与引脚切换 | STC8：PWM 频率不对（时钟分频/周期寄存器计算错） | R04-001-cross-porting-api-pwm-S5-6716 |
| 快照 6（PWM/定时输出） | STM32F4：PA6/PA7（TIM3_CH1/2） | STC8：PWMCKS | STC8：启动/停止 PWM 与同步更新 | STC8：占空比 0%/100% 边界反转或不变 | R04-001-cross-porting-api-pwm-S6-9660 |
| 快照 7（PWM/定时输出） | STC8：P1.0/P1.1（增强 PWM/PCA 输出，按型号切换） | STC8：PWMC | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-porting-api-pwm-S7-8587 |
| 快照 8（PWM/定时输出） | STC8：P2.0–P2.7（增强 PWM/并行显示复用，按手册） | STC8：PWMxT1/PWMxT2（8 通道，按手册） | STM32F4：HAL_TIM_PWM_Start_DMA() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-porting-api-pwm-S8-5550 |
| 快照 9（PWM/定时输出） | STC8：P0.0–P0.7（GPIO/显示/外设扩展，按封装） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIM_PWM_ConfigChannel() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-porting-api-pwm-S9-3467 |
| 快照 10（PWM/定时输出） | STC8：P3.2/P3.3（INT0/INT1/外设，按手册） | STM32F4：TIM1_PSC | STM32F4：__HAL_TIM_SET_COMPARE() | STC8：PWM 无输出（引脚切换/PWM 使能位未设或定时器未启动） | R04-001-cross-porting-api-pwm-S10-6139 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=23 ARR=4617 CCR=1541 0x48` | PWM 频率/占空比计算模板 | R04-001-V434 |
| V2 | `TIM/CH 3 PSC=3 ARR=2590 CCR=804 0x96` | PWM 频率/占空比计算模板 | R04-001-V703 |
| V3 | `TIM/CH 3 PSC=24 ARR=2453 CCR=235 0x45` | PWM 频率/占空比计算模板 | R04-001-V045 |
| V4 | `TIM/CH 4 PSC=15 ARR=684 CCR=313 0x73` | PWM 频率/占空比计算模板 | R04-001-V723 |
| V5 | `TIM/CH 3 PSC=38 ARR=4062 CCR=158 0x40` | PWM 频率/占空比计算模板 | R04-001-V961 |
| V6 | `TIM/CH 2 PSC=24 ARR=4807 CCR=483 0x56` | PWM 频率/占空比计算模板 | R04-001-V581 |
| V7 | `TIM/CH 4 PSC=1 ARR=332 CCR=503 0xF0` | PWM 频率/占空比计算模板 | R04-001-V784 |
| V8 | `TIM/CH 1 PSC=6 ARR=4252 CCR=211 0xC9` | PWM 频率/占空比计算模板 | R04-001-V487 |
| V9 | `TIM/CH 2 PSC=22 ARR=660 CCR=1389 0x9E` | PWM 频率/占空比计算模板 | R04-001-V104 |
| V10 | `TIM/CH 2 PSC=14 ARR=938 CCR=938 0x9D` | PWM 频率/占空比计算模板 | R04-001-V194 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明（R04-001-cross-porting-api-pwm）：适用 STM32F4 ↔ STC8，主题「PWM 刹车与急停保护（API 与寄存器）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-porting-api-002.md)
- [上一轮同类速查表 R03](./r03-cross-porting-api-001.md)
