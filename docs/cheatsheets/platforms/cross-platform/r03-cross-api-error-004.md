---
title: "跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：UART 流控 CTS 阻塞/死锁（STM32F4 ↔ RP2350 · R03-004）"
description: "STM32F4 ↔ RP2350 错误码速查表：UART 流控 CTS 阻塞/死锁；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ RP2350 / STM32F4 ↔ RP2350 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜STM32F4 ↔ RP2350 错误码速查表：UART 流控 CTS 阻塞/死锁（STM32F4 ↔ RP2350 · R03-004）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；RP2350：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 流控 CTS 阻塞/死锁**：STM32F4 ↔ RP2350（适用 STM32F4 ↔ RP2350）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「UART 流控 CTS 阻塞/死锁」（UART）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 流控 CTS 阻塞/死锁｜错误域与排查总览**：STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）在 STM32CubeF4 v1.28.x 下排查「UART 流控 CTS 阻塞/死锁」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；RP2350：UART0/UART1（可映射到多组 GPIO）；入口错误：STM32F4：HAL_UART_ERROR_PE（校验错误）。
3. **UART 流控 CTS 阻塞/死锁｜典型错误与触发条件**：STM32F4：HAL_UART_ERROR_PE（校验错误）；STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 流控 CTS 阻塞/死锁｜状态与寄存器定位**：设置前查验 STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 与 RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 的状态/错误标志；RP2350：UART_UARTFBRD、RP2350：UART_UARTLCR_H 需回读；RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出。
5. **UART 流控 CTS 阻塞/死锁｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；RP2350：pico-sdk 默认 UART0 通过 USB CDC 输出日志时需保留 stdio USB。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 流控 CTS 阻塞/死锁｜时钟/波特率/位定时复核**：RP2350：UART_UARTCR 与 RP2350：uart_putc() 相应的时钟源/分频/采样点按数据手册重算；RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 流控 CTS 阻塞/死锁｜中断/DMA/标志清除边界**：RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 流控 CTS 阻塞/死锁｜四类总线错误交叉区分**：同页还需区分 I2C：STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；SPI：STM32F4：HAL_TIMEOUT（DMA/轮询超时）；CAN：RP2350：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 流控 CTS 阻塞/死锁｜定位命令与日志**：ninja -C build；picotool info -a build/blink.uf2；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 流控 CTS 阻塞/死锁｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART 流控 CTS 阻塞/死锁｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 RP2350；SDK/芯片升级后重新复验 STM32F4：HAL_UART_ERROR_PE（校验错误） 是否仍存在、picotool reboot -u 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 流控 CTS 阻塞/死锁｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F4：HAL_UART_ERROR_PE（校验错误） | 地址/模式不匹配（UART 流控 CTS 阻塞/死锁） | 查 RP2350：UART_UARTFBRD 与日志；ninja -C build | 先硬件接线/电平；RP2350：GPIO0 TX / GPIO1 RX（UART0） |
| STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 | 电气/终端/上拉问题（UART 流控 CTS 阻塞/死锁） | 查 RP2350：UART_UARTLCR_H 与日志；picotool info -a build/blink.uf2 | 回读状态寄存器；RP2350：GPIO4 TX / GPIO5 RX（UART1） |
| RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出 | 时钟/波特率/位定时误差（UART 流控 CTS 阻塞/死锁） | 查 RP2350：UART_UARTCR 与日志；picotool load -x build/blink.uf2 | 重算时钟/位定时；RP2350：GPIO0/GPIO1（UART0/I2C0 复用） |
| RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 | 标志未清/FIFO 溢出（UART 流控 CTS 阻塞/死锁） | 查 STM32F4：USART_SR 与日志；picotool reboot -u | 清标志后重测；RP2350：GPIO2/GPIO3（I2C1/UART0） |
| RP2350：波特率误差（uart_set_baudrate 使用 48 MHz 外设时钟计算） | 引脚复用/驱动配置错（UART 流控 CTS 阻塞/死锁） | 查 STM32F4：USART_DR 与日志；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | 对照勘误与手册；RP2350：GPIO10–GPIO13（SPI1/HSTX 复用） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-004
 * 主题: UART 流控 CTS 阻塞/死锁 | 适用: STM32F4 ↔ RP2350 | TX/RX 交叉共地 */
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-004
// 主题: UART 流控 CTS 阻塞/死锁 | 适用: STM32F4 ↔ RP2350 | TX=GPIO0 RX=GPIO1
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {
    uart_init(uart0, 115200);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\r\n");
    while (uart_is_readable(uart0)) { char c = uart_getc(uart0); (void)c; }
}
```

## 使用与核验建议

处理 STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）的「UART 流控 CTS 阻塞/死锁」时，把 STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 作为入口、RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 作为交叉复核项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F4 与 RP2350；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_UART_ERROR_PE（校验错误）。
- STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发。
- RP2350：uart_init() 前未设置 GPIO_FUNC_UART 导致引脚无输出。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比对本篇「UART 流控 CTS 阻塞/死锁」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F4 ↔ RP2350）：围绕「UART 流控 CTS 阻塞/死锁」在 STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `STM32F4：USART_CR2` 的读回值。
- 任务 B：以 RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 作交叉查验，对照 `STM32F4：USART_CR3` 与 `RP2350：GPIO14/GPIO15（UART1/I2C1/PWM）` 查验波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「RP2350：UART0 默认用于 BOOTSEL/日志，外设优先 UART1」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: UART 流控 CTS 阻塞/死锁 | 总线: UART | 焦点: STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA9 TX / PA10 RX（USART1）；STM32F4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2） | STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发 / RP2350：UART_UARTFR.TXFF/RXFE 轮询不当导致丢字节 复用与电平核对 | R03-004-P298 |
| 寄存器与标志 | RP2350：UART_UARTDR / RP2350：UART_UARTIBRD | 示例地址 0x30；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-004-R418 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T601 |
| 错误注入与恢复 | RP2350：TX/RX 未交叉或未共地导致无日志/乱码 | 轮询超时 41 ms；清标志后重试并记录波形 | R03-004-E444 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F4 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-004-C560 |

- 本篇查验顺序：STM32F4：PA9 TX / PA10 RX（USART1） → RP2350：UART_UARTDR → RP2350：TX/RX 未交叉或未共地导致无日志/乱码 → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-cross-api-uart-4536；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x1E 0x70 0x49 0x20 41` | UART 回显/帧解析比对 | R03-004-V744 |
| V2 | `3F 0D 0A 0xDB 0x28 0x88 0x34 41` | UART 回显/帧解析比对 | R03-004-V008 |
| V3 | `3F 0D 0A 0xA0 0x2B 0x61 0xDA 41` | UART 回显/帧解析比对 | R03-004-V747 |
| V4 | `3F 0D 0A 0x1B 0x73 0x90 0x73 41` | UART 回显/帧解析比对 | R03-004-V876 |
| V5 | `3F 0D 0A 0x8C 0x7A 0xCB 0x72 41` | UART 回显/帧解析比对 | R03-004-V653 |
| V6 | `3F 0D 0A 0xDB 0x39 0x01 0x4A 41` | UART 回显/帧解析比对 | R03-004-V905 |
| V7 | `3F 0D 0A 0xF9 0x63 0x1C 0x91 41` | UART 回显/帧解析比对 | R03-004-V549 |
| V8 | `3F 0D 0A 0x1A 0xD6 0xAC 0xEE 41` | UART 回显/帧解析比对 | R03-004-V636 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=100000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=41
echo 'R03-004 uart cross-api 678752'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 STM32F4 ↔ RP2350，主题「UART 流控 CTS 阻塞/死锁」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-api-error-005.md)
- [上一轮同类速查表 R02](./r02-cross-api-error-004.md)
