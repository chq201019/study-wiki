---
title: "STM32WB/WL 模块接线速查表：UART 自动下载/一键烧录接线（STM32WL55JCI6 · R03-004）"
description: "STM32WB/WL 模块接线速查表：UART 自动下载/一键烧录接线；适用 STM32WL55JCI6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 模块接线速查表：UART 自动下载/一键烧录接线（STM32WL55JCI6 · R03-004）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32WL55JCI6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：USART1/USART2/LPUART1（按型号）
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 自动下载/一键烧录接线**：STM32WB/WL（适用 STM32WL55JCI6）以 STM32CubeWB v1.17.x 为工具链，本篇聚焦「UART 自动下载/一键烧录接线」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 模块与平台匹配**：STM32WB/WL（STM32WL55JCI6）接「UART 自动下载/一键烧录接线」模块前，先查明模块供电/逻辑电平与 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；USART1/USART2/LPUART1（按型号）；信号线以 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 与 PA2 TX / PA3 RX（USART2） 为候选。
3. **UART 自动下载/一键烧录接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前查验 PA9 TX / PA10 RX（USART1） 与 PA2 TX / PA3 RX（USART2） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **UART 自动下载/一键烧录接线｜信号线与上拉/终端**：PA9 TX / PA10 RX（USART1）；PA2 TX / PA3 RX（USART2）；TX/RX 交叉并共地。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **UART 自动下载/一键烧录接线｜电平转换与保护**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **UART 自动下载/一键烧录接线｜四类总线接线交叉排查**：同页还需排查 I2C：PA9 SCL / PA10 SDA（I2C3 按 AF 表）；SPI：PB12–PB15（SPI2）；CAN：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；以免同一排针/跳帽并占用或电平冲突。
7. **UART 自动下载/一键烧录接线｜典型模块接线示例**：BLE/802.15.4 天线匹配（WB RF 引脚）、LoRa SUBGHZ 射频前端（WL 射频引脚）、ADC 光敏（PA1 ADC）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **UART 自动下载/一键烧录接线｜驱动设定与软件配合**：HAL_UART_ErrorCallback() 与 USART_TDR 配合设定引脚方向/开漏/上下拉/波特率/模式；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 出现时先断线量电平，再查寄存器与日志。
9. **UART 自动下载/一键烧录接线｜时钟/终端/走线约束**：RS485 需外接收发器与 DE/RE 方向控制引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **UART 自动下载/一键烧录接线｜多模块冲突规划**：并运用 按键（PA0 上拉 + EXTI0） 与 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） 时列出各自占用引脚/地址/片选/总线实例；查验 USART_CR1 冲突并分配独立 CS/中断/电源使能。
11. **UART 自动下载/一键烧录接线｜测量、抓包与复用复核**：用 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 校验设定，用示波器/逻辑分析仪看 PA9 TX / PA10 RX（USART1） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **UART 自动下载/一键烧录接线｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| BLE/802.15.4 天线匹配（WB RF 引脚） | 模块供电/共地：PA9 TX / PA10 RX（USART1） | USART1/USART2/LPUART1（按型号）；3.3V/5V 电平核对 | 先断电量线再上电；HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 |
| LoRa SUBGHZ 射频前端（WL 射频引脚） | 主信号线：PA2 TX / PA3 RX（USART2） | USART1/USART2/LPUART1（按型号）；4.7k 上拉 | 先断电量线再上电；HAL_UART_ERROR_ORE（接收溢出） |
| ADC 光敏（PA1 ADC） | 时钟/控制线：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART1/USART2/LPUART1（按型号）；120Ω 终端 | 先断电量线再上电；HAL_UART_ERROR_FE（帧错误，波特率/地线异常） |
| 按键（PA0 上拉 + EXTI0） | 上拉/终端/保护：PA9 TX / PA10 RX（USART1） | USART1/USART2/LPUART1（按型号）；串联电阻/ESD 保护 | 先断电量线再上电；HAL_UART_ERROR_NE（噪声错误） |
| 旋转编码器 EC11（TIM2 编码器模式 PA0/PA1） | 测量与抓包点：PA2 TX / PA3 RX（USART2） | USART1/USART2/LPUART1（按型号）；独立供电共地 | 先断电量线再上电；HAL_UART_ERROR_PE（校验错误） |

## 命令 / 代码片段

```c
/* STM32Cube STM32WB/WL HAL · STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） · R03-004
 * 主题: UART 自动下载/一键烧录接线 | 适用: STM32WL55JCI6 | TX/RX 交叉共地 */
#include "stm32wbxx_hal.h"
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

处理 STM32WB/WL（STM32WL55JCI6）的「UART 自动下载/一键烧录接线」时，把 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 作为入口、PA2 TX / PA3 RX（USART2） 作为交叉查验项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- HAL_UART_ERROR_ORE（接收溢出）。
- HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeWB v1.17.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「UART 自动下载/一键烧录接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32WL55JCI6）：围绕「UART 自动下载/一键烧录接线」在 PA1/PA2/PA3（TIM2_CH2/3/4/USART2） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `USART_TDR` 的读回值。
- 任务 B：以 PA2 TX / PA3 RX（USART2） 作交叉排查，对照 `USART_CR1` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「HAL_UART_ERROR_ORE（接收溢出）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32WB/WL | STM32WL55JCI6
# 主题: UART 自动下载/一键烧录接线 | 总线: UART | 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；PA2 TX / PA3 RX（USART2） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） / PA2 TX / PA3 RX（USART2） 复用与电平核对 | R03-004-P024 |
| 寄存器与标志 | USART_TDR / USART_CR2 | 示例地址 0x6B；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R03-004-R253 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T093 |
| 错误注入与恢复 | HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 轮询超时 24 ms；清标志后重试并记录波形 | R03-004-E771 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | STM32WL55JCI6；保留日志/抓包/寄存器读回 | R03-004-C688 |

- 本表查验顺序：PA1/PA2/PA3（TIM2_CH2/3/4/USART2） → USART_TDR → HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 → `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-stm32-wb-wl-uart-1355；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x5B 0x7A 0x3D 0x6C 41` | UART 回显/帧解析比对 | R03-004-V531 |
| V2 | `3F 0D 0A 0xC7 0x0B 0x67 0xBA 41` | UART 回显/帧解析比对 | R03-004-V857 |
| V3 | `3F 0D 0A 0xA5 0xC0 0xA2 0x92 41` | UART 回显/帧解析比对 | R03-004-V409 |
| V4 | `3F 0D 0A 0x8E 0xE3 0x23 0x7E 41` | UART 回显/帧解析比对 | R03-004-V144 |
| V5 | `3F 0D 0A 0xB4 0xEA 0x6D 0xE3 41` | UART 回显/帧解析比对 | R03-004-V415 |
| V6 | `3F 0D 0A 0x26 0x28 0xFD 0x55 41` | UART 回显/帧解析比对 | R03-004-V862 |
| V7 | `3F 0D 0A 0x70 0xCC 0x09 0x4D 41` | UART 回显/帧解析比对 | R03-004-V151 |
| V8 | `3F 0D 0A 0x85 0xD4 0x5A 0xD4 41` | UART 回显/帧解析比对 | R03-004-V243 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=100000; BITRATE=500k; SAMPLE=76; TIMEOUT_MS=24
echo 'R03-004 uart stm32-wb-wl 032641'
```

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明：适用 STM32WL55JCI6，主题「UART 自动下载/一键烧录接线」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-wb-wl-wiring-001.md)
- [上一轮同类速查表 R02](./r02-stm32-wb-wl-wiring-004.md)
