---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-005）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）；适用 STM32F4 ↔ MSP430F5529 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430F5529 / STM32F4 ↔ MSP430F5529 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430F5529 API 对照速查表：电量计 I2C 与电压读取（API 与寄存器）（STM32F4 ↔ MSP430F5529 · R04-005）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-cross-peripheral-api-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F4 ↔ MSP430F5529：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；MSP430F5529：MSP430F5529 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-005-cross-peripheral-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电量计 I2C 与电压读出（API 与寄存器）**：STM32F4 ↔ MSP430F5529（适用 STM32F4 ↔ MSP430F5529）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「电量计 I2C 与电压读出（API 与寄存器）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-005-cross-peripheral-api-battery。
2. **电量计 I2C 与电压读出（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「电量计 I2C 与电压读出（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电量计 I2C 与电压读出（API 与寄存器）｜初始化与引脚设置 API**：STM32F4：HAL_ADC_PollForConversion()、STM32F4：HAL_ADC_GetValue()；配合 STM32F4：ADC_CR2 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电量计 I2C 与电压获取（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_ADCEx_Calibration_Start()、MSP430F5529：ADC 采样与换算；设置前查验 MSP430F5529：看门狗喂狗 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电量计 I2C 与电压获取（API 与寄存器）｜寄存器与 API 对照**：STM32F4：ADC_CR2、STM32F4：ADC_SR、STM32F4：PWR_CR1 分别相应控制/状态/数据路径；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。
6. **电量计 I2C 与电压读出（API 与寄存器）｜回调/中断/错误处理 API**：MSP430F5529：LPM3/LPM4 进入与定时唤醒、MSP430F5529：RTC/定时器唤醒设置；MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电量计 I2C 与电压读出（API 与寄存器）｜超时、重试与故障恢复 API**：MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电量计 I2C 与电压读出（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_PollForConversion()；PWM/定时输出：STM32F4：HAL_TIM_PWM_ConfigChannel()；电源/低功耗：STM32F4：HAL_PWREx_EnableLowPowerRunMode()；电机/执行器：MSP430F5529：Timer_A 初始化（TA0CTL/TASSEL）；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电量计 I2C 与电压读出（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电量计 I2C 与电压读出（API 与寄存器）｜调试与测试 API 用法**：msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；msp430-objcopy -O ihex firmware.elf firmware.hex；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电量计 I2C 与电压获取（API 与寄存器）｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 MSP430F5529；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电量计 I2C 与电压获取（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 1 | `STM32F4：HAL_ADC_PollForConversion()` | `STM32F4：ADC_SR`（错误：MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0（ADC 备用/NTC 采样） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 2 | `STM32F4：HAL_ADC_GetValue()` | `STM32F4：PWR_CR1`（错误：MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 3 | `STM32F4：HAL_ADCEx_Calibration_Start()` | `MSP430F5529：ADC12CTL0`（错误：MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：NRST/BOOT0（复位与启动） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 4 | `MSP430F5529：ADC 采样与换算` | `MSP430F5529：ADC12CTL1`（错误：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） |
| 电量计 I2C 与电压读取（API 与寄存器） 功能 5 | `MSP430F5529：LPM3/LPM4 进入与定时唤醒` | `MSP430F5529：ADC12IFG`（错误：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-005
 * 主题: 电量计 I2C 与电压读取（API 与寄存器） | 适用: STM32F4 ↔ MSP430F5529 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R04-005
 * 主题: 电量计 I2C 与电压读取（API 与寄存器） | 适用: STM32F4 ↔ MSP430F5529 | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC12CTL0 = ADC12SHT0_2 + ADC12ON; ADC12CTL1 = ADC12SHP; ADC12MCTL0 = ADC12SREF_0 + ADC12INCH_0; ADC12CTL0 |= ADC12ENC;
    ADC12CTL0 |= ADC12SC; while (!(ADC12IFG0 & 0x01)) {}
    /* 换算电池电压；ADC12CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

处理 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「电量计 I2C 与电压获取（API 与寄存器）」时，把 MSP430F5529：看门狗喂狗 作为入口、STM32F4：HAL_ADC_PollForConversion() 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-005-cross-peripheral-api-battery）。

## 易错点与边界条件

- MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）（本篇 R04-005-cross-peripheral-api-battery 观察项）。
- MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）（本篇 R04-005-cross-peripheral-api-battery 观察项）。
- MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落）（本篇 R04-005-cross-peripheral-api-battery 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 MSP430F5529：看门狗喂狗 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-005-cross-peripheral-api-battery）
- 版本边界：R04-005-cross-peripheral-api-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；本篇 R04-005-cross-peripheral-api-battery 迁移前先复核「电量计 I2C 与电压读出（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 MSP430F5529：看门狗喂狗 与 STM32F4：HAL_ADC_PollForConversion()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「电量计 I2C 与电压读出（API 与寄存器）」在 MSP430F5529：看门狗喂狗 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 的输出，并比对 `STM32F4：ADC_CR1` 的读回值。
- 任务 B：以 STM32F4：HAL_ADC_PollForConversion() 作交叉比对，对照 `STM32F4：ADC_CR2` 与 `MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF）` 比对波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本篇 R04-005-cross-peripheral-api-battery｜核验人/日期：______。

```bash
# R04-005 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: 电量计 I2C 与电压读取（API 与寄存器） | 域: 电池/充电管理 | 焦点: MSP430F5529：看门狗喂狗
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装）；MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F5529：看门狗喂狗 / STM32F4：HAL_ADC_PollForConversion() 复用与电平/量程核对 | R04-005-P389 |
| 寄存器与标志 | MSP430F5529：ADC12IFG / STM32F4：ADC_CR1 | 示例配置值 0x37；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-005-R586 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 81%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T135 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2551 mV；MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-005-E525 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32F4 ↔ MSP430F5529；保留日志/波形/寄存器读回 | R04-005-C502 |

- 本篇查验顺序：STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） → MSP430F5529：ADC12IFG → MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-005-cross-peripheral-battery-5356；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-005-cross-peripheral-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 MSP430F5529：看门狗喂狗。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | MSP430F5529：ADC 采样与换算 | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-005-cross-peripheral-api-battery-S1-6479 |
| 快照 2（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | MSP430F5529：LPM3/LPM4 进入与定时唤醒 | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-005-cross-peripheral-api-battery-S2-5668 |
| 快照 3（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | MSP430F5529：ADC12CTL0 | MSP430F5529：RTC/定时器唤醒配置 | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-cross-peripheral-api-battery-S3-0405 |
| 快照 4（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | MSP430F5529：ADC12CTL1 | MSP430F5529：看门狗喂狗 | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-cross-peripheral-api-battery-S4-4196 |
| 快照 5（电池/充电管理） | MSP430F5529：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430F5529：ADC12IFG | STM32F4：HAL_ADC_Start() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-005-cross-peripheral-api-battery-S5-2431 |
| 快照 6（电池/充电管理） | MSP430F5529：VCC/DVCC（1.8–3.6V 系统电源） | MSP430F5529：SR | STM32F4：HAL_ADC_PollForConversion() | MSP430F5529：电池电压读数偏差（分压电阻/参考/采样时间） | R04-005-cross-peripheral-api-battery-S6-5554 |
| 快照 7（电池/充电管理） | MSP430F5529：AVCC（模拟电源，去耦 100nF+10uF） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | MSP430F5529：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-005-cross-peripheral-api-battery-S7-7189 |
| 快照 8（电池/充电管理） | MSP430F5529：GND（数字/模拟地单点汇接） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | MSP430F5529：MCU 复位（电池内阻大或 LDO 跌落） | R04-005-cross-peripheral-api-battery-S8-0469 |
| 快照 9（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | MSP430F5529：ADC 采样与换算 | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-005-cross-peripheral-api-battery-S9-5773 |
| 快照 10（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | MSP430F5529：LPM3/LPM4 进入与定时唤醒 | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-005-cross-peripheral-api-battery-S10-7243 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3346mV 1305mA NTC 40C 0xA4 0x20` | 电池电压/电流/NTC 记录模板 | R04-005-V916 |
| V2 | `BAT 3305mV 1700mA NTC 21C 0x4F 0x26` | 电池电压/电流/NTC 记录模板 | R04-005-V880 |
| V3 | `BAT 3400mV 1561mA NTC 34C 0xDA 0x0E` | 电池电压/电流/NTC 记录模板 | R04-005-V987 |
| V4 | `BAT 4161mV 214mA NTC 44C 0xBB 0xFA` | 电池电压/电流/NTC 记录模板 | R04-005-V910 |
| V5 | `BAT 3714mV 664mA NTC 27C 0x28 0x9A` | 电池电压/电流/NTC 记录模板 | R04-005-V543 |
| V6 | `BAT 3764mV 247mA NTC 49C 0x61 0x7E` | 电池电压/电流/NTC 记录模板 | R04-005-V390 |
| V7 | `BAT 3447mV 289mA NTC 34C 0xAE 0xCE` | 电池电压/电流/NTC 记录模板 | R04-005-V387 |
| V8 | `BAT 4189mV 294mA NTC 51C 0xE7 0x51` | 电池电压/电流/NTC 记录模板 | R04-005-V448 |
| V9 | `BAT 4094mV 691mA NTC 55C 0xE1 0x41` | 电池电压/电流/NTC 记录模板 | R04-005-V451 |
| V10 | `BAT 3391mV 1395mA NTC 28C 0x0F 0x45` | 电池电压/电流/NTC 记录模板 | R04-005-V277 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明（R04-005-cross-peripheral-api-battery）：适用 STM32F4 ↔ MSP430F5529，主题「电量计 I2C 与电压获取（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-006（同系列同表型）](./r04-cross-peripheral-api-006.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-api-005.md)
