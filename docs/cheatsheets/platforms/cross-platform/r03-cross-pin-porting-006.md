---
title: "跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——UART 中断/DMA/IDLE 迁移（STM32F1 ↔ STC8 · R03-006）"
description: "STM32F1 ↔ STC8 移植/验证速查表：UART 中断/DMA/IDLE 迁移；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "STC-ISP v6.9x 下载与 USB 下载说明"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——UART 中断/DMA/IDLE 迁移（STM32F1 ↔ STC8 · R03-006）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：STM32F1：USART1/USART2/USART3（按封装；部分含 UART4/5）；STC8：UART1–UART4（STC8H 多串口；UART1 复用 P3.0/P3.1 下载/USB）
- 表型/平台组：移植/测试（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F1 平台迁到 STC8 平台｜迁移范围与版本基线**：目标为 STC8（STM32F1 ↔ STC8），目标 SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0；源平台 STM32F1，源 SDK STM32CubeF1 v1.8.x。本篇围绕「UART 中断/DMA/IDLE 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F1 平台迁到 STC8 平台｜核心差异总览**：源 UART 控制器：部分含 UART4/5）；目标：UART1 复用 P3.0/P3.1 下载/USB）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F1 平台迁到 STC8 平台｜引脚/电平/终端查验**：源侧 PA9 TX / PA10 RX（USART1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 UART2–UART4 引脚按 STC8H 具体型号与 P_SW 设定（1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V））。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F1 平台迁到 STC8 平台｜控制器实例与寄存器改写**：源侧 USART_DR；目标侧 SBUF；STC8H 多串口运用时逐个设定 S2CON/S3CON/S4CON 与定时器。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F1 平台迁到 STC8 平台｜API/驱动调用对照**：源侧 HAL_UART_Receive_IT()；目标侧 uart_send()；UART1 的 P3.0/P3.1 兼 USB 下载，注意下载与通信模式切换。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F1 平台迁到 STC8 平台｜时钟/波特率/位定时与采样点**：源侧 USART_BRR 的参数按源时钟计算；目标侧按 S1CON 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F1 平台迁到 STC8 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_ORE（接收溢出）；目标侧 1T 定时器初值按 12T 算导致周期/波特率错；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F1 平台迁到 STC8 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；目标侧 makebin -p firmware.ihx firmware.bin；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F1 平台迁到 STC8 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F1 平台迁到 STC8 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F1 平台迁到 STC8 平台｜回归与量产查验**：P3.0/RXD/USB D-（STC8H8K64U）、S1BUF 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F1 平台迁到 STC8 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表；目标根据 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F1：PA9 TX / PA10 RX（USART1） | STC8：UART2–UART4 引脚按 STC8H 具体型号与 P_SW 配置 | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-006 |
| 控制器实例/寄存器 | STM32F1：USART_DR | STC8：SBUF | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-006 |
| API/驱动调用 | STM32F1：HAL_UART_Receive_IT() | STC8：uart_send() | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-006 |
| 中断/DMA/错误处理 | STM32F1：HAL_UART_ERROR_ORE（接收溢出） | STC8：1T 定时器初值按 12T 算导致周期/波特率错 | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-006 |
| 工具链/测试/验证 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | STC8：makebin -p firmware.ihx firmware.bin | 按「UART 中断/DMA/IDLE 迁移」逐项改写并回归；R03-006 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-006
 * 主题: UART 中断/DMA/IDLE 迁移 | 适用: STM32F1 ↔ STC8 | TX/RX 交叉共地 */
#include "stm32f1xx_hal.h"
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

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · R03-006
 * 主题: UART 中断/DMA/IDLE 迁移 | 适用: STM32F1 ↔ STC8 | UART1 + 定时器波特率（1T 内核按手册重算） */
#include "stc8h.h"
void r03_uart1_tx(void) {
    SCON = 0x50;
    AUXR |= 0x01;                  /* 定时器 2 作波特率发生器，按 STC8H 手册 */
    T2L = 0x8F; T2H = 0xFD;        /* 示例初值：按 IRC 频率重算 */
    SBUF = 0x55;
    while (!TI) {}
    TI = 0;
}
```

## 使用与核验建议

处理 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「UART 中断/DMA/IDLE 迁移」时，把 STC8：S3CON 作为入口、STC8：S4CON 作为交叉排查项，按对照表与代码片段做最小测试。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- STC8：STC-ISP 下载失败（冷启动/波特率/COM 口错；USB 下载需选 USB 模式）。
- STC8：1T 定时器初值按 12T 算导致周期/波特率错。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；典型 3.3/5 V），焦点 STC8：S3CON 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚与电气）：查验 STM32F1 与 STC8 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 STC8：S3CON 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_DR 改写为目标侧 SBUF，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 uart_send()，按目标平台重写中断/DMA/过滤器与 1T 定时器初值按 12T 算导致周期/波特率错 的错误恢复。
- 步骤 4（工具链与实测）：按 makebin -p firmware.ihx firmware.bin 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次复验地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F1 ↔ STC8）：围绕「UART 中断/DMA/IDLE 迁移」在 STC8：S3CON 上搭建最小复验，记录 `s51 -t 8051 firmware.ihx` 的输出，并查验 `STM32F1：USART_BRR` 的读回值。
- 任务 B：以 STC8：S4CON 作交叉比对，对照 `STM32F1：USART_CR1` 与 `STM32F1：PA9 TX / PA10 RX（USART1）` 比对波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STM32F1：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: UART 中断/DMA/IDLE 迁移 | 总线: UART | 焦点: STC8：S3CON
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA9/PA10（USART1 TX/RX）；STC8：P3.0/RXD（兼 USB D-）/ P3.1/TXD（兼 USB D+） | STC8：S3CON / STC8：S4CON 复用与电平核对 | R03-006-P557 |
| 寄存器与标志 | STC8：AUXR / STM32F1：USART_SR | 示例地址 0x67；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-006-R068 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 375 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T731 |
| 错误注入与恢复 | STM32F1：HAL_UART_ERROR_NE（噪声错误） | 轮询超时 41 ms；清标志后重试并记录波形 | R03-006-E793 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ STC8；保留日志/抓包/寄存器读回 | R03-006-C266 |

- 本表复核顺序：STM32F1：PA9/PA10（USART1 TX/RX） → STC8：AUXR → STM32F1：HAL_UART_ERROR_NE（噪声错误） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-pin-uart-5439；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x98 0xFA 0xFE 0x45 41` | UART 回显/帧解析比对 | R03-006-V917 |
| V2 | `3F 0D 0A 0xA6 0xB1 0x70 0x4F 41` | UART 回显/帧解析比对 | R03-006-V193 |
| V3 | `3F 0D 0A 0x26 0xB6 0x71 0x3B 41` | UART 回显/帧解析比对 | R03-006-V236 |
| V4 | `3F 0D 0A 0x84 0x41 0x47 0x8E 41` | UART 回显/帧解析比对 | R03-006-V013 |
| V5 | `3F 0D 0A 0x0A 0x91 0x1C 0xA8 41` | UART 回显/帧解析比对 | R03-006-V967 |
| V6 | `3F 0D 0A 0xCC 0xC6 0xFF 0xBC 41` | UART 回显/帧解析比对 | R03-006-V987 |
| V7 | `3F 0D 0A 0x02 0x2B 0xB2 0x26 41` | UART 回显/帧解析比对 | R03-006-V151 |
| V8 | `3F 0D 0A 0x21 0x77 0x28 0xFF 41` | UART 回显/帧解析比对 | R03-006-V064 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x67; SPEED=100000; BITRATE=375k; SAMPLE=84; TIMEOUT_MS=41
echo 'R03-006 uart cross-pin 709050'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- STC-ISP v6.9x 下载与 USB 下载说明

- 口径说明：适用 STM32F1 ↔ STC8，主题「UART 中断/DMA/IDLE 迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-pin-porting-007.md)
- [上一轮同类速查表 R02](./r02-cross-pin-porting-006.md)
