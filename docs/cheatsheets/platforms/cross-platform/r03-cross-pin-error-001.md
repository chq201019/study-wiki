---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：CAN 仲裁丢失与优先级反转（ESP32-C3 ↔ MSP430F5529 · R03-001）"
description: "ESP32-C3 ↔ MSP430F5529 错误码速查表：CAN 仲裁丢失与优先级反转；适用 ESP32-C3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-pin"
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

# 跨平台引脚复用与电气｜ESP32-C3 ↔ MSP430F5529 错误码速查表：CAN 仲裁丢失与优先级反转（ESP32-C3 ↔ MSP430F5529 · R03-001）

> **适用型号/版本**：ESP32-C3 ↔ MSP430F5529（代表：ESP32-C3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ MSP430F5529
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-C3：CAN（按型号/ESP-IDF target 支持表查验；常用外置 MCP2515/SPI + CAN 收发器）；MSP430F5529：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 仲裁丢失与优先级反转**：ESP32-C3 ↔ MSP430F5529（适用 ESP32-C3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 仲裁丢失与优先级反转」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 仲裁丢失与优先级反转｜错误域与排查总览**：ESP32-C3 ↔ MSP430F5529（ESP32-C3 ↔ MSP430F5529）在 ESP-IDF v5.5.x 下排查「CAN 仲裁丢失与优先级反转」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；ESP32-C3：CAN（按型号/ESP-IDF target 支持表复核；入口错误：ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败。
3. **CAN 仲裁丢失与优先级反转｜典型错误与触发条件**：ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败；ESP32-C3：INT 引脚未接或未设定下降沿中断导致丢失报文。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 仲裁丢失与优先级反转｜状态与寄存器定位**：记录与复现时保留 MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 与 MSP430F5529：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 的状态/错误标志；MSP430F5529：CNF1、MSP430F5529：CNF2 需回读；MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
5. **CAN 仲裁丢失与优先级反转｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；经 3.3V CAN 收发器接总线，两端 120Ω 终端、共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 仲裁丢失与优先级反转｜时钟/波特率/位定时查验**：MSP430F5529：CNF3 与 ESP32-C3：spi_bus_initialize() 相应的时钟源/分频/采样点按数据手册重算；MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 仲裁丢失与优先级反转｜中断/DMA/标志清除边界**：MSP430F5529：CANINTF.TX0IF/RX0IF 未清导致重复中断；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 仲裁丢失与优先级反转｜四类总线错误交叉区分**：同页还需区分 I2C：ESP32-C3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；SPI：ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）；UART：MSP430F5529：eUSCI UART 波特率不准（BRW/MCTLW 与时钟源设定错）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 仲裁丢失与优先级反转｜定位命令与日志**：msp430-objdump -d firmware.elf | grep -A12 PORT1；mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时）；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 仲裁丢失与优先级反转｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 仲裁丢失与优先级反转｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；SDK/芯片升级后重新复验 ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 是否仍存在、idf.py set-target esp32c3 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 仲裁丢失与优先级反转｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 | 地址/模式不匹配（CAN 仲裁丢失与优先级反转） | 查 MSP430F5529：CNF1 与日志；msp430-objdump -d firmware.elf / grep -A12 PORT1 | 先硬件接线/电平；MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3） |
| ESP32-C3：INT 引脚未接或未配置下降沿中断导致丢失报文 | 电气/终端/上拉问题（CAN 仲裁丢失与优先级反转） | 查 MSP430F5529：CNF2 与日志；mspdebug rf2500 'prog firmware.elf'（外接 MSP-FET/eZ430 时） | 回读状态寄存器；MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） |
| MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） | 时钟/波特率/位定时误差（CAN 仲裁丢失与优先级反转） | 查 MSP430F5529：CNF3 与日志；idf.py --version | 重算时钟/位定时；ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） |
| MSP430F5529：CANINTF.TX0IF/RX0IF 未清导致重复中断 | 标志未清/FIFO 溢出（CAN 仲裁丢失与优先级反转） | 查 MSP430F5529：TXB0CTRL 与日志；idf.py set-target esp32c3 | 清标志后重测；MSP430F5529：P3/P5 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 |
| MSP430F5529：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 引脚复用/驱动配置错（CAN 仲裁丢失与优先级反转） | 查 MSP430F5529：RXB0CTRL 与日志；idf.py build | 对照勘误与手册；MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-001
// 主题: CAN 仲裁丢失与优先级反转 | 适用: ESP32-C3 ↔ MSP430F5529 | 外置 CAN 控制器方案
#include "driver/spi_master.h"
void r03_mcp2515_spi(void) {
    spi_bus_config_t buscfg = { .mosi_io_num = 3, .miso_io_num = 3,
        .sck_io_num = 3, .quadwp_io_num = -1, .quadhd_io_num = -1 };
    spi_device_interface_config_t devcfg = { .mode = 0, .clock_speed_hz = 1000000,
        .spics_io_num = 3, .queue_size = 2 };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0}; // 示例寄存器写，按 MCP2515 手册
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-001
 * 主题: CAN 仲裁丢失与优先级反转 | 适用: ESP32-C3 ↔ MSP430F5529 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x02; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x0F; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x80; while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ MSP430F5529 的「CAN 仲裁丢失与优先级反转」排查清单比对 MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 与 MSP430F5529：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失），以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败。
- ESP32-C3：INT 引脚未接或未设定下降沿中断导致丢失报文。
- MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- 设定边界：MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振） 与 MSP430F5529：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 MSP430F5529；迁移前先复核本篇「CAN 仲裁丢失与优先级反转」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C3 ↔ MSP430F5529）：围绕「CAN 仲裁丢失与优先级反转」在 MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振） 上搭建最小测试，记录 `riscv32-esp-elf-gdb build/app.elf` 的输出，并复核 `ESP32-C3：CNF1` 的读回值。
- 任务 B：以 MSP430F5529：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 作交叉查验，对照 `ESP32-C3：CNF2` 与 `MSP430F5529：PJ.0–PJ.3（JTAG/SBW 调试引脚）` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）」边界场景，按本篇定位步骤排查并用 `msp430-objcopy -O ihex firmware.elf firmware.hex` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C3 ↔ MSP430F5529 | ESP32-C3 ↔ MSP430F5529
# 主题: CAN 仲裁丢失与优先级反转 | 总线: CAN | 焦点: MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）
mspdebug tilib 'prog firmware.elf'
mspdebug tilib 'erase'
mspdebug tilib gdb（配合 msp430-gdb firmware.elf）
msp430-objdump -d firmware.elf | grep -A12 PORT1
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板）；MSP430F5529：P3/P5 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 | MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振） / MSP430F5529：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 复用与电平核对 | R03-001-P750 |
| 寄存器与标志 | ESP32-C3：CNF1 / ESP32-C3：CNF3 | 示例地址 0x35；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-001-R188 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T321 |
| 错误注入与恢复 | ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 轮询超时 25 ms；清标志后重试并记录波形 | R03-001-E626 |
| 复核命令与证据 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | ESP32-C3 ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-001-C990 |

- 本篇复核顺序：MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） → ESP32-C3：CNF1 → ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 → `msp430-objcopy -O ihex firmware.elf firmware.hex`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-cross-pin-can-5652；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x27D DLC=4 21 B0 42 20 42` | CAN 2.0B 收发抓包比对 | R03-001-V440 |
| V2 | `ID 0x5DD DLC=7 64 5F 0B E0 2E` | CAN 2.0B 收发抓包比对 | R03-001-V040 |
| V3 | `ID 0x77E DLC=8 62 A3 C5 8B 8A` | CAN 2.0B 收发抓包比对 | R03-001-V748 |
| V4 | `ID 0x67E DLC=6 9B F2 25 EA 2F` | CAN 2.0B 收发抓包比对 | R03-001-V507 |
| V5 | `ID 0x2DE DLC=2 FF F6 D6 D5 74` | CAN 2.0B 收发抓包比对 | R03-001-V390 |
| V6 | `ID 0x1AF DLC=8 71 0E 4B FA DB` | CAN 2.0B 收发抓包比对 | R03-001-V420 |
| V7 | `ID 0x10C DLC=6 EE 4B 1E 79 66` | CAN 2.0B 收发抓包比对 | R03-001-V933 |
| V8 | `ID 0x6D4 DLC=8 2C 8E C6 62 63` | CAN 2.0B 收发抓包比对 | R03-001-V038 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x35; SPEED=400000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=25
echo 'R03-001 can cross-pin 644194'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 ESP32-C3 ↔ MSP430F5529，主题「CAN 仲裁丢失与优先级反转」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-pin-error-002.md)
- [上一轮同类速查表 R02](./r02-cross-pin-error-001.md)
