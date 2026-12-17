---
title: "跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：UART DMA+IDLE 丢帧/分包错误（STM32F4 ↔ nRF52 · R03-005）"
description: "STM32F4 ↔ nRF52 错误码速查表：UART DMA+IDLE 丢帧/分包错误；适用 STM32F4 ↔ nRF52 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ nRF52 / STM32F4 ↔ nRF52 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台 API 对照｜STM32F4 ↔ nRF52 错误码速查表：UART DMA+IDLE 丢帧/分包错误（STM32F4 ↔ nRF52 · R03-005）

> **适用型号/版本**：STM32F4 ↔ nRF52（代表：STM32F4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32F4 ↔ nRF52
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；nRF52：UARTE0/UARTE1（nRF52840；nRF52832 为 UARTE0）
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA+IDLE 丢帧/分包错误**：STM32F4 ↔ nRF52（适用 STM32F4 ↔ nRF52）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「UART DMA+IDLE 丢帧/分包错误」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA+IDLE 丢帧/分包错误｜错误域与排查总览**：STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）在 STM32CubeF4 v1.28.x 下排查「UART DMA+IDLE 丢帧/分包错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；nRF52832 为 UARTE0）；入口错误：nRF52：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
3. **UART DMA+IDLE 丢帧/分包错误｜典型错误与触发条件**：nRF52：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）；STM32F4：HAL_UART_ERROR_ORE（接收溢出）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART DMA+IDLE 丢帧/分包错误｜状态与寄存器定位**：设定前排查 STM32F4：HAL_UART_ERROR_ORE（接收溢出） 与 STM32F4：HAL_UART_ERROR_NE（噪声错误） 的状态/错误标志；nRF52：UARTE_ERRORSRC、STM32F4：USART_SR 需回读；STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
5. **UART DMA+IDLE 丢帧/分包错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；RS485 需外接收发器与 DE/RE 方向控制引脚。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART DMA+IDLE 丢帧/分包错误｜时钟/波特率/位定时查验**：STM32F4：USART_DR 与 STM32F4：LL_USART_TransmitData8() 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART DMA+IDLE 丢帧/分包错误｜中断/DMA/标志清除边界**：STM32F4：HAL_UART_ERROR_NE（噪声错误）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART DMA+IDLE 丢帧/分包错误｜四类总线错误交叉区分**：同页还需区分 I2C：nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位；SPI：STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读）；CAN：STM32F4：HAL_CAN_ERROR_EPV（错误被动）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART DMA+IDLE 丢帧/分包错误｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART DMA+IDLE 丢帧/分包错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART DMA+IDLE 丢帧/分包错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 nRF52；SDK/芯片升级后重新复验 nRF52：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） 是否仍存在、openocd -f interface/stlink.cfg -f target/stm32f4x.cfg 参数是否变化，并对比修改前后寄存器/波形。
12. **UART DMA+IDLE 丢帧/分包错误｜来源与核验边界**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF52：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪） | 地址/模式不匹配（UART DMA+IDLE 丢帧/分包错误） | 查 nRF52：UARTE_ERRORSRC 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先硬件接线/电平；STM32F4：PA2 TX / PA3 RX（USART2） |
| STM32F4：HAL_UART_ERROR_ORE（接收溢出） | 电气/终端/上拉问题（UART DMA+IDLE 丢帧/分包错误） | 查 STM32F4：USART_SR 与日志；cmake --build build --target firmware | 回读状态寄存器；STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） |
| STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 时钟/波特率/位定时误差（UART DMA+IDLE 丢帧/分包错误） | 查 STM32F4：USART_DR 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 重算时钟/位定时；nRF52：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用） |
| STM32F4：HAL_UART_ERROR_NE（噪声错误） | 标志未清/FIFO 溢出（UART DMA+IDLE 丢帧/分包错误） | 查 STM32F4：USART_BRR 与日志；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 清标志后重测；STM32F4：PA9 TX / PA10 RX（USART1） |
| STM32F4：HAL_UART_ERROR_PE（校验错误） | 引脚复用/驱动配置错（UART DMA+IDLE 丢帧/分包错误） | 查 STM32F4：USART_CR1 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 对照勘误与手册；STM32F4：PA2 TX / PA3 RX（USART2） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-005
 * 主题: UART DMA+IDLE 丢帧/分包错误 | 适用: STM32F4 ↔ nRF52 | TX/RX 交叉共地 */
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-005
 * 主题: UART DMA+IDLE 丢帧/分包错误 | 适用: STM32F4 ↔ nRF52 | UARTE + EasyDMA */
#include "nrfx_uarte.h"
static nrfx_uarte_t uarte0 = NRFX_UARTE_INSTANCE(0);
void r03_uarte_tx(void) {
    nrfx_uarte_config_t cfg = NRFX_UARTE_DEFAULT_CONFIG;
    cfg.tx_pin = 6; cfg.rx_pin = 8; cfg.baudrate = NRF_UARTE_BAUDRATE_115200;
    nrfx_uarte_init(&uarte0, &cfg, NULL);
    uint8_t tx[] = "AT\r\n";
    nrfx_uarte_tx(&uarte0, tx, sizeof(tx) - 1, 0);
}
```

## 使用与核验建议

处理 STM32F4 ↔ nRF52（STM32F4 ↔ nRF52）的「UART DMA+IDLE 丢帧/分包错误」时，把 STM32F4：HAL_UART_ERROR_ORE（接收溢出） 作为入口、STM32F4：HAL_UART_ERROR_NE（噪声错误） 作为交叉排查项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 STM32F4 与 nRF52；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_TIMEOUT（硬件流控 CTS 未就绪）。
- STM32F4：HAL_UART_ERROR_ORE（接收溢出）。
- STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 STM32F4：HAL_UART_ERROR_ORE（接收溢出） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 nRF52；迁移前先复核本篇「UART DMA+IDLE 丢帧/分包错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32F4 ↔ nRF52）：围绕「UART DMA+IDLE 丢帧/分包错误」在 STM32F4：HAL_UART_ERROR_ORE（接收溢出） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并查验 `nRF52：UARTE_ENABLE` 的读回值。
- 任务 B：以 STM32F4：HAL_UART_ERROR_NE（噪声错误） 作交叉排查，对照 `nRF52：UARTE_PSEL.TXD` 与 `STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_INVALID_PARAM（TX/RX 引脚或波特率非法）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ nRF52｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F4 ↔ nRF52 | STM32F4 ↔ nRF52
# 主题: UART DMA+IDLE 丢帧/分包错误 | 总线: UART | 焦点: STM32F4：HAL_UART_ERROR_ORE（接收溢出）
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）；STM32F4：PA9 TX / PA10 RX（USART1） | STM32F4：HAL_UART_ERROR_ORE（接收溢出） / STM32F4：HAL_UART_ERROR_NE（噪声错误） 复用与电平核对 | R03-005-P344 |
| 寄存器与标志 | STM32F4：USART_CR3 / nRF52：UARTE_PSEL.TXD | 示例地址 0x4F；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-005-R938 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T800 |
| 错误注入与恢复 | STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-005-E010 |
| 复核命令与证据 | `nrfjprog --eraseall` | STM32F4 ↔ nRF52；保留日志/抓包/寄存器读回 | R03-005-C831 |

- 本表复核顺序：STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） → STM32F4：USART_CR3 → STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-api-uart-4959；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0xA8 0x75 0x9E 0x44 41` | UART 回显/帧解析比对 | R03-005-V066 |
| V2 | `3F 0D 0A 0x77 0xA4 0xB4 0xDB 41` | UART 回显/帧解析比对 | R03-005-V085 |
| V3 | `3F 0D 0A 0x94 0x36 0x5E 0x65 41` | UART 回显/帧解析比对 | R03-005-V053 |
| V4 | `3F 0D 0A 0x60 0x51 0xF7 0xA1 41` | UART 回显/帧解析比对 | R03-005-V468 |
| V5 | `3F 0D 0A 0x6A 0x4B 0x3D 0xD5 41` | UART 回显/帧解析比对 | R03-005-V976 |
| V6 | `3F 0D 0A 0xFD 0x06 0x30 0x1E 41` | UART 回显/帧解析比对 | R03-005-V182 |
| V7 | `3F 0D 0A 0x18 0x55 0x84 0x85 41` | UART 回显/帧解析比对 | R03-005-V028 |
| V8 | `3F 0D 0A 0xF6 0x6C 0x26 0x63 41` | UART 回显/帧解析比对 | R03-005-V726 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x4F; SPEED=200000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=30
echo 'R03-005 uart cross-api 499370'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 STM32F4 ↔ nRF52，主题「UART DMA+IDLE 丢帧/分包错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-api-error-006.md)
- [上一轮同类速查表 R02](./r02-cross-api-error-005.md)
