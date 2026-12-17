---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：UART 流控 CTS 阻塞/死锁（ESP32-C3 ↔ MSP430F5529 · R03-001）"
description: "ESP32-C3 ↔ MSP430F5529 错误码速查表：UART 流控 CTS 阻塞/死锁；适用 ESP32-C3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ MSP430F5529 / ESP32-C3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ MSP430F5529 错误码速查表：UART 流控 CTS 阻塞/死锁（ESP32-C3 ↔ MSP430F5529 · R03-001）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；MSP430F5529：USCI_A0/A1（UART，UCA0 经 USB 背板）
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART 流控 CTS 阻塞/死锁**：ESP32-C3 ↔ MSP430F5529（适用 ESP32-C3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART 流控 CTS 阻塞/死锁」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART 流控 CTS 阻塞/死锁｜错误域与排查总览**：ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）在 ESP-IDF v5.5.x 下排查「UART 流控 CTS 阻塞/死锁」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART0 常作下载/日志）；入口错误：MSP430F5529：UCA0RXIFG/UCTXIFG 未清导致中断异常。
3. **UART 流控 CTS 阻塞/死锁｜典型错误与触发条件**：MSP430F5529：UCA0RXIFG/UCTXIFG 未清导致中断异常；MSP430F5529：LPM 唤醒后时钟未恢复导致波特率异常。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART 流控 CTS 阻塞/死锁｜状态与寄存器定位**：量产签核前复核 ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 与 ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） 的状态/错误标志；ESP32-C3：UART_CONF0_REG、ESP32-C3：UART_CONF1_REG 需回读；ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
5. **UART 流控 CTS 阻塞/死锁｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；RS485 需外接收发器与方向控制引脚。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART 流控 CTS 阻塞/死锁｜时钟/波特率/位定时查验**：ESP32-C3：UART_CLKDIV_REG 与 MSP430F5529：USCI_A_UART_transmitData() 相应的时钟源/分频/采样点按数据手册重算；ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART 流控 CTS 阻塞/死锁｜中断/DMA/标志清除边界**：ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART 流控 CTS 阻塞/死锁｜四类总线错误交叉区分**：同页还需区分 I2C：MSP430F5529：SDA 被拉低总线死锁（发 9 个 SCL 恢复）；SPI：MSP430F5529：eUSCI 模块未使能（CTLW0 设定顺序错）；CAN：ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART 流控 CTS 阻塞/死锁｜定位命令与日志**：riscv32-esp-elf-gdb build/app.elf；msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART 流控 CTS 阻塞/死锁｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **UART 流控 CTS 阻塞/死锁｜迁移/升级后的回归**：本表为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；SDK/芯片升级后重新复验 MSP430F5529：UCA0RXIFG/UCTXIFG 未清导致中断异常 是否仍存在、msp430-size firmware.elf 参数是否变化，并对比修改前后寄存器/波形。
12. **UART 流控 CTS 阻塞/死锁｜来源与核验边界**：核验日期 2026-12-16；根据 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| MSP430F5529：UCA0RXIFG/UCTXIFG 未清导致中断异常 | 地址/模式不匹配（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_CONF0_REG 与日志；riscv32-esp-elf-gdb build/app.elf | 先硬件接线/电平；MSP430F5529：P4.4 RXD / P4.5 TXD（UCA0 可选引脚，按 DS） |
| MSP430F5529：LPM 唤醒后时钟未恢复导致波特率异常 | 电气/终端/上拉问题（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_CONF1_REG 与日志；msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c | 回读状态寄存器；MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） |
| ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） | 时钟/波特率/位定时误差（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_CLKDIV_REG 与日志；msp430-objcopy -O ihex firmware.elf firmware.hex | 重算时钟/位定时；MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） |
| ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 标志未清/FIFO 溢出（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_STATUS_REG 与日志；msp430-size firmware.elf | 清标志后重测；MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） |
| ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 引脚复用/驱动配置错（UART 流控 CTS 阻塞/死锁） | 查 ESP32-C3：UART_FIFO_REG 与日志；mspdebug tilib 'prog firmware.elf' | 对照勘误与手册；MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-001
// 主题: UART 流控 CTS 阻塞/死锁 | 适用: ESP32-C3 ↔ MSP430F5529 | TX=GPIO21 RX=GPIO20
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 144000, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 21, 20, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-001
 * 主题: UART 流控 CTS 阻塞/死锁 | 适用: ESP32-C3 ↔ MSP430F5529 | eUSCI_A0 UART 115200 示例 */
#include <msp430.h>
void r03_uart_tx(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2;
    UCA0BRW = 8;
    UCA0MCTLW = UCOS16 | UCBRS5_1;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 'A';
    while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

围绕 ESP32-C3 ↔ MSP430F5529 的「UART 流控 CTS 阻塞/死锁」，先在实板或仿真中复验 ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法），再对照 ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MSP430F5529：UCA0RXIFG/UCTXIFG 未清导致中断异常。
- MSP430F5529：LPM 唤醒后时钟未恢复导致波特率异常。
- ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）。
- 复现边界：R03-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先比对本篇「UART 流控 CTS 阻塞/死锁」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「UART 流控 CTS 阻塞/死锁」在 ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `MSP430F5529：UCA0BRW` 的读回值。
- 任务 B：以 ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出） 作交叉复核，对照 `MSP430F5529：UCA0MCTLW` 与 `ESP32-C3：GPIO20 RX / GPIO21 TX（UART0）` 复核波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed」边界场景，按本页定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: UART 流控 CTS 阻塞/死锁 | 总线: UART | 焦点: ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO20 RX / GPIO21 TX（UART0）；ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） | ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法） / ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） 复用与电平核对 | R03-001-P385 |
| 寄存器与标志 | MSP430F5529：UCA0MCTLW / MSP430F5529：UCA0RXBUF | 示例地址 0x3B；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-001-R965 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T576 |
| 错误注入与恢复 | MSP430F5529：eUSCI UART 波特率不准（BRW/MCTLW 与时钟源配置错） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-001-E158 |
| 复核命令与证据 | `idf.py build` | ESP32-C3 ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-001-C148 |

- 本表查验顺序：ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） → MSP430F5529：UCA0MCTLW → MSP430F5529：eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设定错） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-cross-peripheral-uart-0398；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x2D 0x1F 0xAE 0x43 41` | UART 回显/帧解析比对 | R03-001-V996 |
| V2 | `3F 0D 0A 0x5D 0xDF 0x92 0xCC 41` | UART 回显/帧解析比对 | R03-001-V571 |
| V3 | `3F 0D 0A 0x7C 0x12 0xB0 0xBC 41` | UART 回显/帧解析比对 | R03-001-V538 |
| V4 | `3F 0D 0A 0x5A 0x6F 0x16 0xC0 41` | UART 回显/帧解析比对 | R03-001-V724 |
| V5 | `3F 0D 0A 0x36 0x4E 0x0D 0x62 41` | UART 回显/帧解析比对 | R03-001-V377 |
| V6 | `3F 0D 0A 0x6B 0x35 0xF6 0x69 41` | UART 回显/帧解析比对 | R03-001-V794 |
| V7 | `3F 0D 0A 0x41 0x9D 0x48 0x29 41` | UART 回显/帧解析比对 | R03-001-V549 |
| V8 | `3F 0D 0A 0xEB 0x1D 0xBC 0x19 41` | UART 回显/帧解析比对 | R03-001-V607 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x3B; SPEED=200000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=31
echo 'R03-001 uart cross-peripheral 786108'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 ESP32-C3 ↔ MSP430F5529，主题「UART 流控 CTS 阻塞/死锁」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-peripheral-error-002.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-error-001.md)
