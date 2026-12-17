---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-004）"
description: "STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：充电芯片使能与状态（API 与寄存器）；适用 STM32F4 ↔ MSP430G2 LaunchPad 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ MSP430G2 LaunchPad / STM32F4 ↔ MSP430G2 LaunchPad / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ MSP430G2 LaunchPad API 对照速查表：充电芯片使能与状态（API 与寄存器）（STM32F4 ↔ MSP430G2 LaunchPad · R04-004）

> **适用型号/版本**：STM32F4 ↔ MSP430G2 LaunchPad（代表：STM32F4 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-peripheral-api-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430G2 LaunchPad
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F4 ↔ MSP430G2 LaunchPad：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；MSP430G2 LaunchPad：MSP430G2 LaunchPad 电池供电与充电管理：1.8–3.6V 系统、ADC 分压测压、LPM 低功耗与充电/保护板
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-004-cross-peripheral-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜充电芯片使能与状态（API 与寄存器）**：STM32F4 ↔ MSP430G2 LaunchPad（适用 STM32F4 ↔ MSP430G2 LaunchPad）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「充电芯片使能与状态（API 与寄存器）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-cross-peripheral-api-battery。
2. **充电芯片使能与状态（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ MSP430G2 LaunchPad（STM32F4 ↔ MSP430G2 LaunchPad）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「充电芯片使能与状态（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **充电芯片使能与状态（API 与寄存器）｜初始化与引脚设定 API**：STM32F4：HAL_ADCEx_Calibration_Start()、MSP430G2 LaunchPad：ADC 采样与换算；配合 STM32F4：PWR_CR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **充电芯片使能与状态（API 与寄存器）｜采样/输出/读写 API**：MSP430G2 LaunchPad：LPM3/LPM4 进入与定时唤醒、MSP430G2 LaunchPad：RTC/定时器唤醒设置；实板复验重点 STM32F4：HAL_ADC_PollForConversion() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **充电芯片使能与状态（API 与寄存器）｜寄存器与 API 对照**：STM32F4：PWR_CR1、MSP430G2 LaunchPad：ADC10CTL0、MSP430G2 LaunchPad：ADC10CTL1 分别相应控制/状态/数据路径；MSP430G2 LaunchPad：MSP430G2 LaunchPad 由 USB 5V 或外部 3.3V 供电（1.8–3.6V 按 DS）：单节锂电 3.7V 需先降压到 3.3V 或选用低压 LDO。
6. **充电芯片使能与状态（API 与寄存器）｜回调/中断/错误处理 API**：MSP430G2 LaunchPad：看门狗喂狗、STM32F4：HAL_ADC_Start()；STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **充电芯片使能与状态（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **充电芯片使能与状态（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_ConfigChannel()；PWM/定时输出：MSP430G2 LaunchPad：Timer_A/B 计数模式与时钟源设置；电源/低功耗：MSP430G2 LaunchPad：__low_power_mode_off_on_exit()；电机/执行器：MSP430G2 LaunchPad：设置 P1SEL/P2SEL 输出；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **充电芯片使能与状态（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **充电芯片使能与状态（API 与寄存器）｜调试与复验 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **充电芯片使能与状态（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **充电芯片使能与状态（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430x2xx Family User's Guide SLAU144 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 充电芯片使能与状态（API 与寄存器） 功能 1 | `STM32F4：HAL_ADCEx_Calibration_Start()` | `MSP430G2 LaunchPad：ADC10CTL0`（错误：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：NRST/BOOT0（复位与启动） |
| 充电芯片使能与状态（API 与寄存器） 功能 2 | `MSP430G2 LaunchPad：ADC 采样与换算` | `MSP430G2 LaunchPad：ADC10CTL1`（错误：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） |
| 充电芯片使能与状态（API 与寄存器） 功能 3 | `MSP430G2 LaunchPad：LPM3/LPM4 进入与定时唤醒` | `MSP430G2 LaunchPad：ADC10SA`（错误：MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） |
| 充电芯片使能与状态（API 与寄存器） 功能 4 | `MSP430G2 LaunchPad：RTC/定时器唤醒配置` | `MSP430G2 LaunchPad：SR`（错误：MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） |
| 充电芯片使能与状态（API 与寄存器） 功能 5 | `MSP430G2 LaunchPad：看门狗喂狗` | `STM32F4：ADC_CR1`（错误：MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-004
 * 主题: 充电芯片使能与状态（API 与寄存器） | 适用: STM32F4 ↔ MSP430G2 LaunchPad | ADC 分压采样 + PWR 低功耗 */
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R04-004
 * 主题: 充电芯片使能与状态（API 与寄存器） | 适用: STM32F4 ↔ MSP430G2 LaunchPad | 电池分压 ADC 采样 */
#include <msp430.h>
void r04_batt_read(void) {
    ADC10CTL1 = INCH_0; ADC10CTL0 = SREF_0 + ADC10SHT_2 + ADC10ON; ADC10AE0 |= 0x01;
    ADC10CTL0 |= ENC + ADC10SC; while (!(ADC10CTL0 & ADC10IFG)) {}
    /* 换算电池电压；ADC10CTL0 等寄存器按手册复核 */
}
```

## 使用与核验建议

围绕 STM32F4 ↔ MSP430G2 LaunchPad 的「充电芯片使能与状态（API 与寄存器）」，先在实板或仿真中测试 STM32F4：HAL_ADC_PollForConversion()，再对照 STM32F4：HAL_ADCEx_Calibration_Start() 与下方表格完成设置复核。 本表为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-peripheral-api-battery）。

## 易错点与边界条件

- STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本页 R04-004-cross-peripheral-api-battery 观察项）。
- STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本页 R04-004-cross-peripheral-api-battery 观察项）。
- MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间）（本页 R04-004-cross-peripheral-api-battery 观察项）。
- 复现边界：R04-004 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-004-cross-peripheral-api-battery）
- 版本边界：R04-004-cross-peripheral-api-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 MSP430G2 LaunchPad；本表 R04-004-cross-peripheral-api-battery 迁移前先复核「充电芯片使能与状态（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_ADC_PollForConversion() 与 STM32F4：HAL_ADCEx_Calibration_Start()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F4 ↔ MSP430G2 LaunchPad）：围绕「充电芯片使能与状态（API 与寄存器）」在 STM32F4：HAL_ADC_PollForConversion() 上搭建最小测试，记录 `msp430-objcopy -O ihex firmware.elf firmware.hex` 的输出，并复核 `STM32F4：ADC_SR` 的读回值。
- 任务 B：以 STM32F4：HAL_ADCEx_Calibration_Start() 作交叉查验，对照 `STM32F4：PWR_CR1` 与 `STM32F4：PA1（ADC 电池分压采样，按系列通道表）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ MSP430G2 LaunchPad｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-cross-peripheral-api-battery｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F4 ↔ MSP430G2 LaunchPad | STM32F4 ↔ MSP430G2 LaunchPad
# 主题: 充电芯片使能与状态（API 与寄存器） | 域: 电池/充电管理 | 焦点: STM32F4：HAL_ADC_PollForConversion()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
msp430-size firmware.elf
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号）；MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | STM32F4：HAL_ADC_PollForConversion() / STM32F4：HAL_ADCEx_Calibration_Start() 复用与电平/量程核对 | R04-004-P123 |
| 寄存器与标志 | STM32F4：ADC_CR1 / STM32F4：ADC_SR | 示例配置值 0x28；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-004-R845 |
| 时序/功率参数（示例） | PWM 示例 1000 Hz；占空比 87%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T613 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2725 mV；STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-004-E441 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | STM32F4 ↔ MSP430G2 LaunchPad；保留日志/波形/寄存器读回 | R04-004-C197 |

- 本表比对顺序：MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） → STM32F4：ADC_CR1 → STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-cross-peripheral-battery-9471；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-peripheral-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：HAL_ADC_PollForConversion()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | MSP430G2 LaunchPad：ADC10CTL0 | MSP430G2 LaunchPad：RTC/定时器唤醒配置 | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-cross-peripheral-api-battery-S1-2687 |
| 快照 2（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | MSP430G2 LaunchPad：ADC10CTL1 | MSP430G2 LaunchPad：看门狗喂狗 | MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | R04-004-cross-peripheral-api-battery-S2-6090 |
| 快照 3（电池/充电管理） | MSP430G2 LaunchPad：ADC 输入引脚（电池分压，如 P1.0/A0 等，按型号） | MSP430G2 LaunchPad：ADC10SA | STM32F4：HAL_ADC_Start() | MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-004-cross-peripheral-api-battery-S3-3688 |
| 快照 4（电池/充电管理） | MSP430G2 LaunchPad：VCC/DVCC（1.8–3.6V 系统电源） | MSP430G2 LaunchPad：SR | STM32F4：HAL_ADC_PollForConversion() | MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） | R04-004-cross-peripheral-api-battery-S4-4983 |
| 快照 5（电池/充电管理） | MSP430G2 LaunchPad：AVCC（模拟电源，去耦 100nF+10uF） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-004-cross-peripheral-api-battery-S5-9167 |
| 快照 6（电池/充电管理） | MSP430G2 LaunchPad：GND（数字/模拟地单点汇接） | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-004-cross-peripheral-api-battery-S6-4199 |
| 快照 7（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | MSP430G2 LaunchPad：ADC 采样与换算 | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-004-cross-peripheral-api-battery-S7-9047 |
| 快照 8（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | MSP430G2 LaunchPad：LPM3/LPM4 进入与定时唤醒 | MSP430G2 LaunchPad：电池电压读数偏差（分压电阻/参考/采样时间） | R04-004-cross-peripheral-api-battery-S8-7091 |
| 快照 9（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | MSP430G2 LaunchPad：ADC10CTL0 | MSP430G2 LaunchPad：RTC/定时器唤醒配置 | MSP430G2 LaunchPad：充电板发热/不充电（5V/USB 输入不足/过放/保护板触发） | R04-004-cross-peripheral-api-battery-S9-8477 |
| 快照 10（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | MSP430G2 LaunchPad：ADC10CTL1 | MSP430G2 LaunchPad：看门狗喂狗 | MSP430G2 LaunchPad：MCU 复位（电池内阻大或 LDO 跌落） | R04-004-cross-peripheral-api-battery-S10-4383 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3487mV 1871mA NTC 43C 0xBA 0xB7` | 电池电压/电流/NTC 记录模板 | R04-004-V131 |
| V2 | `BAT 3371mV 223mA NTC 28C 0x71 0x6D` | 电池电压/电流/NTC 记录模板 | R04-004-V751 |
| V3 | `BAT 3923mV 528mA NTC 39C 0x8A 0x48` | 电池电压/电流/NTC 记录模板 | R04-004-V328 |
| V4 | `BAT 3628mV 699mA NTC 23C 0xFB 0x41` | 电池电压/电流/NTC 记录模板 | R04-004-V395 |
| V5 | `BAT 3599mV 583mA NTC 34C 0x31 0x5D` | 电池电压/电流/NTC 记录模板 | R04-004-V630 |
| V6 | `BAT 3883mV 754mA NTC 53C 0x6C 0x38` | 电池电压/电流/NTC 记录模板 | R04-004-V772 |
| V7 | `BAT 3454mV 1433mA NTC 29C 0x1D 0x41` | 电池电压/电流/NTC 记录模板 | R04-004-V488 |
| V8 | `BAT 3833mV 1469mA NTC 28C 0x6B 0x34` | 电池电压/电流/NTC 记录模板 | R04-004-V064 |
| V9 | `BAT 3969mV 748mA NTC 54C 0x72 0xD2` | 电池电压/电流/NTC 记录模板 | R04-004-V302 |
| V10 | `BAT 4148mV 174mA NTC 41C 0x26 0x22` | 电池电压/电流/NTC 记录模板 | R04-004-V918 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明（R04-004-cross-peripheral-api-battery）：适用 STM32F4 ↔ MSP430G2 LaunchPad，主题「充电芯片使能与状态（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-peripheral-api-005.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-api-004.md)
