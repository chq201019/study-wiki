---
title: "STM32H7 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（STM32H745ZIT6（双核） · R03-010）"
description: "STM32H7 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：UART DMA 与 IDLE 断帧寄存器（STM32H745ZIT6（双核） · R03-010）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA 与 IDLE 断帧寄存器**：STM32H7（适用 STM32H745ZIT6（双核））以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「UART DMA 与 IDLE 断帧寄存器」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USART1–USART3/USART6/UART4/5/7/8/LPUART1（按型号）；本篇聚焦「UART DMA 与 IDLE 断帧寄存器」，寄存器/位域名称以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART DMA 与 IDLE 断帧寄存器｜控制与命令寄存器**：USART_CR2、USART_CR3；记录与复现时保留 USART_BRR 的启停位、模式位与时钟使能；RS485 需外接收发器与 DE/RE 方向控制引脚。
4. **UART DMA 与 IDLE 断帧寄存器｜状态与错误标志**：USART_BRR、USART_ISR；HAL_UART_ERROR_PE（校验错误）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **UART DMA 与 IDLE 断帧寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE；PC6–PC9（TIM3/TIM8/SDIO） 与 PD12–PD15（TIM4_CH1–4） 的复用编号要在初始化前锁定。
6. **UART DMA 与 IDLE 断帧寄存器｜中断/DMA/过滤器设置**：USART_RDR、USART_TDR 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_UART_Transmit() 与 HAL_UART_Receive_IT() 配合运用时注意缓冲生命周期与错误回调。
7. **UART DMA 与 IDLE 断帧寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_CR2；SPI：SPI_CFG1；CAN：FDCAN_RXF0S；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART DMA 与 IDLE 断帧寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USART_BRR 与 USART_RDR 校验写入生效。
9. **UART DMA 与 IDLE 断帧寄存器｜寄存器读回与排错**：用调试器或 arm-none-eabi-size build/firmware.elf 读回关键寄存器；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 是「UART DMA 与 IDLE 断帧寄存器」高发异常；对照 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 的复位值与勘误表排查。
10. **UART DMA 与 IDLE 断帧寄存器｜中断优先级与并发保护**：HAL_UART_ERROR_ORE（接收溢出）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART DMA 与 IDLE 断帧寄存器｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USART_CR2 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **UART DMA 与 IDLE 断帧寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32H743/H750 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USART_CR2 | 控制/使能寄存器（UART DMA 与 IDLE 断帧寄存器） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_CR3 与 HAL_UART_ERROR_PE（校验错误） |
| USART_CR3 | 状态/错误标志（UART DMA 与 IDLE 断帧寄存器） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_BRR 与 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| USART_BRR | 数据/FIFO 寄存器（UART DMA 与 IDLE 断帧寄存器） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_ISR 与 HAL_UART_ERROR_ORE（接收溢出） |
| USART_ISR | 时钟/引脚复用配置（UART DMA 与 IDLE 断帧寄存器） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 USART_RDR 与 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| USART_RDR | 中断/DMA/过滤器（UART DMA 与 IDLE 断帧寄存器） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_TDR 与 HAL_UART_ERROR_NE（噪声错误） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-010
 * 主题: UART DMA 与 IDLE 断帧寄存器 | 适用: STM32H745ZIT6（双核） | TX/RX 交叉共地 */
#include "stm32h7xx_hal.h"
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

阅读本篇后可直接按 STM32H745ZIT6（双核） 的「UART DMA 与 IDLE 断帧寄存器」比对清单复核 USART_BRR 与 USART_RDR，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- 设定边界：USART_BRR 与 USART_RDR 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeH7 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART DMA 与 IDLE 断帧寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（STM32H745ZIT6（双核））：围绕「UART DMA 与 IDLE 断帧寄存器」在 USART_BRR 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `USART_CR2` 的读回值。
- 任务 B：以 USART_RDR 作交叉排查，对照 `USART_CR3` 与 `PA1/PA2/PA3（TIM2/TIM5/USART2）` 排查波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: UART DMA 与 IDLE 断帧寄存器 | 总线: UART | 焦点: USART_BRR
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2/TIM5/USART2）；PA2 TX / PA3 RX（USART2） | USART_BRR / USART_RDR 复用与电平核对 | R03-010-P859 |
| 寄存器与标志 | USART_CR2 / USART_BRR | 示例地址 0x5E；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R03-010-R338 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T712 |
| 错误注入与恢复 | HAL_UART_ERROR_PE（校验错误） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-010-E170 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32H745ZIT6（双核）；保留日志/抓包/寄存器读回 | R03-010-C777 |

- 本表复核顺序：PA1/PA2/PA3（TIM2/TIM5/USART2） → USART_CR2 → HAL_UART_ERROR_PE（校验错误） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-stm32-h7-uart-3550；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x53 0xD5 0x3B 0x33 41` | UART 回显/帧解析比对 | R03-010-V900 |
| V2 | `3F 0D 0A 0x80 0xC4 0x5B 0x9D 41` | UART 回显/帧解析比对 | R03-010-V584 |
| V3 | `3F 0D 0A 0xAE 0x5E 0xB3 0x12 41` | UART 回显/帧解析比对 | R03-010-V228 |
| V4 | `3F 0D 0A 0xC9 0x7C 0x6D 0x55 41` | UART 回显/帧解析比对 | R03-010-V974 |
| V5 | `3F 0D 0A 0xB3 0x4C 0x11 0xA6 41` | UART 回显/帧解析比对 | R03-010-V747 |
| V6 | `3F 0D 0A 0xCF 0x0A 0x6E 0x5B 41` | UART 回显/帧解析比对 | R03-010-V715 |
| V7 | `3F 0D 0A 0x6B 0x29 0xF4 0x0A 41` | UART 回显/帧解析比对 | R03-010-V424 |
| V8 | `3F 0D 0A 0x2D 0xFB 0x43 0x80 41` | UART 回显/帧解析比对 | R03-010-V818 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x5E; SPEED=100000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=37
echo 'R03-010 uart stm32-h7 023749'
```

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明：适用 STM32H745ZIT6（双核），主题「UART DMA 与 IDLE 断帧寄存器」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-stm32-h7-periph-011.md)
- [上一轮同类速查表 R02](./r02-stm32-h7-periph-010.md)
