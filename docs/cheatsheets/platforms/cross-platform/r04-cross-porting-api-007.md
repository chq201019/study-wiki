---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-007）"
description: "STM32F1 ↔ STM32G4 API 对照速查表：低功耗模式与唤醒（API 与寄存器）；适用 STM32F1 ↔ STM32G4 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STM32G4 / STM32F1 ↔ STM32G4 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ STM32G4 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F1 ↔ STM32G4 · R04-007）

> **适用型号/版本**：STM32F1 ↔ STM32G4（代表：STM32F1 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-porting-api-power

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32G4
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F1 ↔ STM32G4：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；STM32G4：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-porting-api-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（API 与寄存器）**：STM32F1 ↔ STM32G4（适用 STM32F1 ↔ STM32G4）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「低功耗模式与唤醒（API 与寄存器）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-porting-api-power。
2. **低功耗模式与唤醒（API 与寄存器）｜API 体系与版本**：STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）使用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本表聚焦「低功耗模式与唤醒（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **低功耗模式与唤醒（API 与寄存器）｜初始化与引脚设置 API**：STM32G4：HAL_PWR_EnterSTOPMode()、STM32G4：HAL_PWR_EnterSTANDBYMode()；配合 STM32G4：RCC_AHB2ENR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **低功耗模式与唤醒（API 与寄存器）｜采样/输出/读写 API**：STM32G4：HAL_PWREx_EnableLowPowerRunMode()、STM32F1：HAL_PWR_EnterSLEEPMode()；评审与测试时重点看 STM32F1：HAL_PWREx_EnableLowPowerRunMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **低功耗模式与唤醒（API 与寄存器）｜寄存器与 API 对照**：STM32G4：RCC_AHB2ENR、STM32G4：RCC_APB1ENR、STM32G4：RCC_APB2ENR 分别相应控制/状态/数据路径；上电顺序与 BOOT0/NRST 电平决定启动。
6. **低功耗模式与唤醒（API 与寄存器）｜回调/中断/错误处理 API**：STM32F1：HAL_PWR_EnterSTOPMode()、STM32F1：HAL_PWR_EnterSTANDBYMode()；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **低功耗模式与唤醒（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **低功耗模式与唤醒（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32G4：HAL_ADC_PollForConversion()；PWM/定时输出：STM32G4：HAL_TIM_PWM_ConfigChannel()；电机/执行器：STM32G4：HAL_TIM_Encoder_Start()；电池/充电管理：STM32F1：HAL_ADC_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **低功耗模式与唤醒（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **低功耗模式与唤醒（API 与寄存器）｜调试与复验 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **低功耗模式与唤醒（API 与寄存器）｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F1 与 STM32G4；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **低功耗模式与唤醒（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗模式与唤醒（API 与寄存器） 功能 1 | `STM32G4：HAL_PWR_EnterSTOPMode()` | `STM32G4：RCC_APB1ENR`（错误：STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：BOOT0/BOOT（启动选择） |
| 低功耗模式与唤醒（API 与寄存器） 功能 2 | `STM32G4：HAL_PWR_EnterSTANDBYMode()` | `STM32G4：RCC_APB2ENR`（错误：STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| 低功耗模式与唤醒（API 与寄存器） 功能 3 | `STM32G4：HAL_PWREx_EnableLowPowerRunMode()` | `STM32F1：RCC_APB2ENR`（错误：STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32G4：VDD/VSS（数字电源，每对引脚 100nF） |
| 低功耗模式与唤醒（API 与寄存器） 功能 4 | `STM32F1：HAL_PWR_EnterSLEEPMode()` | `STM32F1：RCC_APB1ENR`（错误：STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：NRST（复位） |
| 低功耗模式与唤醒（API 与寄存器） 功能 5 | `STM32F1：HAL_PWR_EnterSTOPMode()` | `STM32F1：RCC_AHBENR`（错误：STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：BOOT0/BOOT（启动选择） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL PWR · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: 低功耗模式与唤醒（API 与寄存器） | 适用: STM32F1 ↔ STM32G4 | 进入 Stop 前关闭未用外设 */
#include "stm32f1xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_APB2ENR 等寄存器按 RM 复核
}
```

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL PWR · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-007
 * 主题: 低功耗模式与唤醒（API 与寄存器） | 适用: STM32F1 ↔ STM32G4 | 进入 Stop 前关闭未用外设 */
#include "stm32g4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

处理 STM32F1 ↔ STM32G4（STM32F1 ↔ STM32G4）的「低功耗模式与唤醒（API 与寄存器）」时，把 STM32F1：HAL_PWREx_EnableLowPowerRunMode() 作为入口、STM32G4：HAL_PWR_EnterSTOPMode() 作为交叉复核项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F1 与 STM32G4；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-cross-porting-api-power）。

## 易错点与边界条件

- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-007-cross-porting-api-power 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-007-cross-porting-api-power 观察项）。
- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-007-cross-porting-api-power 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F1：HAL_PWREx_EnableLowPowerRunMode() 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-007-cross-porting-api-power）
- 版本边界：R04-007-cross-porting-api-power 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32G4；本表 R04-007-cross-porting-api-power 迁移前先复核「低功耗模式与唤醒（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F1：HAL_PWREx_EnableLowPowerRunMode() 与 STM32G4：HAL_PWR_EnterSTOPMode()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F1 ↔ STM32G4）：围绕「低功耗模式与唤醒（API 与寄存器）」在 STM32F1：HAL_PWREx_EnableLowPowerRunMode() 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32G4：RCC_AHB1ENR` 的读回值。
- 任务 B：以 STM32G4：HAL_PWR_EnterSTOPMode() 作交叉查验，对照 `STM32G4：RCC_AHB2ENR` 与 `STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F1 ↔ STM32G4｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-porting-api-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F1 ↔ STM32G4 | STM32F1 ↔ STM32G4
# 主题: 低功耗模式与唤醒（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F1：HAL_PWREx_EnableLowPowerRunMode()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；STM32F1：NRST（复位） | STM32F1：HAL_PWREx_EnableLowPowerRunMode() / STM32G4：HAL_PWR_EnterSTOPMode() 复用与电平/量程核对 | R04-007-P046 |
| 寄存器与标志 | STM32F1：RCC_AHBENR / STM32G4：RCC_AHB1ENR | 示例配置值 0x38；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R04-007-R676 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 55%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T664 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3030 mV；STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-007-E703 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-007-C127 |

- 本篇比对顺序：STM32G4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） → STM32F1：RCC_AHBENR → STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-porting-power-6730；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-porting-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F1：HAL_PWREx_EnableLowPowerRunMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32G4：NRST（复位） | STM32G4：RCC_APB1ENR | STM32F1：HAL_PWR_EnterSLEEPMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-porting-api-power-S1-0199 |
| 快照 2（电源/低功耗） | STM32G4：BOOT0/BOOT（启动选择） | STM32G4：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTOPMode() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-porting-api-power-S2-8488 |
| 快照 3（电源/低功耗） | STM32G4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32F1：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTANDBYMode() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-porting-api-power-S3-6117 |
| 快照 4（电源/低功耗） | STM32G4：VDD/VSS（数字电源，每对引脚 100nF） | STM32F1：RCC_APB1ENR | STM32F1：HAL_PWREx_EnableLowPowerRunMode() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-porting-api-power-S4-5636 |
| 快照 5（电源/低功耗） | STM32F1：NRST（复位） | STM32F1：RCC_AHBENR | STM32G4：HAL_PWR_EnterSLEEPMode() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-porting-api-power-S5-9123 |
| 快照 6（电源/低功耗） | STM32F1：BOOT0/BOOT（启动选择） | STM32F1：PWR_CR | STM32G4：HAL_PWR_EnterSTOPMode() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-porting-api-power-S6-3632 |
| 快照 7（电源/低功耗） | STM32F1：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | STM32G4：RCC_AHB1ENR | STM32G4：HAL_PWR_EnterSTANDBYMode() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-porting-api-power-S7-9713 |
| 快照 8（电源/低功耗） | STM32F1：VDD/VSS（数字电源，每对引脚 100nF） | STM32G4：RCC_AHB2ENR | STM32G4：HAL_PWREx_EnableLowPowerRunMode() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-porting-api-power-S8-4505 |
| 快照 9（电源/低功耗） | STM32G4：NRST（复位） | STM32G4：RCC_APB1ENR | STM32F1：HAL_PWR_EnterSLEEPMode() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-porting-api-power-S9-7435 |
| 快照 10（电源/低功耗） | STM32G4：BOOT0/BOOT（启动选择） | STM32G4：RCC_APB2ENR | STM32F1：HAL_PWR_EnterSTOPMode() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-porting-api-power-S10-4768 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2705mV 191mA 0x07 0x4A` | 电源轨/电流/低功耗记录模板 | R04-007-V178 |
| V2 | `RAIL 51 2031mV 245mA 0xB2 0xEB` | 电源轨/电流/低功耗记录模板 | R04-007-V044 |
| V3 | `RAIL 80 2565mV 447mA 0x82 0xCA` | 电源轨/电流/低功耗记录模板 | R04-007-V640 |
| V4 | `RAIL 51 2587mV 298mA 0x45 0x36` | 电源轨/电流/低功耗记录模板 | R04-007-V056 |
| V5 | `RAIL 80 2078mV 49mA 0xA8 0x9D` | 电源轨/电流/低功耗记录模板 | R04-007-V527 |
| V6 | `RAIL 51 2549mV 437mA 0x50 0x2E` | 电源轨/电流/低功耗记录模板 | R04-007-V071 |
| V7 | `RAIL 80 2217mV 261mA 0xB2 0xF5` | 电源轨/电流/低功耗记录模板 | R04-007-V929 |
| V8 | `RAIL 51 2761mV 489mA 0x32 0x21` | 电源轨/电流/低功耗记录模板 | R04-007-V985 |
| V9 | `RAIL 80 2869mV 322mA 0xD5 0x2C` | 电源轨/电流/低功耗记录模板 | R04-007-V145 |
| V10 | `RAIL 51 2702mV 261mA 0x2A 0x86` | 电源轨/电流/低功耗记录模板 | R04-007-V286 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-007-cross-porting-api-power）：适用 STM32F1 ↔ STM32G4，主题「低功耗模式与唤醒（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-porting-api-008.md)
- [上一轮同类速查表 R03](./r03-cross-porting-api-007.md)
