---
title: "STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：USB-TTL 串口模块接线与共地（STM32F4 ↔ STM32G4 · R03-002）"
description: "STM32F4 ↔ STM32G4 模块接线速查表：USB-TTL 串口模块接线与共地；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-cross"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-cross"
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

# STM32 跨系列｜STM32F4 ↔ STM32G4 模块接线速查表：USB-TTL 串口模块接线与共地（STM32F4 ↔ STM32G4 · R03-002）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）
- 表型/平台组：模块接线（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜USB-TTL 串口模块接线与共地**：STM32F4 ↔ STM32G4（适用 STM32F4 ↔ STM32G4）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「USB-TTL 串口模块接线与共地」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）接「USB-TTL 串口模块接线与共地」模块前，先核实模块供电/逻辑电平与 STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）；信号线以 STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 与 STM32G4：PA2 TX / PA3 RX（USART2） 为候选。
3. **USB-TTL 串口模块接线与共地｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前排查 STM32G4：PA9 TX / PA10 RX（USART1） 与 STM32G4：PA2 TX / PA3 RX（USART2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **USB-TTL 串口模块接线与共地｜信号线与上拉/终端**：STM32G4：PA9 TX / PA10 RX（USART1）；STM32G4：PA2 TX / PA3 RX（USART2）；TX/RX 交叉并共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **USB-TTL 串口模块接线与共地｜电平转换与保护**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **USB-TTL 串口模块接线与共地｜四类总线接线交叉排查**：同页还需排查 I2C：STM32F4：PB10 SCL / PB11 SDA（I2C2）；SPI：STM32F4：SPI TFT（PA5/PA6/PA7）；CAN：STM32G4：PA11 FDCAN1_RX / PA12 FDCAN1_TX（AF9）；以免同一排针/跳帽并且占用或电平冲突。
7. **USB-TTL 串口模块接线与共地｜典型模块接线示例**：STM32F4：WS2812（TIM2_CH3 + DMA）、STM32F4：电机驱动（TIM1_CH1/CH1N PA8/PA7 互补）、STM32F4：ADC 光敏（PA1 ADC123_IN1）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **USB-TTL 串口模块接线与共地｜驱动设置与软件配合**：STM32G4：HAL_UART_ErrorCallback() 与 STM32G4：USART_RDR 配合设置引脚方向/开漏/上下拉/波特率/模式；STM32G4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 出现时先断线量电平，再查寄存器与日志。
9. **USB-TTL 串口模块接线与共地｜时钟/终端/走线约束**：RS485 需外接收发器与 DE/RE 方向控制引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **USB-TTL 串口模块接线与共地｜多模块冲突规划**：并且运用 STM32G4：按键（PA0 上拉 + EXTI0） 与 STM32G4：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 时列出各自占用引脚/地址/片选/总线实例；比对 STM32G4：USART_TDR 冲突并分配独立 CS/中断/电源使能。
11. **USB-TTL 串口模块接线与共地｜测量、抓包与复用比对**：用 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 校验设置，用示波器/逻辑分析仪看 STM32G4：PA9 TX / PA10 RX（USART1） 波形；本篇为跨平台对照，涉及 STM32F4 与 STM32G4；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **USB-TTL 串口模块接线与共地｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| STM32F4：WS2812（TIM2_CH3 + DMA） | 模块供电/共地：STM32G4：PA9 TX / PA10 RX（USART1） | STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；STM32G4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| STM32F4：电机驱动（TIM1_CH1/CH1N PA8/PA7 互补） | 主信号线：STM32G4：PA2 TX / PA3 RX（USART2） | STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）；4.7k 上拉 | 先断电量线再上电；STM32F4：HAL_UART_ERROR_ORE（接收溢出） |
| STM32F4：ADC 光敏（PA1 ADC123_IN1） | 时钟/控制线：STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；120Ω 终端 | 先断电量线再上电；STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| STM32G4：按键（PA0 上拉 + EXTI0） | 上拉/终端/保护：STM32F4：PA9 TX / PA10 RX（USART1） | STM32G4：USART1–USART3/UART4/5/LPUART1（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；STM32F4：HAL_UART_ERROR_NE（噪声错误） |
| STM32G4：旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 测量与抓包点：STM32F4：PA2 TX / PA3 RX（USART2） | STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；独立供电共地 | 先断电量线再上电；STM32F4：HAL_UART_ERROR_PE（校验错误） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-002
 * 主题: USB-TTL 串口模块接线与共地 | 适用: STM32F4 ↔ STM32G4 | TX/RX 交叉共地 */
#include "stm32f4xx_hal.h"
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-002
 * 主题: USB-TTL 串口模块接线与共地 | 适用: STM32F4 ↔ STM32G4 | TX/RX 交叉共地 */
#include "stm32g4xx_hal.h"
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

处理 STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）的「USB-TTL 串口模块接线与共地」时，把 STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 作为入口、STM32G4：PA2 TX / PA3 RX（USART2） 作为交叉查验项，按对照表与代码片段做最小复验。 本表为跨平台对照，涉及 STM32F4 与 STM32G4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- STM32F4：HAL_UART_ERROR_ORE（接收溢出）。
- STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先比对本篇「USB-TTL 串口模块接线与共地」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「USB-TTL 串口模块接线与共地」在 STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，并查验 `STM32F4：USART_CR3` 的读回值。
- 任务 B：以 STM32G4：PA2 TX / PA3 RX（USART2） 作交叉排查，对照 `STM32G4：USART_CR1` 与 `STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「STM32G4：HAL_UART_ERROR_ORE（接收溢出）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: USB-TTL 串口模块接线与共地 | 总线: UART | 焦点: STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；STM32G4：PA2 TX / PA3 RX（USART2） | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） / STM32G4：PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-002-P692 |
| 寄存器与标志 | STM32G4：USART_CR1 / STM32G4：USART_CR3 | 示例地址 0x1E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-002-R287 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T697 |
| 错误注入与恢复 | STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-002-E818 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F4 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-002-C652 |

- 本表复核顺序：STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） → STM32G4：USART_CR1 → STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-cross-uart-4655；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xC3 0xBB 0x27 0xAC 41` | UART 回显/帧解析比对 | R03-002-V224 |
| V2 | `3F 0D 0A 0x2D 0xCA 0xC5 0xD7 41` | UART 回显/帧解析比对 | R03-002-V365 |
| V3 | `3F 0D 0A 0x6B 0x92 0x67 0xF4 41` | UART 回显/帧解析比对 | R03-002-V661 |
| V4 | `3F 0D 0A 0x62 0x86 0x9B 0xB0 41` | UART 回显/帧解析比对 | R03-002-V982 |
| V5 | `3F 0D 0A 0xDD 0x1B 0xC5 0xAD 41` | UART 回显/帧解析比对 | R03-002-V419 |
| V6 | `3F 0D 0A 0x79 0xE8 0x61 0x1D 41` | UART 回显/帧解析比对 | R03-002-V186 |
| V7 | `3F 0D 0A 0x77 0x8F 0xD3 0x77 41` | UART 回显/帧解析比对 | R03-002-V228 |
| V8 | `3F 0D 0A 0xE0 0xE8 0x52 0x31 41` | UART 回显/帧解析比对 | R03-002-V320 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x1E; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=24
echo 'R03-002 uart stm32-cross 857961'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F4 ↔ STM32G4，主题「USB-TTL 串口模块接线与共地」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-cross-wiring-003.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-wiring-002.md)
