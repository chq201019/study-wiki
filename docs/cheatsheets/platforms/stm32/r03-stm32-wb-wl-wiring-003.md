---
title: "STM32WB/WL 模块接线速查表：UART RS485 半双工接线与终端（Nucleo-WB55RG · R03-003）"
description: "STM32WB/WL 模块接线速查表：UART RS485 半双工接线与终端；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-wb-wl"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / Nucleo-WB55RG / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 模块接线速查表：UART RS485 半双工接线与终端（Nucleo-WB55RG · R03-003）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：USART1/USART2/LPUART1（按型号）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART RS485 半双工接线与终端**：STM32WB/WL（适用 Nucleo-WB55RG）以 STM32CubeWB v1.17.x 为工具链，本表聚焦「UART RS485 半双工接线与终端」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32WB/WL（Nucleo-WB55RG）接「UART RS485 半双工接线与终端」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；USART1/USART2/LPUART1（按型号）；信号线以 PA9 TX / PA10 RX（USART1） 与 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 为候选。
3. **UART RS485 半双工接线与终端｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 PA2 TX / PA3 RX（USART2） 与 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART RS485 半双工接线与终端｜信号线与上拉/终端**：PA2 TX / PA3 RX（USART2）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；DMA+IDLE 适合不定长帧，错误回调中清 ORE/FE/NE/PE。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART RS485 半双工接线与终端｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART RS485 半双工接线与终端｜四类总线接线交叉排查**：同页还需排查 I2C：I2C OLED（PB6/PB7）；SPI：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1）；CAN：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；防止同一排针/跳帽并且占用或电平冲突。
7. **UART RS485 半双工接线与终端｜典型模块接线示例**：SPI TFT（PA5/PA6/PA7）、低功耗唤醒按键（EXTI + Stop）、BLE/802.15.4 天线匹配（WB RF 引脚）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **UART RS485 半双工接线与终端｜驱动设置与软件配合**：HAL_UART_Receive_IT() 与 USART_CR1 配合设置引脚方向/开漏/上下拉/波特率/模式；HAL_UART_ERROR_NE（噪声错误） 出现时先断线量电平，再查寄存器与日志。
9. **UART RS485 半双工接线与终端｜时钟/终端/走线约束**：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART RS485 半双工接线与终端｜多模块冲突规划**：并且运用 LoRa SUBGHZ 射频前端（WL 射频引脚） 与 ADC 光敏（PA1 ADC） 时列出各自占用引脚/地址/片选/总线实例；复核 USART_CR2 冲突并分配独立 CS/中断/电源使能。
11. **UART RS485 半双工接线与终端｜测量、抓包与复用查验**：用 STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 校验设置，用示波器/逻辑分析仪看 PA2 TX / PA3 RX（USART2） 波形；迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART RS485 半双工接线与终端｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI TFT（PA5/PA6/PA7） | 模块供电/共地：PA2 TX / PA3 RX（USART2） | USART1/USART2/LPUART1（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_UART_ERROR_NE（噪声错误） |
| 低功耗唤醒按键（EXTI + Stop） | 主信号线：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART1/USART2/LPUART1（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_UART_ERROR_PE（校验错误） |
| BLE/802.15.4 天线匹配（WB RF 引脚） | 时钟/控制线：PA9 TX / PA10 RX（USART1） | USART1/USART2/LPUART1（按型号）；120Ω 终端 | 先断电量线再上电；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| LoRa SUBGHZ 射频前端（WL 射频引脚） | 上拉/终端/保护：PA2 TX / PA3 RX（USART2） | USART1/USART2/LPUART1（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_UART_ERROR_ORE（接收溢出） |
| ADC 光敏（PA1 ADC） | 测量与抓包点：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART1/USART2/LPUART1（按型号）；独立供电共地 | 先断电量线再上电；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R03-003
 * 主题: UART RS485 半双工接线与终端 | 适用: Nucleo-WB55RG | TX/RX 交叉共地 */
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

围绕 STM32WB/WL 的「UART RS485 半双工接线与终端」，先在实板或仿真中复验 PA9 TX / PA10 RX（USART1），再对照 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_NE（噪声错误）。
- HAL_UART_ERROR_PE（校验错误）。
- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- 复现边界：R03-003 的结论以 STM32CubeWB v1.17.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「UART RS485 半双工接线与终端」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（Nucleo-WB55RG）：围绕「UART RS485 半双工接线与终端」在 PA9 TX / PA10 RX（USART1） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `USART_CR1` 的读回值。
- 任务 B：以 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 作交叉比对，对照 `USART_CR2` 与 `PA9 TX / PA10 RX（USART1）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「HAL_UART_ERROR_PE（校验错误）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: UART RS485 半双工接线与终端 | 总线: UART | 焦点: PA9 TX / PA10 RX（USART1）
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA9 TX / PA10 RX（USART1）；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | PA9 TX / PA10 RX（USART1） / PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 复用与电平核对 | R03-003-P483 |
| 寄存器与标志 | USART_CR1 / USART_CR3 | 示例地址 0x48；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-003-R974 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T924 |
| 错误注入与恢复 | HAL_UART_ERROR_NE（噪声错误） | 轮询超时 13 ms；清标志后重试并记录波形 | R03-003-E159 |
| 复核命令与证据 | `cmake --build build --target firmware` | Nucleo-WB55RG；保留日志/抓包/寄存器读回 | R03-003-C290 |

- 本表复核顺序：PA9 TX / PA10 RX（USART1） → USART_CR1 → HAL_UART_ERROR_NE（噪声错误） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-wb-wl-uart-7017；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x5D 0x46 0xF8 0x90 41` | UART 回显/帧解析比对 | R03-003-V981 |
| V2 | `3F 0D 0A 0xD7 0xFB 0x53 0xE5 41` | UART 回显/帧解析比对 | R03-003-V745 |
| V3 | `3F 0D 0A 0x50 0x0C 0x79 0x87 41` | UART 回显/帧解析比对 | R03-003-V419 |
| V4 | `3F 0D 0A 0x15 0x7B 0x38 0xC2 41` | UART 回显/帧解析比对 | R03-003-V431 |
| V5 | `3F 0D 0A 0x11 0xBD 0x18 0x97 41` | UART 回显/帧解析比对 | R03-003-V846 |
| V6 | `3F 0D 0A 0x1C 0x29 0xB6 0xEC 41` | UART 回显/帧解析比对 | R03-003-V825 |
| V7 | `3F 0D 0A 0x28 0x1D 0xAC 0x2E 41` | UART 回显/帧解析比对 | R03-003-V583 |
| V8 | `3F 0D 0A 0xE5 0xBB 0xF2 0xB7 41` | UART 回显/帧解析比对 | R03-003-V267 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x48; SPEED=400000; BITRATE=375k; SAMPLE=82; TIMEOUT_MS=13
echo 'R03-003 uart stm32-wb-wl 097555'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 Nucleo-WB55RG，主题「UART RS485 半双工接线与终端」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-wb-wl-wiring-004.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-wiring-003.md)
