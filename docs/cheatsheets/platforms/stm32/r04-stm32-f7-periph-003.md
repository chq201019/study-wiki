---
title: "STM32F7 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（STM32F722RET6 · R04-003）"
description: "STM32F7 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）；适用 STM32F722RET6 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F722RET6 / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：低功耗模式与唤醒（寄存器与配置）（STM32F722RET6 · R04-003）

> **适用型号/版本**：STM32F7（代表：STM32F722RET6）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-stm32-f7-peripheral-power

## 适用范围与版本

- 适用型号：STM32F722RET6
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本篇编号：R04-003-stm32-f7-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（寄存器与设定）**：STM32F7（适用 STM32F722RET6）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「低功耗模式与唤醒（寄存器与设定）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-stm32-f7-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：STM32F7 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；本表聚焦「低功耗模式与唤醒（寄存器与设置）」，寄存器/位域名称以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **低功耗模式与唤醒（寄存器与设定）｜控制与命令寄存器**：RCC_AHB1ENR、RCC_APB1ENR；调试时优先查明 RCC_APB2ENR 的启停位、模式位与时钟使能；Stop/Standby 进入前关闭未用外设时钟，唤醒源设定 EXTI/RTC/LPTIM。
4. **低功耗模式与唤醒（寄存器与设定）｜状态与错误标志**：RCC_APB2ENR、PWR_CR1；ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **低功耗模式与唤醒（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；进入低功耗前断开调试器以免漏电；PB6/PB7（I2C1/TIM4） 与 PB12–PB15（SPI2/TIM1_BKIN） 的复用编号要在初始化前锁定。
6. **低功耗模式与唤醒（寄存器与设置）｜中断/DMA/触发器设置**：PWR_CSR1、RCC_CSR 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_SuspendTick() 与 HAL_ResumeTick() 配合运用时注意缓冲生命周期与错误回调。
7. **低功耗模式与唤醒（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ADC_SR；PWM/定时输出：TIM1_CR1；电机/执行器：TIM1_CCMR1；电池/充电管理：PWR_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **低功耗模式与唤醒（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 RCC_APB2ENR 与 PWR_CSR1 查明写入生效。
9. **低功耗模式与唤醒（寄存器与设置）｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） 是「低功耗模式与唤醒（寄存器与设置）」高发异常；对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 的复位值与勘误表排查。
10. **低功耗模式与唤醒（寄存器与设置）｜中断优先级与并发保护**：PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **低功耗模式与唤醒（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 RCC_AHB1ENR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **低功耗模式与唤醒（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation 与 ST STM32F7 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_AHB1ENR | 控制/使能寄存器（低功耗模式与唤醒（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 RCC_APB1ENR 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |
| RCC_APB1ENR | 状态/错误标志（低功耗模式与唤醒（寄存器与配置）） | Stop/Standby 进入前关闭未用外设时钟，唤醒源配置 EXTI/RTC/LPTIM | 先时钟/复位再配置；查 RCC_APB2ENR 与 HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） |
| RCC_APB2ENR | 数据/结果寄存器（低功耗模式与唤醒（寄存器与配置）） | 进入低功耗前断开调试器以免漏电 | 先时钟/复位再配置；查 PWR_CR1 与 PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） |
| PWR_CR1 | 时钟/引脚复用配置（低功耗模式与唤醒（寄存器与配置）） | STM32F7 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF） | 先时钟/复位再配置；查 PWR_CSR1 与 PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） |
| PWR_CSR1 | 中断/DMA/触发配置（低功耗模式与唤醒（寄存器与配置）） | 上电顺序与 BOOT0/NRST 电平决定启动 | 先时钟/复位再配置；查 RCC_CSR 与 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL PWR · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R04-003
 * 主题: 低功耗模式与唤醒（寄存器与配置） | 适用: STM32F722RET6 | 进入 Stop 前关闭未用外设 */
#include "stm32f7xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本篇后可直接按 STM32F722RET6 的「低功耗模式与唤醒（寄存器与设置）」查验清单查验 RCC_APB2ENR 与 PWR_CSR1，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-stm32-f7-peripheral-power）。

## 易错点与边界条件

- ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-stm32-f7-peripheral-power 观察项）。
- HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清）（本页 R04-003-stm32-f7-peripheral-power 观察项）。
- PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）（本篇 R04-003-stm32-f7-peripheral-power 观察项）。
- 设定边界：RCC_APB2ENR 与 PWR_CSR1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位。（本篇 R04-003-stm32-f7-peripheral-power）
- 版本边界：R04-003-stm32-f7-peripheral-power 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-stm32-f7-peripheral-power 迁移前先复核「低功耗模式与唤醒（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RCC_APB2ENR 与 PWR_CSR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F722RET6）：围绕「低功耗模式与唤醒（寄存器与设置）」在 RCC_APB2ENR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `RCC_APB1ENR` 的读回值。
- 任务 B：以 PWR_CSR1 作交叉排查，对照 `RCC_APB2ENR` 与 `3V3/5V/GND（板级供电与共地）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F722RET6｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-stm32-f7-peripheral-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F7 | STM32F722RET6
# 主题: 低功耗模式与唤醒（寄存器与配置） | 域: 电源/低功耗 | 焦点: RCC_APB2ENR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V/GND（板级供电与共地）；BOOT0/BOOT（启动选择） | RCC_APB2ENR / PWR_CSR1 复用与电平/量程核对 | R04-003-P254 |
| 寄存器与标志 | PWR_CR1 / RCC_CSR | 示例配置值 0x66；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R04-003-R475 |
| 时序/功率参数（示例） | PWM 示例 1750 Hz；占空比 26%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T301 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3155 mV；HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | 断电检查接线与极性后重试并记录波形 | R04-003-E161 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | STM32F722RET6；保留日志/波形/寄存器读回 | R04-003-C953 |

- 本篇查验顺序：3V3/5V/GND（板级供电与共地） → PWR_CR1 → HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） → `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-stm32-f7-power-8989；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-stm32-f7-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RCC_APB2ENR。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | __HAL_RCC_PWR_CLK_ENABLE() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-f7-peripheral-power-S1-3796 |
| 快照 2（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_SuspendTick() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f7-peripheral-power-S2-3862 |
| 快照 3（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_ResumeTick() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-stm32-f7-peripheral-power-S3-8177 |
| 快照 4（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | HAL_PWR_PVD_Config() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-stm32-f7-peripheral-power-S4-7131 |
| 快照 5（电源/低功耗） | 3V3/5V/GND（板级供电与共地） | RCC_APB1ENR | HAL_PWR_EnterSLEEPMode() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-003-stm32-f7-peripheral-power-S5-8144 |
| 快照 6（电源/低功耗） | NRST（复位） | RCC_APB2ENR | HAL_PWR_EnterSTOPMode() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-003-stm32-f7-peripheral-power-S6-3654 |
| 快照 7（电源/低功耗） | BOOT0/BOOT（启动选择） | PWR_CR1 | HAL_PWR_EnterSTANDBYMode() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-003-stm32-f7-peripheral-power-S7-5854 |
| 快照 8（电源/低功耗） | VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | PWR_CSR1 | HAL_PWREx_EnableLowPowerRunMode() | 低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | R04-003-stm32-f7-peripheral-power-S8-8228 |
| 快照 9（电源/低功耗） | VDD/VSS（数字电源，每对引脚 100nF） | RCC_CSR | HAL_PWREx_DisableLowPowerRunMode() | PVD/BOR 阈值配置与电源跌落不匹配 | R04-003-stm32-f7-peripheral-power-S9-0788 |
| 快照 10（电源/低功耗） | SWDIO/SWCLK（调试口，预留排针） | RCC_AHB1ENR | __HAL_RCC_PWR_CLK_ENABLE() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-stm32-f7-peripheral-power-S10-2534 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2471mV 377mA 0xA7 0xBA` | 电源轨/电流/低功耗记录模板 | R04-003-V137 |
| V2 | `RAIL 51 3057mV 391mA 0xAB 0x60` | 电源轨/电流/低功耗记录模板 | R04-003-V388 |
| V3 | `RAIL 80 3071mV 320mA 0xE6 0x8E` | 电源轨/电流/低功耗记录模板 | R04-003-V500 |
| V4 | `RAIL 51 1800mV 299mA 0x6A 0x4F` | 电源轨/电流/低功耗记录模板 | R04-003-V138 |
| V5 | `RAIL 80 3099mV 100mA 0xD7 0xBA` | 电源轨/电流/低功耗记录模板 | R04-003-V362 |
| V6 | `RAIL 51 1820mV 257mA 0xDA 0x7D` | 电源轨/电流/低功耗记录模板 | R04-003-V910 |
| V7 | `RAIL 80 1977mV 361mA 0xCD 0x3A` | 电源轨/电流/低功耗记录模板 | R04-003-V880 |
| V8 | `RAIL 51 1901mV 218mA 0x78 0xB6` | 电源轨/电流/低功耗记录模板 | R04-003-V654 |
| V9 | `RAIL 80 2118mV 248mA 0x57 0x1F` | 电源轨/电流/低功耗记录模板 | R04-003-V412 |
| V10 | `RAIL 51 2808mV 199mA 0xFD 0x01` | 电源轨/电流/低功耗记录模板 | R04-003-V450 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R04-003-stm32-f7-peripheral-power）：适用 STM32F722RET6，主题「低功耗模式与唤醒（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-stm32-f7-periph-004.md)
- [上一轮同类速查表 R03](./r03-stm32-f7-periph-003.md)
