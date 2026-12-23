---
title: "STM32WB/WL API 对照速查表：RTC/低功耗定时 API（Nucleo-WB55RG）"
description: "STM32WB/WL API 对照速查表：RTC/低功耗定时 API；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/timer"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / Nucleo-WB55RG / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL API 对照速查表：RTC/低功耗定时 API（Nucleo-WB55RG）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗定时 API / API 体系与版本**：STM32WB/WL（Nucleo-WB55RG）使用 STM32CubeWB v1.17.x；本篇版本手册。本表聚焦「RTC/低功耗定时 API」，对比初始化、中断、定时器/PWM、低功耗与错误处理 API；不同 SDK 版本函数名/参数可能变化。
2. **GPIO 设置与读写 API · RTC/低功耗定时 API**：HAL_Delay、HAL_RCC_OscConfig、HAL_GPIO_Init；配合 GPIOA_IDR/ODR 理解底层；初始化后回读输入/输出状态，注意引脚复用与上下拉参数。
3. **中断注册与回调 API（RTC/低功耗定时 API）**：HAL_GPIO_WritePin、HAL_GPIO_ReadPin；双核通信使用 IPCC 中断与 HSEM 硬件信号量；中断回调运行在 ISR 上下文，防止阻塞/打印/动态分配，清除标志并使用队列/原子标志通知任务。
4. **RTC/低功耗定时 API｜定时器与 PWM API**：HAL_GPIO_TogglePin、HAL_GPIO_EXTI_Callback；RTC 独立；支持死区/刹车/编码器模式；注意周期/占空比单位与定时器时钟源，修改频率时同步更新比较值。
5. **RTC/低功耗定时 API / 低功耗与唤醒 API**：HAL_NVIC_SetPriority、HAL_NVIC_EnableIRQ；WL：Sleep / Stop 0/1/2 / Standby（含 SUBGHZ 低功耗）；进入前设置唤醒源并保存状态，唤醒后恢复时钟/外设，RTOS 下注意 tick 丢失与任务调度恢复。
6. **初始化顺序与依赖 · RTC/低功耗定时 API**：先初始化时钟/电源与引脚复用，再初始化外设和中断，最后使能输出/启动定时器；外设依赖的引脚、DMA 通道、中断优先级在初始化前规划，失败时按返回码回滚。
7. **返回值与错误处理（RTC/低功耗定时 API）**：HSEM 未释放导致双核死锁；查验每个 API 返回值/错误码，勿把失败当成功继续设定；日志中记录模块名、引脚/通道、参数值与 SDK 版本，便于复现。
8. **RTC/低功耗定时 API｜ISR、RTOS 与并发模型**：裸机 super-loop 与中断配合时用 volatile 标志/环形缓冲；RTOS 使用信号量/队列/任务通知，中断优先级不得调用阻塞 API；共享外设访问加互斥，临界区尽量短。
9. **RTC/低功耗定时 API / 不同层/框架 API 对照**：对比底层寄存器、LL/DriverLib 与 HAL/高层 API 的行为差异（时钟使能、上下拉、复用、返回码）；同一页面只标注 STM32WB/WL 相应 SDK 名称，跨平台对照表单独成表以免混用。
10. **调试与复验 API 用法 · RTC/低功耗定时 API**：openocd -f interface/stlink.cfg -f target/stm32wbx.cfg；结合 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 复验输出/日志；对 PWM/定时器用示波器或回调计数复验频率与占空比，对中断用边沿计数复验是否丢事件。
11. **迁移与 API 替换（RTC/低功耗定时 API）**：迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；替换 SDK/平台时先列出本篇 API 与寄存器的相应关系，逐项重写初始化、回调注册、时钟与低功耗调用，并保留最小测试用例。
12. **RTC/低功耗定时 API｜来源与核验**：核验日期 2026-12-16；基于 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/LL 对照 | 注意 |
| --- | --- | --- | --- |
| RTC/低功耗定时 API 功能 1 | `HAL_Delay()` | `HAL_RCC_OscConfig()` | 本篇 SDK：STM32CubeWB v1.17.x；焦点 HAL_Delay；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 2 | `HAL_RCC_OscConfig()` | `HAL_GPIO_Init()` | 本表 SDK：STM32CubeWB v1.17.x；焦点 HAL_Delay；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 3 | `HAL_GPIO_Init()` | `HAL_GPIO_WritePin()` | 本表 SDK：STM32CubeWB v1.17.x；焦点 HAL_Delay；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 4 | `HAL_GPIO_WritePin()` | `HAL_GPIO_ReadPin()` | 本表 SDK：STM32CubeWB v1.17.x；焦点 HAL_Delay；注意初始化顺序与返回码 |
| RTC/低功耗定时 API 功能 5 | `HAL_GPIO_ReadPin()` | `HAL_GPIO_TogglePin()` | 本篇 SDK：STM32CubeWB v1.17.x；焦点 HAL_Delay；注意初始化顺序与返回码 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL EXTI · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · Nucleo-WB55RG · 
 * 主题: RTC/低功耗定时 API | 焦点: HAL_Delay() */
#include "stm32wbxx_hal.h"
void r02_exti_init(void) {
    __HAL_RCC_GPIOA_CLK_ENABLE();
    /* 按目标系列使能 EXTI 与端口选择寄存器时钟 */
    GPIO_InitTypeDef g = {0};
    g.Pin = GPIO_PIN_2; g.Mode = GPIO_MODE_IT_FALLING; g.Pull = GPIO_PULLUP;
    HAL_GPIO_Init(GPIOA, &g);
    HAL_NVIC_SetPriority(EXTI2_IRQn, 2, 0);
    HAL_NVIC_EnableIRQ(EXTI2_IRQn);
}
```

## 使用与核验建议

围绕 STM32WB/WL 的「RTC/低功耗定时 API」，先在实板或仿真中复验 HAL_Delay，再对照 HAL_GPIO_Init 与下方表格完成设置复核。迁移到同系列相邻型号/其他平台前先查验本篇寄存器与引脚差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HSEM 未释放导致双核死锁。
- Stop 模式被射频协议栈阻止或无法唤醒。
- RCC 外设时钟未使能，寄存器写入无效。
- 复现边界：的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表寄存器与引脚差异；迁移前先查验本表「RTC/低功耗定时 API」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Nucleo-WB55RG）：围绕「RTC/低功耗定时 API」在 HAL_Delay 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并查验 `GPIOA_PUPDR` 的读回值。
- 任务 B：以 HAL_GPIO_Init 作交叉查验，对照 `TIM16_CCMR1` 与 `EXTI4` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「TIM1 PWM 无输出（BDTR.MOE=0）」边界场景，按本页定位步骤排查并用 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: RTC/低功耗定时 API | 焦点: HAL_Delay()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
echo 'verify  done'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：本页围绕「RTC/低功耗定时 API」整理，焦点 HAL_Delay；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-stm32-wb-wl-api-004.md)

---

**上一篇**：[STM32WB/WL API 对照速查表：看门狗 API（STM32WB55CGU6](./r02-stm32-wb-wl-api-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32WB/WL API 对照速查表：外设时钟配置 API（STM32WL55JCI6](./r02-stm32-wb-wl-api-004.md)
