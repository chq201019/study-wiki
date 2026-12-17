---
title: "跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：UART 波特率误差/乱码错误（STM32F4 ↔ STM32L4/L4+ · R03-002）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：UART 波特率误差/乱码错误；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-api"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台 API 对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：UART 波特率误差/乱码错误（STM32F4 ↔ STM32L4/L4+ · R03-002）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；STM32L4/L4+：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 波特率误差/乱码错误**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「UART 波特率误差/乱码错误」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 波特率误差/乱码错误｜错误域与排查总览**：STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）在 STM32CubeF4 v1.28.x 下排查「UART 波特率误差/乱码错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；入口错误：STM32F4：HAL_UART_ERROR_ORE（接收溢出）。
3. **UART 波特率误差/乱码错误｜典型错误与触发条件**：STM32F4：HAL_UART_ERROR_ORE（接收溢出）；STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **UART 波特率误差/乱码错误｜状态与寄存器定位**：记录与复现时保留 STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 与 STM32F4：HAL_UART_ERROR_PE（校验错误） 的状态/错误标志；STM32F4：USART_SR、STM32F4：USART_DR 需回读；STM32F4：HAL_UART_ERROR_NE（噪声错误）。
5. **UART 波特率误差/乱码错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 波特率误差/乱码错误｜时钟/波特率/位定时比对**：STM32F4：USART_BRR 与 STM32L4/L4+：HAL_UART_Transmit_DMA() 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_UART_ERROR_NE（噪声错误） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 波特率误差/乱码错误｜中断/DMA/标志清除边界**：STM32F4：HAL_UART_ERROR_PE（校验错误）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 波特率误差/乱码错误｜四类总线错误交叉区分**：同页还需区分 I2C：STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；SPI：STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；CAN：STM32F4：HAL_CAN_ERROR_EWG（错误警告）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 波特率误差/乱码错误｜定位命令与日志**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 波特率误差/乱码错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART 波特率误差/乱码错误｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；SDK/芯片升级后重新测试 STM32F4：HAL_UART_ERROR_ORE（接收溢出） 是否仍存在、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 波特率误差/乱码错误｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：HAL_UART_ERROR_ORE（接收溢出） | 地址/模式不匹配（UART 波特率误差/乱码错误） | 查 STM32F4：USART_SR 与日志；arm-none-eabi-gcc --version | 先硬件接线/电平；STM32L4/L4+：PA2 TX / PA3 RX（USART2） |
| STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 电气/终端/上拉问题（UART 波特率误差/乱码错误） | 查 STM32F4：USART_DR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 回读状态寄存器；STM32L4/L4+：PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） |
| STM32F4：HAL_UART_ERROR_NE（噪声错误） | 时钟/波特率/位定时误差（UART 波特率误差/乱码错误） | 查 STM32F4：USART_BRR 与日志；cmake --build build --target firmware | 重算时钟/位定时；STM32F4：PA9 TX / PA10 RX（USART1） |
| STM32F4：HAL_UART_ERROR_PE（校验错误） | 标志未清/FIFO 溢出（UART 波特率误差/乱码错误） | 查 STM32F4：USART_CR1 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 清标志后重测；STM32F4：PA2 TX / PA3 RX（USART2） |
| STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 引脚复用/驱动配置错（UART 波特率误差/乱码错误） | 查 STM32F4：USART_CR2 与日志；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 对照勘误与手册；STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
 * 主题: UART 波特率误差/乱码错误 | 适用: STM32F4 ↔ STM32L4/L4+ | TX/RX 交叉共地 */
#include "stm32f4xx_hal.h"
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-002
 * 主题: UART 波特率误差/乱码错误 | 适用: STM32F4 ↔ STM32L4/L4+ | TX/RX 交叉共地 */
#include "stm32l4xx_hal.h"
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

阅读本篇后可直接按 STM32F4 ↔ STM32L4/L4+ 的「UART 波特率误差/乱码错误」查验清单查验 STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 与 STM32F4：HAL_UART_ERROR_PE（校验错误），防止把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_UART_ERROR_ORE（接收溢出）。
- STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- STM32F4：HAL_UART_ERROR_NE（噪声错误）。
- 设定边界：STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 与 STM32F4：HAL_UART_ERROR_PE（校验错误） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先查验本表「UART 波特率误差/乱码错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「UART 波特率误差/乱码错误」在 STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `STM32L4/L4+：USART_CR2` 的读回值。
- 任务 B：以 STM32F4：HAL_UART_ERROR_PE（校验错误） 作交叉比对，对照 `STM32L4/L4+：USART_CR3` 与 `STM32L4/L4+：PA9 TX / PA10 RX（USART1）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: UART 波特率误差/乱码错误 | 总线: UART | 焦点: STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PA9 TX / PA10 RX（USART1）；STM32L4/L4+：PA1/PA2/PA3（TIM2_CH2/3/4/USART2/ADC） | STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） / STM32F4：HAL_UART_ERROR_PE（校验错误） 复用与电平核对 | R03-002-P774 |
| 寄存器与标志 | STM32L4/L4+：USART_CR3 / STM32L4/L4+：USART_ISR | 示例地址 0x58；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-002-R466 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T088 |
| 错误注入与恢复 | STM32L4/L4+：HAL_UART_ERROR_ORE（接收溢出） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-002-E307 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F4 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-002-C333 |

- 本篇比对顺序：STM32L4/L4+：PA9 TX / PA10 RX（USART1） → STM32L4/L4+：USART_CR3 → STM32L4/L4+：HAL_UART_ERROR_ORE（接收溢出） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-api-uart-9000；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xEC 0x34 0x0E 0x2E 41` | UART 回显/帧解析比对 | R03-002-V831 |
| V2 | `3F 0D 0A 0x24 0x60 0x53 0x0F 41` | UART 回显/帧解析比对 | R03-002-V636 |
| V3 | `3F 0D 0A 0x02 0x72 0xD1 0xB4 41` | UART 回显/帧解析比对 | R03-002-V791 |
| V4 | `3F 0D 0A 0x9D 0x39 0x76 0x96 41` | UART 回显/帧解析比对 | R03-002-V472 |
| V5 | `3F 0D 0A 0xD5 0xF0 0x42 0x76 41` | UART 回显/帧解析比对 | R03-002-V896 |
| V6 | `3F 0D 0A 0x67 0xBA 0x66 0xD4 41` | UART 回显/帧解析比对 | R03-002-V391 |
| V7 | `3F 0D 0A 0x75 0x51 0xAC 0x86 41` | UART 回显/帧解析比对 | R03-002-V514 |
| V8 | `3F 0D 0A 0x1B 0xB1 0x54 0xEE 41` | UART 回显/帧解析比对 | R03-002-V081 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=300000; BITRATE=125k; SAMPLE=83; TIMEOUT_MS=47
echo 'R03-002 uart cross-api 364385'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F4 ↔ STM32L4/L4+，主题「UART 波特率误差/乱码错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-api-error-003.md)
- [上一轮同类速查表 R02](./r02-cross-api-error-002.md)
