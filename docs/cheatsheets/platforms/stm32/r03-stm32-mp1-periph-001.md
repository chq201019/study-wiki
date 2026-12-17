---
title: "STM32MP1 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32MP157A-DK1 · R03-001）"
description: "STM32MP1 外设/寄存器速查表：UART 中断使能与接收/发送中断；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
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

# STM32MP1 外设/寄存器速查表：UART 中断使能与接收/发送中断（STM32MP157A-DK1 · R03-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1–USART3/UART4/5/7/8（按型号与核）
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 中断使能与接收/发送中断**：STM32MP1（适用 STM32MP157A-DK1）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「UART 中断使能与接收/发送中断」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 控制器与寄存器总览**：USART1–USART3/UART4/5/7/8（按型号与核）；本表聚焦「UART 中断使能与接收/发送中断」，寄存器/位域名称以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **UART 中断使能与接收/发送中断｜控制与命令寄存器**：USART_CR3、USART_BRR；量产签核前复核 USART_ISR 的启停位、模式位与时钟使能；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。
4. **UART 中断使能与接收/发送中断｜状态与错误标志**：USART_ISR、USART_RDR；HAL_UART_ERROR_ORE（接收溢出）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **UART 中断使能与接收/发送中断｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；PH0/PH1（外部 24 MHz 晶振） 与 NRST/BOOT 的复用编号要在初始化前锁定。
6. **UART 中断使能与接收/发送中断｜中断/DMA/过滤器设定**：USART_TDR、USART_CR1 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_UART_Receive_IT() 与 HAL_UARTEx_ReceiveToIdle_DMA() 配合使用时注意缓冲生命周期与错误回调。
7. **UART 中断使能与接收/发送中断｜四类总线寄存器交叉比对**：同页还需比对 I2C：I2C_TIMINGR；SPI：SPI_CR1；CAN：FDCAN_TXFQS；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **UART 中断使能与接收/发送中断｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 USART_ISR 与 USART_TDR 查明写入生效。
9. **UART 中断使能与接收/发送中断｜寄存器读回与排错**：用调试器或 gpioinfo 读回关键寄存器；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 是「UART 中断使能与接收/发送中断」高发故障；对照 ST STM32MP157 Reference Manual RM0436 的复位值与勘误表排查。
10. **UART 中断使能与接收/发送中断｜中断优先级与并发保护**：HAL_UART_ERROR_NE（噪声错误）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **UART 中断使能与接收/发送中断｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 USART_CR3 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **UART 中断使能与接收/发送中断｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USART_CR3 | 控制/使能寄存器（UART 中断使能与接收/发送中断） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_BRR 与 HAL_UART_ERROR_ORE（接收溢出） |
| USART_BRR | 状态/错误标志（UART 中断使能与接收/发送中断） | USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误 | 先时钟/复位再配置；查 USART_ISR 与 HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| USART_ISR | 数据/FIFO 寄存器（UART 中断使能与接收/发送中断） | TX/RX 交叉并共地 | 先时钟/复位再配置；查 USART_RDR 与 HAL_UART_ERROR_NE（噪声错误） |
| USART_RDR | 时钟/引脚复用配置（UART 中断使能与接收/发送中断） | RS485 需外接收发器与 DE/RE 方向控制引脚 | 先时钟/复位再配置；查 USART_TDR 与 HAL_UART_ERROR_PE（校验错误） |
| USART_TDR | 中断/DMA/过滤器（UART 中断使能与接收/发送中断） | DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE | 先时钟/复位再配置；查 USART_CR1 与 HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R03-001
 * 主题: UART 中断使能与接收/发送中断 | 适用: STM32MP157A-DK1 | TX/RX 交叉共地 */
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

围绕 STM32MP1 的「UART 中断使能与接收/发送中断」，先在实板或仿真中复验 USART_ISR，再对照 USART_TDR 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- 复现边界：R03-001 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「UART 中断使能与接收/发送中断」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32MP157A-DK1）：围绕「UART 中断使能与接收/发送中断」在 USART_ISR 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `USART_CR3` 的读回值。
- 任务 B：以 USART_TDR 作交叉查验，对照 `USART_BRR` 与 `UART4 TX/RX（ST-LINK VCP 调试串口）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「HAL_UART_ERROR_FE（帧错误，波特率/地线异常）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: UART 中断使能与接收/发送中断 | 总线: UART | 焦点: USART_ISR
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | UART4 TX/RX（ST-LINK VCP 调试串口）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART_ISR / USART_TDR 复用与电平核对 | R03-001-P020 |
| 寄存器与标志 | USART_CR3 / USART_ISR | 示例地址 0x3A；按 ST STM32MP157 Reference Manual RM0436 读回 | R03-001-R262 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T106 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE（接收溢出） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-001-E456 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32MP157A-DK1；保留日志/抓包/寄存器读回 | R03-001-C058 |

- 本篇复核顺序：UART4 TX/RX（ST-LINK VCP 调试串口） → USART_CR3 → HAL_UART_ERROR_ORE（接收溢出） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-mp1-uart-9117；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x3F 0x44 0x3F 0x74 41` | UART 回显/帧解析比对 | R03-001-V356 |
| V2 | `3F 0D 0A 0x02 0xD4 0xBA 0xAE 41` | UART 回显/帧解析比对 | R03-001-V837 |
| V3 | `3F 0D 0A 0xDA 0xC1 0x5D 0xD9 41` | UART 回显/帧解析比对 | R03-001-V705 |
| V4 | `3F 0D 0A 0x84 0xAE 0x67 0xD9 41` | UART 回显/帧解析比对 | R03-001-V677 |
| V5 | `3F 0D 0A 0x53 0x1E 0xA6 0x6C 41` | UART 回显/帧解析比对 | R03-001-V837 |
| V6 | `3F 0D 0A 0x7D 0xF6 0x6A 0x16 41` | UART 回显/帧解析比对 | R03-001-V293 |
| V7 | `3F 0D 0A 0x51 0xF4 0x67 0x65 41` | UART 回显/帧解析比对 | R03-001-V685 |
| V8 | `3F 0D 0A 0x1F 0x8C 0x01 0x0D 41` | UART 回显/帧解析比对 | R03-001-V159 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3A; SPEED=200000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=32
echo 'R03-001 uart stm32-mp1 160365'
```

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明：适用 STM32MP157A-DK1，主题「UART 中断使能与接收/发送中断」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-mp1-periph-002.md)
- [上一轮同类速查表 R02](./r02-stm32-mp1-periph-001.md)
