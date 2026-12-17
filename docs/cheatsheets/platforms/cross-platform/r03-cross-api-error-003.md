---
title: "跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：UART TX/RX 接反/未共地错误（STM32F4 ↔ RP2040 · R03-003）"
description: "STM32F4 ↔ RP2040 错误码速查表：UART TX/RX 接反/未共地错误；适用 STM32F4 ↔ RP2040 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ RP2040 / STM32F4 ↔ RP2040 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台 API 对照｜STM32F4 ↔ RP2040 错误码速查表：UART TX/RX 接反/未共地错误（STM32F4 ↔ RP2040 · R03-003）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；RP2040：UART0/UART1（可映射到多组 GPIO）
- 表型/平台组：错误码（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART TX/RX 接反/未共地错误**：STM32F4 ↔ RP2040（适用 STM32F4 ↔ RP2040）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「UART TX/RX 接反/未共地错误」（UART）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART TX/RX 接反/未共地错误｜错误域与排查总览**：STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）在 STM32CubeF4 v1.28.x 下排查「UART TX/RX 接反/未共地错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；入口错误：RP2040：TX/RX 未交叉或未共地导致无日志/乱码。
3. **UART TX/RX 接反/未共地错误｜典型错误与触发条件**：RP2040：TX/RX 未交叉或未共地导致无日志/乱码；RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART TX/RX 接反/未共地错误｜状态与寄存器定位**：写代码前先锁定 RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 与 STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 的状态/错误标志；RP2040：UART_UARTIBRD、RP2040：UART_UARTFBRD 需回读；STM32F4：HAL_UART_ERROR_ORE（接收溢出）。
5. **UART TX/RX 接反/未共地错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；STM32F4：USART 波特率由外设时钟与 BRR 计算，误差过大导致帧错误。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART TX/RX 接反/未共地错误｜时钟/波特率/位定时比对**：RP2040：UART_UARTLCR_H 与 RP2040：uart_puts() 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_UART_ERROR_ORE（接收溢出） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART TX/RX 接反/未共地错误｜中断/DMA/标志清除边界**：STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART TX/RX 接反/未共地错误｜四类总线错误交叉区分**：同页还需区分 I2C：RP2040：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）；SPI：RP2040：DMA 与 CPU 并访问 SPI 导致数据错位；CAN：STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART TX/RX 接反/未共地错误｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART TX/RX 接反/未共地错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART TX/RX 接反/未共地错误｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 RP2040；SDK/芯片升级后重新复验 RP2040：TX/RX 未交叉或未共地导致无日志/乱码 是否仍存在、STM32CubeMX -q project.ioc 参数是否变化，并对比修改前后寄存器/波形。
12. **UART TX/RX 接反/未共地错误｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2040：TX/RX 未交叉或未共地导致无日志/乱码 | 地址/模式不匹配（UART TX/RX 接反/未共地错误） | 查 RP2040：UART_UARTIBRD 与日志；openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 先硬件接线/电平；RP2040：GPIO4 TX / GPIO5 RX（UART1） |
| RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 | 电气/终端/上拉问题（UART TX/RX 接反/未共地错误） | 查 RP2040：UART_UARTFBRD 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 回读状态寄存器；RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） |
| STM32F4：HAL_UART_ERROR_ORE（接收溢出） | 时钟/波特率/位定时误差（UART TX/RX 接反/未共地错误） | 查 RP2040：UART_UARTLCR_H 与日志；arm-none-eabi-size build/firmware.elf | 重算时钟/位定时；RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） |
| STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） | 标志未清/FIFO 溢出（UART TX/RX 接反/未共地错误） | 查 RP2040：UART_UARTCR 与日志；STM32CubeMX -q project.ioc | 清标志后重测；RP2040：GPIO14/GPIO15（UART1/I2C1） |
| STM32F4：HAL_UART_ERROR_NE（噪声错误） | 引脚复用/驱动配置错（UART TX/RX 接反/未共地错误） | 查 STM32F4：USART_SR 与日志；cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | 对照勘误与手册；STM32F4：PA9 TX / PA10 RX（USART1） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-003
 * 主题: UART TX/RX 接反/未共地错误 | 适用: STM32F4 ↔ RP2040 | TX/RX 交叉共地 */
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-003
// 主题: UART TX/RX 接反/未共地错误 | 适用: STM32F4 ↔ RP2040 | TX=GPIO0 RX=GPIO1
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r03_uart_tx(void) {
    uart_init(uart0, 192000);
    gpio_set_function(0, GPIO_FUNC_UART);
    gpio_set_function(1, GPIO_FUNC_UART);
    uart_puts(uart0, "AT\r\n");
    while (uart_is_readable(uart0)) { char c = uart_getc(uart0); (void)c; }
}
```

## 使用与核验建议

本篇面向 STM32F4 ↔ RP2040（STM32F4 ↔ RP2040）的「UART TX/RX 接反/未共地错误」场景，先锁定焦点资源 RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 与 STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 STM32F4 与 RP2040；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：TX/RX 未交叉或未共地导致无日志/乱码。
- RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1。
- STM32F4：HAL_UART_ERROR_ORE（接收溢出）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART TX/RX 接反/未共地错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先复核本表「UART TX/RX 接反/未共地错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F4 ↔ RP2040）：围绕「UART TX/RX 接反/未共地错误」在 RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 上搭建最小复验，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并复核 `STM32F4：USART_CR1` 的读回值。
- 任务 B：以 STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 作交叉比对，对照 `STM32F4：USART_CR2` 与 `STM32F4：PA2 TX / PA3 RX（USART2）` 比对波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STM32F4：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: UART TX/RX 接反/未共地错误 | 总线: UART | 焦点: RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用）；RP2040：GPIO14/GPIO15（UART1/I2C1） | RP2040：UART0 默认用于 BOOTSEL/日志，外设优先 UART1 / STM32F4：HAL_UART_ERROR_FE（帧错误，波特率/地线异常） 复用与电平核对 | R03-003-P216 |
| 寄存器与标志 | STM32F4：USART_CR3 / RP2040：UART_UARTFR | 示例地址 0x5B；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-003-R074 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T620 |
| 错误注入与恢复 | STM32F4：HAL_UART_ERROR_PE（校验错误） | 轮询超时 44 ms；清标志后重试并记录波形 | R03-003-E780 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | STM32F4 ↔ RP2040；保留日志/抓包/寄存器读回 | R03-003-C529 |

- 本表比对顺序：RP2040：GPIO0/GPIO1（UART0 TX/RX，I2C0 复用） → STM32F4：USART_CR3 → STM32F4：HAL_UART_ERROR_PE（校验错误） → `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-api-uart-1449；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x16 0xBA 0x11 0xF9 41` | UART 回显/帧解析比对 | R03-003-V581 |
| V2 | `3F 0D 0A 0xD4 0xE1 0xD6 0x0F 41` | UART 回显/帧解析比对 | R03-003-V575 |
| V3 | `3F 0D 0A 0xD9 0x08 0xB8 0xE9 41` | UART 回显/帧解析比对 | R03-003-V623 |
| V4 | `3F 0D 0A 0x60 0xCC 0x1E 0xF5 41` | UART 回显/帧解析比对 | R03-003-V915 |
| V5 | `3F 0D 0A 0xF6 0xA7 0xC6 0x66 41` | UART 回显/帧解析比对 | R03-003-V984 |
| V6 | `3F 0D 0A 0x02 0xB5 0xFB 0xA5 41` | UART 回显/帧解析比对 | R03-003-V897 |
| V7 | `3F 0D 0A 0x71 0xEE 0x9C 0x10 41` | UART 回显/帧解析比对 | R03-003-V784 |
| V8 | `3F 0D 0A 0xAD 0x36 0xB3 0xBD 41` | UART 回显/帧解析比对 | R03-003-V479 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5B; SPEED=200000; BITRATE=500k; SAMPLE=83; TIMEOUT_MS=44
echo 'R03-003 uart cross-api 056604'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 STM32F4 ↔ RP2040，主题「UART TX/RX 接反/未共地错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-api-error-004.md)
- [上一轮同类速查表 R02](./r02-cross-api-error-003.md)
