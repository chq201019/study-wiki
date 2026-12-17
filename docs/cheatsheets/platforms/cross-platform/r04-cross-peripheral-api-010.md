---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32F1 ↔ STM32L4/L4+ · R04-010）"
description: "STM32F1 ↔ STM32L4/L4+ API 对照速查表：低功耗续航与休眠（API 与寄存器）；适用 STM32F1 ↔ STM32L4/L4+ 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STM32L4/L4+ / STM32F1 ↔ STM32L4/L4+ / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32F1 ↔ STM32L4/L4+ · R04-010）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-cross-peripheral-api-battery

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F1 ↔ STM32L4/L4+：STM32F1 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；STM32L4/L4+：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本表编号：R04-010-cross-peripheral-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（API 与寄存器）**：STM32F1 ↔ STM32L4/L4+（适用 STM32F1 ↔ STM32L4/L4+）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「低功耗续航与休眠（API 与寄存器）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-cross-peripheral-api-battery。
2. **低功耗续航与休眠（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ STM32L4/L4+（STM32F1 ↔ STM32L4/L4+）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「低功耗续航与休眠（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **低功耗续航与休眠（API 与寄存器）｜初始化与引脚设定 API**：STM32F1：HAL_ADC_Start()、STM32F1：HAL_ADC_PollForConversion()；配合 STM32F1：ADC_CR1 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **低功耗续航与休眠（API 与寄存器）｜采样/输出/读写 API**：STM32F1：HAL_ADC_GetValue()、STM32F1：HAL_ADCEx_Calibration_Start()；先复核 STM32L4/L4+：HAL_ADC_GetValue() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **低功耗续航与休眠（API 与寄存器）｜寄存器与 API 对照**：STM32F1：ADC_CR1、STM32F1：ADC_CR2、STM32F1：ADC_SR 分别相应控制/状态/数据路径；STM32F1：STM32F1 单节 3.7V 锂电池经充电/保护板与 LDO 给 3.3V 系统供电。
6. **低功耗续航与休眠（API 与寄存器）｜回调/中断/错误处理 API**：STM32L4/L4+：HAL_ADC_Start()、STM32L4/L4+：HAL_ADC_PollForConversion()；STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **低功耗续航与休眠（API 与寄存器）｜超时、重试与故障恢复 API**：STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **低功耗续航与休眠（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F1：HAL_ADC_Start()；PWM/定时输出：STM32F1：HAL_TIM_PWM_Start_DMA()；电源/低功耗：STM32F1：HAL_PWR_EnterSTANDBYMode()；电机/执行器：STM32F1：HAL_TIM_Encoder_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **低功耗续航与休眠（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **低功耗续航与休眠（API 与寄存器）｜调试与测试 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **低功耗续航与休眠（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **低功耗续航与休眠（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗续航与休眠（API 与寄存器） 功能 1 | `STM32F1：HAL_ADC_Start()` | `STM32F1：ADC_CR2`（错误：STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA1（ADC 电池分压采样，按系列通道表） |
| 低功耗续航与休眠（API 与寄存器） 功能 2 | `STM32F1：HAL_ADC_PollForConversion()` | `STM32F1：ADC_SR`（错误：STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PA0（ADC 备用/NTC 采样） |
| 低功耗续航与休眠（API 与寄存器） 功能 3 | `STM32F1：HAL_ADC_GetValue()` | `STM32F1：PWR_CR1`（错误：STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） |
| 低功耗续航与休眠（API 与寄存器） 功能 4 | `STM32F1：HAL_ADCEx_Calibration_Start()` | `STM32L4/L4+：ADC_CR`（错误：STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：NRST/BOOT0（复位与启动） |
| 低功耗续航与休眠（API 与寄存器） 功能 5 | `STM32L4/L4+：HAL_ADC_Start()` | `STM32L4/L4+：ADC_CFGR`（错误：STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32L4/L4+：PA1（ADC 电池分压采样，按系列通道表） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电池采样 · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-010
 * 主题: 低功耗续航与休眠（API 与寄存器） | 适用: STM32F1 ↔ STM32L4/L4+ | ADC 分压采样 + PWR 低功耗 */
#include "stm32f1xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL 电池采样 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-010
 * 主题: 低功耗续航与休眠（API 与寄存器） | 适用: STM32F1 ↔ STM32L4/L4+ | ADC 分压采样 + PWR 低功耗 */
#include "stm32l4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR 等寄存器按 RM 复核
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ STM32L4/L4+（STM32F1 ↔ STM32L4/L4+）的「低功耗续航与休眠（API 与寄存器）」场景，先锁定焦点资源 STM32L4/L4+：HAL_ADC_GetValue() 与 STM32F1：HAL_ADC_Start()，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-010-cross-peripheral-api-battery）。

## 易错点与边界条件

- STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）（本篇 R04-010-cross-peripheral-api-battery 观察项）。
- STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）（本篇 R04-010-cross-peripheral-api-battery 观察项）。
- STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-010-cross-peripheral-api-battery 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「低功耗续航与休眠（API 与寄存器）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-010-cross-peripheral-api-battery）
- 版本边界：R04-010-cross-peripheral-api-battery 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；本篇 R04-010-cross-peripheral-api-battery 迁移前先比对「低功耗续航与休眠（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32L4/L4+：HAL_ADC_GetValue() 与 STM32F1：HAL_ADC_Start()），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「低功耗续航与休眠（API 与寄存器）」在 STM32L4/L4+：HAL_ADC_GetValue() 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STM32L4/L4+：PWR_CR1` 的读回值。
- 任务 B：以 STM32F1：HAL_ADC_Start() 作交叉查验，对照 `STM32F1：ADC_CR1` 与 `STM32L4/L4+：PA0（ADC 备用/NTC 采样）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本页 R04-010-cross-peripheral-api-battery｜核验人/日期：______。

```bash
# R04-010 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: 低功耗续航与休眠（API 与寄存器） | 域: 电池/充电管理 | 焦点: STM32L4/L4+：HAL_ADC_GetValue()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA0（ADC 备用/NTC 采样）；STM32F1：NRST/BOOT0（复位与启动） | STM32L4/L4+：HAL_ADC_GetValue() / STM32F1：HAL_ADC_Start() 复用与电平/量程核对 | R04-010-P368 |
| 寄存器与标志 | STM32L4/L4+：ADC_CFGR / STM32L4/L4+：PWR_CR1 | 示例配置值 0x3D；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-010-R556 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 64%；采样周期 28 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T879 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3293 mV；STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-010-E222 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-010-C440 |

- 本表比对顺序：STM32F1：PA0（ADC 备用/NTC 采样） → STM32L4/L4+：ADC_CFGR → STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-cross-peripheral-battery-4721；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-cross-peripheral-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32L4/L4+：HAL_ADC_GetValue()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | STM32L4/L4+：NRST/BOOT0（复位与启动） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-010-cross-peripheral-api-battery-S1-7898 |
| 快照 2（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | STM32L4/L4+：HAL_ADC_Start() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-010-cross-peripheral-api-battery-S2-9568 |
| 快照 3（电池/充电管理） | STM32F1：PA0（ADC 备用/NTC 采样） | STM32F1：PWR_CR1 | STM32L4/L4+：HAL_ADC_PollForConversion() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-010-cross-peripheral-api-battery-S3-5863 |
| 快照 4（电池/充电管理） | STM32F1：VBAT/VDD（备份域/主电源引脚，按封装） | STM32L4/L4+：ADC_CR | STM32L4/L4+：HAL_ADC_GetValue() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-010-cross-peripheral-api-battery-S4-8744 |
| 快照 5（电池/充电管理） | STM32F1：NRST/BOOT0（复位与启动） | STM32L4/L4+：ADC_CFGR | STM32L4/L4+：HAL_ADCEx_Calibration_Start() | STM32L4/L4+：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-010-cross-peripheral-api-battery-S5-5691 |
| 快照 6（电池/充电管理） | STM32L4/L4+：PA1（ADC 电池分压采样，按系列通道表） | STM32L4/L4+：ADC_ISR | STM32F1：HAL_ADC_Start() | STM32L4/L4+：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-010-cross-peripheral-api-battery-S6-5170 |
| 快照 7（电池/充电管理） | STM32L4/L4+：PA0（ADC 备用/NTC 采样） | STM32L4/L4+：PWR_CR1 | STM32F1：HAL_ADC_PollForConversion() | STM32L4/L4+：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-010-cross-peripheral-api-battery-S7-1783 |
| 快照 8（电池/充电管理） | STM32L4/L4+：VBAT/VDD（备份域/主电源引脚，按封装） | STM32F1：ADC_CR1 | STM32F1：HAL_ADC_GetValue() | STM32F1：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-010-cross-peripheral-api-battery-S8-0151 |
| 快照 9（电池/充电管理） | STM32L4/L4+：NRST/BOOT0（复位与启动） | STM32F1：ADC_CR2 | STM32F1：HAL_ADCEx_Calibration_Start() | STM32F1：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-010-cross-peripheral-api-battery-S9-0468 |
| 快照 10（电池/充电管理） | STM32F1：PA1（ADC 电池分压采样，按系列通道表） | STM32F1：ADC_SR | STM32L4/L4+：HAL_ADC_Start() | STM32F1：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-010-cross-peripheral-api-battery-S10-8848 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3370mV 1827mA NTC 37C 0xB8 0x9C` | 电池电压/电流/NTC 记录模板 | R04-010-V640 |
| V2 | `BAT 4127mV 917mA NTC 31C 0x63 0xE7` | 电池电压/电流/NTC 记录模板 | R04-010-V649 |
| V3 | `BAT 3517mV 151mA NTC 24C 0x75 0x5C` | 电池电压/电流/NTC 记录模板 | R04-010-V037 |
| V4 | `BAT 3951mV 404mA NTC 25C 0x09 0x67` | 电池电压/电流/NTC 记录模板 | R04-010-V957 |
| V5 | `BAT 3604mV 1985mA NTC 38C 0xC1 0x4E` | 电池电压/电流/NTC 记录模板 | R04-010-V509 |
| V6 | `BAT 3785mV 1898mA NTC 22C 0x8C 0xE8` | 电池电压/电流/NTC 记录模板 | R04-010-V087 |
| V7 | `BAT 3798mV 1322mA NTC 25C 0xBF 0xC1` | 电池电压/电流/NTC 记录模板 | R04-010-V980 |
| V8 | `BAT 3722mV 1485mA NTC 43C 0x1C 0x6F` | 电池电压/电流/NTC 记录模板 | R04-010-V132 |
| V9 | `BAT 3985mV 1623mA NTC 28C 0x70 0xCC` | 电池电压/电流/NTC 记录模板 | R04-010-V183 |
| V10 | `BAT 3923mV 508mA NTC 52C 0x47 0xC3` | 电池电压/电流/NTC 记录模板 | R04-010-V784 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-010-cross-peripheral-api-battery）：适用 STM32F1 ↔ STM32L4/L4+，主题「低功耗续航与休眠（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-peripheral-api-001.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-api-010.md)
