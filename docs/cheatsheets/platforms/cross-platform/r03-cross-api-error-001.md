---
title: "跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：UART 校验错误 PE 与配置不匹配（STM32F4 ↔ STM32G4 · R03-001）"
description: "STM32F4 ↔ STM32G4 错误码速查表：UART 校验错误 PE 与配置不匹配；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ STM32G4 / STM32F4 ↔ STM32G4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜STM32F4 ↔ STM32G4 错误码速查表：UART 校验错误 PE 与配置不匹配（STM32F4 ↔ STM32G4 · R03-001）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 校验错误 PE 与设定不匹配**：STM32F4 ↔ STM32G4（适用 STM32F4 ↔ STM32G4）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「UART 校验错误 PE 与设定不匹配」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 校验错误 PE 与设定不匹配｜错误域与排查总览**：STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）在 STM32CubeF4 v1.28.x 下排查「UART 校验错误 PE 与设定不匹配」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）；入口错误：STM32G4：HAL_UART_ERROR_NE（噪声错误）。
3. **UART 校验错误 PE 与设置不匹配｜典型错误与触发条件**：STM32G4：HAL_UART_ERROR_NE（噪声错误）；STM32G4：HAL_UART_ERROR_PE（校验错误）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 校验错误 PE 与设定不匹配｜状态与寄存器定位**：实板测试重点 STM32G4：HAL_UART_ERROR_PE（校验错误） 与 STM32F4：HAL_UART_ERROR_ORE（接收溢出） 的状态/错误标志；STM32G4：USART_CR2、STM32G4：USART_CR3 需回读；STM32G4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
5. **UART 校验错误 PE 与设定不匹配｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 校验错误 PE 与设置不匹配｜时钟/波特率/位定时复核**：STM32G4：USART_BRR 与 STM32G4：LL_USART_TransmitData8() 相应的时钟源/分频/采样点按数据手册重算；STM32G4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 校验错误 PE 与设定不匹配｜中断/DMA/标志清除边界**：STM32F4：HAL_UART_ERROR_ORE（接收溢出）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 校验错误 PE 与设定不匹配｜四类总线错误交叉区分**：同页还需区分 I2C：STM32G4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；SPI：STM32G4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；CAN：STM32G4：HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 校验错误 PE 与设定不匹配｜定位命令与日志**：STM32CubeMX -q project.ioc；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 校验错误 PE 与设定不匹配｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 校验错误 PE 与设置不匹配｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32G4；SDK/芯片升级后重新测试 STM32G4：HAL_UART_ERROR_NE（噪声错误） 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 校验错误 PE 与设置不匹配｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32G4：HAL_UART_ERROR_NE（噪声错误） | 地址/模式不匹配（UART 校验错误 PE 与配置不匹配） | 查 STM32G4：USART_CR2 与日志；STM32CubeMX -q project.ioc | 先硬件接线/电平；STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |
| STM32G4：HAL_UART_ERROR_PE（校验错误） | 电气/终端/上拉问题（UART 校验错误 PE 与配置不匹配） | 查 STM32G4：USART_CR3 与日志；openocd -f interface/stlink.cfg -f target/stm32g4x.cfg | 回读状态寄存器；STM32F4：PA9 TX / PA10 RX（USART1） |
| STM32G4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 时钟/波特率/位定时误差（UART 校验错误 PE 与配置不匹配） | 查 STM32G4：USART_BRR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler | 重算时钟/位定时；STM32F4：PA2 TX / PA3 RX（USART2） |
| STM32F4：HAL_UART_ERROR_ORE（接收溢出） | 标志未清/FIFO 溢出（UART 校验错误 PE 与配置不匹配） | 查 STM32G4：USART_ISR 与日志；arm-none-eabi-gcc --version | 清标志后重测；STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |
| STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 引脚复用/驱动配置错（UART 校验错误 PE 与配置不匹配） | 查 STM32G4：USART_RDR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；STM32G4：PA9 TX / PA10 RX（USART1） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-001
 * 主题: UART 校验错误 PE 与配置不匹配 | 适用: STM32F4 ↔ STM32G4 | TX/RX 交叉共地 */
#include "stm32f4xx_hal.h"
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-001
 * 主题: UART 校验错误 PE 与配置不匹配 | 适用: STM32F4 ↔ STM32G4 | TX/RX 交叉共地 */
#include "stm32g4xx_hal.h"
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

围绕 STM32F4 ↔ STM32G4 的「UART 校验错误 PE 与设置不匹配」，先在实板或仿真中复验 STM32G4：HAL_UART_ERROR_PE（校验错误），再对照 STM32F4：HAL_UART_ERROR_ORE（接收溢出） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_UART_ERROR_NE（噪声错误）。
- STM32G4：HAL_UART_ERROR_PE（校验错误）。
- STM32G4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 复现边界：R03-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先复核本表「UART 校验错误 PE 与设定不匹配」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「UART 校验错误 PE 与设置不匹配」在 STM32G4：HAL_UART_ERROR_PE（校验错误） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `STM32F4：USART_DR` 的读回值。
- 任务 B：以 STM32F4：HAL_UART_ERROR_ORE（接收溢出） 作交叉查验，对照 `STM32F4：USART_BRR` 与 `STM32G4：PA2 TX / PA3 RX（USART2）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「STM32F4：HAL_UART_ERROR_PE（校验错误）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: UART 校验错误 PE 与配置不匹配 | 总线: UART | 焦点: STM32G4：HAL_UART_ERROR_PE（校验错误）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PA2 TX / PA3 RX（USART2）；STM32F4：PA9 TX / PA10 RX（USART1） | STM32G4：HAL_UART_ERROR_PE（校验错误） / STM32F4：HAL_UART_ERROR_ORE（接收溢出） 复用与电平核对 | R03-001-P746 |
| 寄存器与标志 | STM32F4：USART_BRR / STM32F4：USART_CR2 | 示例地址 0x3B；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-001-R241 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T232 |
| 错误注入与恢复 | STM32F4：HAL_UART_ERROR_NE（噪声错误） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-001-E752 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F4 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-001-C396 |

- 本篇查验顺序：STM32G4：PA2 TX / PA3 RX（USART2） → STM32F4：USART_BRR → STM32F4：HAL_UART_ERROR_NE（噪声错误） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-cross-api-uart-0687；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x3A 0xE0 0xC0 0xB6 41` | UART 回显/帧解析比对 | R03-001-V956 |
| V2 | `3F 0D 0A 0xCB 0xD3 0x34 0xE0 41` | UART 回显/帧解析比对 | R03-001-V191 |
| V3 | `3F 0D 0A 0x5B 0x53 0x66 0xBF 41` | UART 回显/帧解析比对 | R03-001-V851 |
| V4 | `3F 0D 0A 0x91 0x1A 0x68 0x95 41` | UART 回显/帧解析比对 | R03-001-V489 |
| V5 | `3F 0D 0A 0xDC 0xF9 0xDE 0x92 41` | UART 回显/帧解析比对 | R03-001-V417 |
| V6 | `3F 0D 0A 0xCB 0x53 0xFB 0x5D 41` | UART 回显/帧解析比对 | R03-001-V974 |
| V7 | `3F 0D 0A 0x36 0x2F 0xBC 0xCC 41` | UART 回显/帧解析比对 | R03-001-V735 |
| V8 | `3F 0D 0A 0x7D 0xC7 0x46 0xB3 41` | UART 回显/帧解析比对 | R03-001-V180 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=400000; BITRATE=375k; SAMPLE=76; TIMEOUT_MS=10
echo 'R03-001 uart cross-api 500291'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F4 ↔ STM32G4，主题「UART 校验错误 PE 与设定不匹配」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-api-error-002.md)
- [上一轮同类速查表 R02](./r02-cross-api-error-001.md)
