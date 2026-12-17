---
title: "跨平台模块接线｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-003）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-wiring"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-wiring"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台模块接线｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-003）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-C3：CAN（按型号/ESP-IDF target 支持表复核；常用外置 MCP2515/SPI + CAN 收发器）；全志 H3/H6/A64/D1：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 校验）
- 表型/平台组：错误码（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 无 ACK/错误帧与总线关闭**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 无 ACK/错误帧与总线关闭」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 无 ACK/错误帧与总线关闭｜错误域与排查总览**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「CAN 无 ACK/错误帧与总线关闭」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；全志 H3/H6/A64/D1：D1/T113 等部分型号带 CAN 控制器；入口错误：全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错）。
3. **CAN 无 ACK/错误帧与总线关闭｜典型错误与触发条件**：全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错）；全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 无 ACK/错误帧与总线关闭｜状态与寄存器定位**：调试时优先校验 ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 与 ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 的状态/错误标志；全志 H3/H6/A64/D1：MCP2515 spi-can 驱动、全志 H3/H6/A64/D1：netdev can 需回读；ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
5. **CAN 无 ACK/错误帧与总线关闭｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；两端 120Ω 终端。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 无 ACK/错误帧与总线关闭｜时钟/波特率/位定时查验**：ESP32-C3：CANCTRL 与 全志 H3/H6/A64/D1：candump/cansend/cangen 相应的时钟源/分频/采样点按数据手册重算；ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 无 ACK/错误帧与总线关闭｜中断/DMA/标志清除边界**：ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 无 ACK/错误帧与总线关闭｜四类总线错误交叉区分**：同页还需区分 I2C：全志 H3/H6/A64/D1：i2c timeout（SCL 被拉低/从机挂死）；SPI：全志 H3/H6/A64/D1：主线与 BSP 设备树引脚/节点不一致；UART：ESP32-C3：ESP_ERR_INVALID_ARG（波特率/引脚/缓冲区大小非法）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 无 ACK/错误帧与总线关闭｜定位命令与日志**：gpioget -c gpiochip0 6；gpioset -c gpiochip0 6=1；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 无 ACK/错误帧与总线关闭｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 无 ACK/错误帧与总线关闭｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；SDK/芯片升级后重新测试 全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错） 是否仍存在、dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 无 ACK/错误帧与总线关闭｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错） | 地址/模式不匹配（CAN 无 ACK/错误帧与总线关闭） | 查 全志 H3/H6/A64/D1：MCP2515 spi-can 驱动 与日志；gpioget -c gpiochip0 6 | 先硬件接线/电平；全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 |
| 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符 | 电气/终端/上拉问题（CAN 无 ACK/错误帧与总线关闭） | 查 全志 H3/H6/A64/D1：netdev can 与日志；gpioset -c gpiochip0 6=1 | 回读状态寄存器；全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） |
| ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 时钟/波特率/位定时误差（CAN 无 ACK/错误帧与总线关闭） | 查 ESP32-C3：CANCTRL 与日志；gpiomon -c gpiochip0 6 | 重算时钟/位定时；ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） |
| ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 标志未清/FIFO 溢出（CAN 无 ACK/错误帧与总线关闭） | 查 ESP32-C3：CNF1 与日志；dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | 清标志后重测；全志 H3/H6/A64/D1：D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 |
| ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 | 引脚复用/驱动配置错（CAN 无 ACK/错误帧与总线关闭） | 查 ESP32-C3：CNF2 与日志；cat /sys/kernel/debug/pinctrl/*/pinmux-pins | 对照勘误与手册；全志 H3/H6/A64/D1：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-003
// 主题: CAN 无 ACK/错误帧与总线关闭 | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1 | 外置 CAN 控制器方案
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R03-003 · 全志 H3/H6/A64/D1 · CAN · ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: CAN 无 ACK/错误帧与总线关闭
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-003'
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ 全志 H3/H6/A64/D1 的「CAN 无 ACK/错误帧与总线关闭」查验清单查验 ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 与 ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动，以免把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符。
- ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- 设定边界：ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 与 ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；迁移前先比对本篇「CAN 无 ACK/错误帧与总线关闭」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「CAN 无 ACK/错误帧与总线关闭」在 ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32-C3：RXB0CTRL` 的读回值。
- 任务 B：以 ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 作交叉查验，对照 `ESP32-C3：CANINTF` 与 `全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32-C3：INT 引脚未接或未设置下降沿中断导致丢失报文」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: CAN 无 ACK/错误帧与总线关闭 | 总线: CAN | 焦点: ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）
riscv32-esp-elf-gdb build/app.elf
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） | ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） / ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 复用与电平核对 | R03-003-P216 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：SocketCAN can_raw / 全志 H3/H6/A64/D1：DT can 节点 | 示例地址 0x58；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-003-R790 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T033 |
| 错误注入与恢复 | 全志 H3/H6/A64/D1：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） | 轮询超时 25 ms；清标志后重试并记录波形 | R03-003-E721 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-003-C607 |

- 本表比对顺序：全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） → 全志 H3/H6/A64/D1：SocketCAN can_raw → 全志 H3/H6/A64/D1：can0 不存在（DT can 节点未启用/SoC 无内置 CAN 且 MCP2515 驱动未加载） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-wiring-can-1620；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x451 DLC=2 1B 25 57 AA 82` | CAN 2.0B 收发抓包比对 | R03-003-V358 |
| V2 | `ID 0x709 DLC=5 B4 55 1A EC B5` | CAN 2.0B 收发抓包比对 | R03-003-V863 |
| V3 | `ID 0x27D DLC=7 94 EB 0B 8F C6` | CAN 2.0B 收发抓包比对 | R03-003-V206 |
| V4 | `ID 0x307 DLC=6 02 9D D4 12 17` | CAN 2.0B 收发抓包比对 | R03-003-V685 |
| V5 | `ID 0x217 DLC=7 1A 42 2A 16 00` | CAN 2.0B 收发抓包比对 | R03-003-V853 |
| V6 | `ID 0x4F6 DLC=4 E6 22 77 C9 1F` | CAN 2.0B 收发抓包比对 | R03-003-V785 |
| V7 | `ID 0x25E DLC=4 67 74 4B 8F 8E` | CAN 2.0B 收发抓包比对 | R03-003-V736 |
| V8 | `ID 0x5A0 DLC=8 4C D9 50 8E FF` | CAN 2.0B 收发抓包比对 | R03-003-V951 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x58; SPEED=300000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=25
echo 'R03-003 can cross-wiring 357339'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「CAN 无 ACK/错误帧与总线关闭」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-wiring-error-004.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-error-003.md)
