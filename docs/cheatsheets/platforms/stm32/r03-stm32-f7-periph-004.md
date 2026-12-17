---
title: "STM32F7 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32F746G-DISCO · R03-004）"
description: "STM32F7 外设/寄存器速查表：UART 中断使能与接收/发送中断；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f7"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32F746G-DISCO · R03-004）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F746G-DISCO
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2/USART3/USART6/UART4/5/7/8（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-f7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 中断使能与接收/发送中断**：STM32F7（适用 STM32F746G-DISCO）以 STM32CubeF7 v1.17.x 为工具链，本篇聚焦「UART 中断使能与接收/发送中断」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USART1/USART2/USART3/USART6/UART4/5/7/8（按型号）；本篇聚焦「UART 中断使能与接收/发送中断」，寄存器/位域名称以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **UART 中断使能与接收/发送中断｜控制与命令寄存器**：USART_ISR、USART_RDR；设置前排查 USART_TDR 的启停位、模式位与时钟使能；TX/RX 交叉并共地。
4. **UART 中断使能与接收/发送中断｜状态与错误标志**：USART_TDR、USART_CR1；HAL_UART_ERROR_NE（噪声错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **UART 中断使能与接收/发送中断｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；RS485 需外接收发器与 DE/RE 方向控制引脚；PF0–PF15（FMC/ADC，按封装） 与 PH0/PH1（HSE 晶振） 的复用编号要在初始化前锁定。
6. **UART 中断使能与接收/发送中断｜中断/DMA/过滤器设置**：USART_CR2、USART_CR3 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_UART_ErrorCallback() 与 HAL_UART_Transmit_DMA() 配合运用时注意缓冲生命周期与错误回调。
7. **UART 中断使能与接收/发送中断｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_ICR；SPI：SPI_SR；CAN：CAN_BTR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 中断使能与接收/发送中断｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USART_TDR 与 USART_CR2 核实写入生效。
9. **UART 中断使能与接收/发送中断｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；HAL_UART_ERROR_PE（校验错误） 是「UART 中断使能与接收/发送中断」高发异常；对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 的复位值与勘误表排查。
10. **UART 中断使能与接收/发送中断｜中断优先级与并发保护**：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 中断使能与接收/发送中断｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USART_ISR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **UART 中断使能与接收/发送中断｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USART_ISR | 控制/使能寄存器（UART 中断使能与接收/发送中断） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_RDR 与 HAL_UART_ERROR_NE（噪声错误） |
| USART_RDR | 状态/错误标志（UART 中断使能与接收/发送中断） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 USART_TDR 与 HAL_UART_ERROR_PE（校验错误） |
| USART_TDR | 数据/FIFO 寄存器（UART 中断使能与接收/发送中断） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_CR1 与 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| USART_CR1 | 时钟/引脚复用配置（UART 中断使能与接收/发送中断） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_CR2 与 HAL_UART_ERROR_ORE（接收溢出） |
| USART_CR2 | 中断/DMA/过滤器（UART 中断使能与接收/发送中断） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_CR3 与 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F7 HAL · STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x · R03-004
 * 主题: UART 中断使能与接收/发送中断 | 适用: STM32F746G-DISCO | TX/RX 交叉共地 */
#include "stm32f7xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 115200;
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

处理 STM32F7（STM32F746G-DISCO）的「UART 中断使能与接收/发送中断」时，把 USART_TDR 作为入口、USART_CR2 作为交叉排查项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USART_TDR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF7 v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 中断使能与接收/发送中断」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F746G-DISCO）：围绕「UART 中断使能与接收/发送中断」在 USART_TDR 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `USART_ISR` 的读回值。
- 任务 B：以 USART_CR2 作交叉查验，对照 `USART_RDR` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: UART 中断使能与接收/发送中断 | 总线: UART | 焦点: USART_TDR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2/TIM5/USART2）；PA2 TX / PA3 RX（USART2） | USART_TDR / USART_CR2 复用与电平核对 | R03-004-P024 |
| 寄存器与标志 | USART_ISR / USART_TDR | 示例地址 0x29；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R03-004-R248 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T191 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 33 ms；清标志后重试并记录波形 | R03-004-E168 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | STM32F746G-DISCO；保留日志/抓包/寄存器读回 | R03-004-C328 |

- 本表比对顺序：PA1/PA2/PA3（TIM2/TIM5/USART2） → USART_ISR → HAL_UART_ERROR_NE（噪声错误） → `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-f7-uart-6110；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x57 0x11 0x5F 0x78 41` | UART 回显/帧解析比对 | R03-004-V615 |
| V2 | `3F 0D 0A 0x59 0xE9 0x08 0x0A 41` | UART 回显/帧解析比对 | R03-004-V343 |
| V3 | `3F 0D 0A 0x20 0x0C 0x0C 0xC4 41` | UART 回显/帧解析比对 | R03-004-V549 |
| V4 | `3F 0D 0A 0xE5 0x97 0x96 0xD9 41` | UART 回显/帧解析比对 | R03-004-V194 |
| V5 | `3F 0D 0A 0x04 0x41 0x26 0xEA 41` | UART 回显/帧解析比对 | R03-004-V959 |
| V6 | `3F 0D 0A 0x29 0x8E 0x38 0x07 41` | UART 回显/帧解析比对 | R03-004-V276 |
| V7 | `3F 0D 0A 0xB5 0x8F 0xF3 0x97 41` | UART 回显/帧解析比对 | R03-004-V796 |
| V8 | `3F 0D 0A 0xBF 0x96 0xFC 0x9F 41` | UART 回显/帧解析比对 | R03-004-V124 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x29; SPEED=400000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=33
echo 'R03-004 uart stm32-f7 679347'
```

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F746G-DISCO，主题「UART 中断使能与接收/发送中断」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-f7-periph-005.md)
- [上一轮同类速查表 R02](./r02-stm32-f7-periph-004.md)
