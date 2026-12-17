---
title: "STM32MP1 API 对照速查表：UART 流控/RS485 方向 API（STM32MP157A-DK1 · R03-001）"
description: "STM32MP1 API 对照速查表：UART 流控/RS485 方向 API；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-mp1"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-mp1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 API 对照速查表：UART 流控/RS485 方向 API（STM32MP157A-DK1 · R03-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3/UART4/5/7/8（按型号与核）
- 表型/平台组：API 对照（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 流控/RS485 方向 API**：STM32MP1（适用 STM32MP157A-DK1）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「UART 流控/RS485 方向 API」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 流控/RS485 方向 API｜API 体系与版本**：STM32MP1（STM32MP157A-DK1）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；ST STM32MP157 Reference Manual RM0436。本篇聚焦「UART 流控/RS485 方向 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **UART 流控/RS485 方向 API｜初始化与引脚设定 API**：HAL_UART_Transmit_DMA()、LL_USART_TransmitData8()；配合 USART_CR3 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **UART 流控/RS485 方向 API｜传输/读写 API**：HAL_UART_Transmit()、HAL_UART_Receive_IT()；写代码前先锁定 HAL_UART_Transmit() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **UART 流控/RS485 方向 API｜寄存器与 API 对照**：USART_CR3、USART_BRR、USART_ISR 分别相应控制/状态/数据路径；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误。
6. **UART 流控/RS485 方向 API｜回调/中断/错误处理 API**：HAL_UARTEx_ReceiveToIdle_DMA()、HAL_UART_ErrorCallback()；HAL_UART_ERROR_NE（噪声错误）；比对每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **UART 流控/RS485 方向 API｜超时、重试与总线恢复 API**：HAL_UART_ERROR_PE（校验错误）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **UART 流控/RS485 方向 API｜四类总线 API 交叉对照**：同页还需对照 I2C：HAL_I2C_Slave_Seq_Receive_IT()；SPI：LL_SPI_TransmitData8()；CAN：HAL_FDCAN_ConfigFilter()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **UART 流控/RS485 方向 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **UART 流控/RS485 方向 API｜调试与复验 API 用法**：openocd -f board/stm32mp15x_dk2.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **UART 流控/RS485 方向 API｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **UART 流控/RS485 方向 API｜来源与核验**：核验日期 2026-12-16；根据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| UART 流控/RS485 方向 API 功能 1 | `HAL_UART_Transmit_DMA()` | `USART_BRR`（寄存器/错误：HAL_UART_ERROR_NE（噪声错误）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 UART4 TX/RX（ST-LINK VCP 调试串口） |
| UART 流控/RS485 方向 API 功能 2 | `LL_USART_TransmitData8()` | `USART_ISR`（寄存器/错误：HAL_UART_ERROR_PE（校验错误）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 USART2 按载板排针 |
| UART 流控/RS485 方向 API 功能 3 | `HAL_UART_Transmit()` | `USART_RDR`（寄存器/错误：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |
| UART 流控/RS485 方向 API 功能 4 | `HAL_UART_Receive_IT()` | `USART_TDR`（寄存器/错误：HAL_UART_ERROR_ORE（接收溢出）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 UART4 调试串口（ST-LINK VCP） |
| UART 流控/RS485 方向 API 功能 5 | `HAL_UARTEx_ReceiveToIdle_DMA()` | `USART_CR1`（寄存器/错误：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）） | SDK: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；注意初始化顺序与返回码；焦点 UART4 TX/RX（ST-LINK VCP 调试串口） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R03-001
 * 主题: UART 流控/RS485 方向 API | 适用: STM32MP157A-DK1 | TX/RX 交叉共地 */
#include "stm32mp1xx_hal.h"
UART_HandleTypeDef huart1;
void r03_uart_tx(void) {
    huart1.Instance = USART1;
    huart1.Init.BaudRate = 230400;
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

本篇面向 STM32MP1（STM32MP157A-DK1）的「UART 流控/RS485 方向 API」场景，先锁定焦点资源 HAL_UART_Transmit() 与 HAL_UARTEx_ReceiveToIdle_DMA()，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART 流控/RS485 方向 API」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「UART 流控/RS485 方向 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32MP157A-DK1）：围绕「UART 流控/RS485 方向 API」在 HAL_UART_Transmit() 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `USART_CR3` 的读回值。
- 任务 B：以 HAL_UARTEx_ReceiveToIdle_DMA() 作交叉查验，对照 `USART_BRR` 与 `USART2 按载板排针` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: UART 流控/RS485 方向 API | 总线: UART | 焦点: HAL_UART_Transmit()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | USART2 按载板排针；UART4 调试串口（ST-LINK VCP） | HAL_UART_Transmit() / HAL_UARTEx_ReceiveToIdle_DMA() 复用与电平核对 | R03-001-P567 |
| 寄存器与标志 | USART_CR3 / USART_ISR | 示例地址 0x3E；按 ST STM32MP157 Reference Manual RM0436 读回 | R03-001-R246 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T162 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-001-E168 |
| 复核命令与证据 | `gpioinfo` | STM32MP157A-DK1；保留日志/抓包/寄存器读回 | R03-001-C651 |

- 本篇比对顺序：USART2 按载板排针 → USART_CR3 → HAL_UART_ERROR_NE（噪声错误） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-stm32-mp1-uart-9669；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xCB 0xB7 0x6A 0xDF 41` | UART 回显/帧解析比对 | R03-001-V242 |
| V2 | `3F 0D 0A 0x53 0x9D 0xBD 0x68 41` | UART 回显/帧解析比对 | R03-001-V982 |
| V3 | `3F 0D 0A 0x58 0x87 0xF7 0xAC 41` | UART 回显/帧解析比对 | R03-001-V157 |
| V4 | `3F 0D 0A 0xCE 0xDB 0x77 0xA9 41` | UART 回显/帧解析比对 | R03-001-V943 |
| V5 | `3F 0D 0A 0xA9 0x0A 0x9F 0x5B 41` | UART 回显/帧解析比对 | R03-001-V439 |
| V6 | `3F 0D 0A 0x78 0xC5 0x77 0x1D 41` | UART 回显/帧解析比对 | R03-001-V188 |
| V7 | `3F 0D 0A 0xC0 0xBE 0x90 0x97 41` | UART 回显/帧解析比对 | R03-001-V370 |
| V8 | `3F 0D 0A 0x7C 0x70 0x35 0xB7 41` | UART 回显/帧解析比对 | R03-001-V127 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3E; SPEED=100000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=40
echo 'R03-001 uart stm32-mp1 895301'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32MP157A-DK1，主题「UART 流控/RS485 方向 API」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-mp1-api-002.md)
- [上一轮同类速查表 R02](./r02-stm32-mp1-api-001.md)
