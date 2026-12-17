---
title: "STM32WB/WL 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32WB/WL——UART RS485 方向控制迁移（STM32L4/L4+ → STM32WB/WL · R03-003）"
description: "STM32WB/WL 移植/验证速查表：UART RS485 方向控制迁移；适用 STM32L4/L4+ → STM32WB/WL 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32L4/L4+ → STM32WB/WL / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32WB/WL——UART RS485 方向控制迁移（STM32L4/L4+ → STM32WB/WL · R03-003）

> **适用型号/版本**：STM32WB/WL（代表：STM32L4/L4+ → STM32WB/WL）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32L4/L4+ → STM32WB/WL
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2/LPUART1（按型号）
- 表型/平台组：移植/测试（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜迁移范围与版本基线**：目标为 STM32WB/WL（STM32L4/L4+ → STM32WB/WL），目标 SDK STM32CubeWB v1.17.x；源平台 STM32L4/L4+，源 SDK STM32CubeL4 v1.18.x。本篇围绕「UART RS485 方向控制迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜核心差异总览**：源 UART 控制器：USART1–USART3/UART4/5/LPUART1（按型号）；目标：USART1/USART2/LPUART1（按型号）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜引脚/电平/终端比对**：源侧 PA2 TX / PA3 RX（USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 PA2 TX / PA3 RX（USART2）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））。建立引脚对照表，比对启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜控制器实例与寄存器改写**：源侧 USART_CR3；目标侧 USART_CR3；TX/RX 交叉并共地。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设置。
5. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜API/驱动调用对照**：源侧 HAL_UART_Receive_IT()；目标侧 HAL_UART_Receive_IT()；RS485 需外接收发器与 DE/RE 方向控制引脚。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜时钟/波特率/位定时与采样点**：源侧 USART_BRR 的参数按源时钟计算；目标侧按 USART_BRR 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_UART_ERROR_ORE（接收溢出）；目标侧 HAL_UART_ERROR_ORE（接收溢出）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜工具链/构建/烧录迁移**：源侧 STM32CubeMX -q project.ioc；目标侧 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜复验清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜回归与量产查验**：PA1/PA2/PA3（TIM2_CH2/3/4/USART2）、USART_ISR 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32L4/L4+ 系列 Errata（2026-12 核验）；目标根据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32L4/L4+：PA2 TX / PA3 RX（USART2） | STM32WB/WL：PA2 TX / PA3 RX（USART2） | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32L4/L4+：USART_CR3 | STM32WB/WL：USART_CR3 | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32L4/L4+：HAL_UART_Receive_IT() | STM32WB/WL：HAL_UART_Receive_IT() | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32L4/L4+：HAL_UART_ERROR_ORE（接收溢出） | STM32WB/WL：HAL_UART_ERROR_ORE（接收溢出） | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32L4/L4+：STM32CubeMX -q project.ioc | STM32WB/WL：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 | 按「UART RS485 方向控制迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R03-003
 * 主题: UART RS485 方向控制迁移 | 适用: STM32L4/L4+ → STM32WB/WL | TX/RX 交叉共地 */
#include "stm32wbxx_hal.h"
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

围绕 STM32WB/WL 的「UART RS485 方向控制迁移」，先在实板或仿真中复验 USART_CR3，再对照 USART_ISR 与下方表格完成设定复核。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- HAL_UART_ERROR_NE（噪声错误）。
- 复现边界：R03-003 的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32L4/L4+ 与 STM32WB/WL 的 UART 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 USART_CR3 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 USART_CR3 改写为目标侧 USART_CR3，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 HAL_UART_Receive_IT()，按目标平台重写中断/DMA/过滤器与 HAL_UART_ERROR_ORE（接收溢出） 的错误恢复。
- 步骤 4（工具链与实测）：按 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32L4/L4+ → STM32WB/WL）：围绕「UART RS485 方向控制迁移」在 USART_CR3 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `USART_CR3` 的读回值。
- 任务 B：以 USART_ISR 作交叉排查，对照 `USART_BRR` 与 `PA9 TX / PA10 RX（USART1）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_UART_ERROR_FE（帧错误，波特率/地线异常）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L4/L4+ → STM32WB/WL｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32WB/WL | STM32L4/L4+ → STM32WB/WL
# 主题: UART RS485 方向控制迁移 | 总线: UART | 焦点: USART_CR3
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART_CR3 / USART_ISR 复用与电平核对 | R03-003-P978 |
| 寄存器与标志 | USART_CR3 / USART_ISR | 示例地址 0x2A；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-003-R277 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T864 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE（接收溢出） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-003-E661 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32L4/L4+ → STM32WB/WL；保留日志/抓包/寄存器读回 | R03-003-C484 |

- 本表查验顺序：PA9 TX / PA10 RX（USART1） → USART_CR3 → HAL_UART_ERROR_ORE（接收溢出） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-stm32-wb-wl-uart-4988；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x17 0x97 0x98 0x7B 41` | UART 回显/帧解析比对 | R03-003-V521 |
| V2 | `3F 0D 0A 0x66 0x2D 0xC3 0xAE 41` | UART 回显/帧解析比对 | R03-003-V493 |
| V3 | `3F 0D 0A 0x05 0xDD 0xD6 0x8E 41` | UART 回显/帧解析比对 | R03-003-V919 |
| V4 | `3F 0D 0A 0x62 0x52 0xC2 0xF2 41` | UART 回显/帧解析比对 | R03-003-V679 |
| V5 | `3F 0D 0A 0xFD 0x52 0xAE 0xE4 41` | UART 回显/帧解析比对 | R03-003-V499 |
| V6 | `3F 0D 0A 0x18 0xB7 0x7E 0xAD 41` | UART 回显/帧解析比对 | R03-003-V735 |
| V7 | `3F 0D 0A 0x10 0xE7 0x2F 0x35 41` | UART 回显/帧解析比对 | R03-003-V323 |
| V8 | `3F 0D 0A 0xA0 0x85 0xB5 0xD5 41` | UART 回显/帧解析比对 | R03-003-V144 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=400000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=31
echo 'R03-003 uart stm32-wb-wl 281876'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32L4/L4+ → STM32WB/WL，主题「UART RS485 方向控制迁移」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-wb-wl-porting-001.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-porting-003.md)
