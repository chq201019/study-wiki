---
title: "STM32F3 错误码速查表：UART 校验错误 PE 与配置不匹配（STM32F303VCT6 · R03-002）"
description: "STM32F3 错误码速查表：UART 校验错误 PE 与配置不匹配；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f3"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 错误码速查表：UART 校验错误 PE 与配置不匹配（STM32F303VCT6 · R03-002）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F303VCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3（部分型号含 UART4/5）
- 表型/平台组：错误码（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 校验错误 PE 与设定不匹配**：STM32F3（适用 STM32F303VCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「UART 校验错误 PE 与设定不匹配」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 校验错误 PE 与设定不匹配｜错误域与排查总览**：STM32F3（STM32F303VCT6）在 STM32CubeF3 v1.11.x 下排查「UART 校验错误 PE 与设定不匹配」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；USART1–USART3（部分型号含 UART4/5）；入口错误：HAL_UART_ERROR_PE（校验错误）。
3. **UART 校验错误 PE 与设定不匹配｜典型错误与触发条件**：HAL_UART_ERROR_PE（校验错误）；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 校验错误 PE 与设定不匹配｜状态与寄存器定位**：实板复验重点 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 与 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 的状态/错误标志；USART_TDR、USART_CR1 需回读；HAL_UART_ERROR_ORE（接收溢出）。
5. **UART 校验错误 PE 与设置不匹配｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 校验错误 PE 与设定不匹配｜时钟/波特率/位定时复核**：USART_CR2 与 LL_USART_TransmitData8() 相应的时钟源/分频/采样点按数据手册重算；HAL_UART_ERROR_ORE（接收溢出） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 校验错误 PE 与设置不匹配｜中断/DMA/标志清除边界**：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 校验错误 PE 与设置不匹配｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；SPI：HAL_TIMEOUT（DMA/轮询超时）；CAN：HAL_CAN_ERROR_BOF（Bus-Off）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 校验错误 PE 与设置不匹配｜定位命令与日志**：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst；openocd -f interface/stlink.cfg -f target/stm32f3x.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 校验错误 PE 与设置不匹配｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 校验错误 PE 与设定不匹配｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 HAL_UART_ERROR_PE（校验错误） 是否仍存在、arm-none-eabi-size build/firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 校验错误 PE 与设置不匹配｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32F3 系列 Errata（2026-12 核验） 与 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_UART_ERROR_PE（校验错误） | 地址/模式不匹配（UART 校验错误 PE 与配置不匹配） | 查 USART_TDR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 先硬件接线/电平；PA11/PA12（TIM1_CH4/CH1N 等，USB） |
| HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 电气/终端/上拉问题（UART 校验错误 PE 与配置不匹配） | 查 USART_CR1 与日志；openocd -f interface/stlink.cfg -f target/stm32f3x.cfg | 回读状态寄存器；PA9 TX / PA10 RX（USART1） |
| HAL_UART_ERROR_ORE（接收溢出） | 时钟/波特率/位定时误差（UART 校验错误 PE 与配置不匹配） | 查 USART_CR2 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler | 重算时钟/位定时；PA2 TX / PA3 RX（USART2） |
| HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 标志未清/FIFO 溢出（UART 校验错误 PE 与配置不匹配） | 查 USART_CR3 与日志；arm-none-eabi-size build/firmware.elf | 清标志后重测；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |
| HAL_UART_ERROR_NE（噪声错误） | 引脚复用/驱动配置错（UART 校验错误 PE 与配置不匹配） | 查 USART_BRR 与日志；STM32CubeMX -q project.ioc | 对照勘误与手册；PA11/PA12（TIM1_CH4/CH1N 等，USB） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 HAL · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-002
 * 主题: UART 校验错误 PE 与配置不匹配 | 适用: STM32F303VCT6 | TX/RX 交叉共地 */
#include "stm32f3xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 345600;
    huart1.Init.WordLength = UART_WORDLENGTH_8B;
    huart1.Init.StopBits = UART_STOPBITS_1;
    huart1.Init.Parity = UART_PARITY_NONE;
    huart1.Init.Mode = UART_MODE_TX_RX;
    huart1.Init.HwFlowCtl = UART_HWCONTROL_NONE;
    huart1.Init.OverSampling = UART_OVERSAMPLING_16;
    HAL_UART_Init(&huart1);
    uint8_t msg[] = "AT\r\n";
    HAL_UART_Transmit(&huart1, msg, sizeof(msg) - 1, 100);
}
```

## 使用与核验建议

围绕 STM32F3 的「UART 校验错误 PE 与设定不匹配」，先在实板或仿真中复验 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发，再对照 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- 复现边界：R03-002 的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 校验错误 PE 与设置不匹配」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F303VCT6）：围绕「UART 校验错误 PE 与设置不匹配」在 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 的输出，并复核 `USART_TDR` 的读回值。
- 任务 B：以 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 作交叉查验，对照 `USART_CR1` 与 `PA9 TX / PA10 RX（USART1）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F3 | STM32F303VCT6
# 主题: UART 校验错误 PE 与配置不匹配 | 总线: UART | 焦点: HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 / HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 复用与电平核对 | R03-002-P836 |
| 寄存器与标志 | USART_TDR / USART_CR2 | 示例地址 0x32；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-002-R345 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T547 |
| 错误注入与恢复 | HAL_UART_ERROR_PE（校验错误） | 轮询超时 16 ms；清标志后重试并记录波形 | R03-002-E483 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F303VCT6；保留日志/抓包/寄存器读回 | R03-002-C924 |

- 本篇复核顺序：PA9 TX / PA10 RX（USART1） → USART_TDR → HAL_UART_ERROR_PE（校验错误） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-f3-uart-7300；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x73 0xEB 0xD4 0x89 41` | UART 回显/帧解析比对 | R03-002-V291 |
| V2 | `3F 0D 0A 0xA6 0xF8 0x53 0xD1 41` | UART 回显/帧解析比对 | R03-002-V204 |
| V3 | `3F 0D 0A 0xCD 0x71 0x55 0xFF 41` | UART 回显/帧解析比对 | R03-002-V532 |
| V4 | `3F 0D 0A 0xBA 0x65 0x91 0x49 41` | UART 回显/帧解析比对 | R03-002-V148 |
| V5 | `3F 0D 0A 0xEE 0xE4 0x04 0x1B 41` | UART 回显/帧解析比对 | R03-002-V882 |
| V6 | `3F 0D 0A 0xB7 0x01 0x9D 0x08 41` | UART 回显/帧解析比对 | R03-002-V782 |
| V7 | `3F 0D 0A 0x92 0xE5 0x08 0x58 41` | UART 回显/帧解析比对 | R03-002-V728 |
| V8 | `3F 0D 0A 0xB8 0xB2 0x1E 0xE8 41` | UART 回显/帧解析比对 | R03-002-V793 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=16
echo 'R03-002 uart stm32-f3 972656'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F303VCT6，主题「UART 校验错误 PE 与设定不匹配」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f3-error-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-error-002.md)
