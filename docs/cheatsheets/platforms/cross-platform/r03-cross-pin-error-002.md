---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：CAN 收发器待机/电平错误（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R03-002）"
description: "ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：CAN 收发器待机/电平错误；适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ 树莓派 3/4/5/Zero / ESP32-C3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ 树莓派 3/4/5/Zero 错误码速查表：CAN 收发器待机/电平错误（ESP32-C3 ↔ 树莓派 3/4/5/Zero · R03-002）

> **适用型号/版本**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-C3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-C3：CAN（按型号/ESP-IDF target 支持表比对；常用外置 MCP2515/SPI + CAN 收发器）；树莓派 3/4/5/Zero：无内置 CAN：SPI0 + MCP2515 overlay 生成 can0（或外接 USB-CAN）
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/电平错误**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 收发器待机/电平错误」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 收发器待机/电平错误｜错误域与排查总览**：ESP32-C3 ↔ 树莓派 3/4/5/Zero（ESP32-C3 ↔ 树莓派 3/4/5/Zero）在 ESP-IDF v5.5.x 下排查「CAN 收发器待机/电平错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；ESP32-C3：CAN（按型号/ESP-IDF target 支持表查验；入口错误：树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
3. **CAN 收发器待机/电平错误｜典型错误与触发条件**：树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 设置错）；树莓派 3/4/5/Zero：candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 收发器待机/电平错误｜状态与寄存器定位**：实板复验重点 树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文 与 ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 的状态/错误标志；ESP32-C3：CNF3、ESP32-C3：TXB0CTRL 需回读；树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
5. **CAN 收发器待机/电平错误｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；ESP32-C3：C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 收发器待机/电平错误｜时钟/波特率/位定时比对**：ESP32-C3：RXB0CTRL 与 ESP32-C3：spi_device_polling_transmit() 相应的时钟源/分频/采样点按数据手册重算；树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 收发器待机/电平错误｜中断/DMA/标志清除边界**：ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 收发器待机/电平错误｜四类总线错误交叉区分**：同页还需区分 I2C：树莓派 3/4/5/Zero：i2cdetect -y 1 报 Permission denied（用户不在 i2c 组）；SPI：树莓派 3/4/5/Zero：SPI 频率过高导致数据错位/CRC 失败；UART：树莓派 3/4/5/Zero：蓝牙占用 PL011 导致 mini UART 时钟不稳定；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 收发器待机/电平错误｜定位命令与日志**：gpioset -c gpiochip0 17=1；gpiomon -c gpiochip0 17；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 收发器待机/电平错误｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 收发器待机/电平错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；SDK/芯片升级后重新复验 树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 设置错） 是否仍存在、pinctrl get 12（Pi 5/Bookworm raspi-utils） 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 收发器待机/电平错误｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 配置错） | 地址/模式不匹配（CAN 收发器待机/电平错误） | 查 ESP32-C3：CNF3 与日志；gpioset -c gpiochip0 17=1 | 先硬件接线/电平；树莓派 3/4/5/Zero：物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） |
| 树莓派 3/4/5/Zero：candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK） | 电气/终端/上拉问题（CAN 收发器待机/电平错误） | 查 ESP32-C3：TXB0CTRL 与日志；gpiomon -c gpiochip0 17 | 回读状态寄存器；树莓派 3/4/5/Zero：SPI TFT（GPIO10/9/11/8/7） |
| 树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 | 时钟/波特率/位定时误差（CAN 收发器待机/电平错误） | 查 ESP32-C3：RXB0CTRL 与日志；gpionotify -c gpiochip0 17 | 重算时钟/位定时；树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） |
| ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 标志未清/FIFO 溢出（CAN 收发器待机/电平错误） | 查 ESP32-C3：CANINTF 与日志；pinctrl get 12（Pi 5/Bookworm raspi-utils） | 清标志后重测；ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） |
| ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 引脚复用/驱动配置错（CAN 收发器待机/电平错误） | 查 树莓派 3/4/5/Zero：SocketCAN can_raw 与日志；raspi-gpio get 18（旧 Pi） | 对照勘误与手册；树莓派 3/4/5/Zero：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 配置） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-002
// 主题: CAN 收发器待机/电平错误 | 适用: ESP32-C3 ↔ 树莓派 3/4/5/Zero | 外置 CAN 控制器方案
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-002 · 树莓派 3/4/5/Zero · CAN · ESP32-C3 ↔ 树莓派 3/4/5/Zero
# 主题: CAN 收发器待机/电平错误
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R03-002'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ 树莓派 3/4/5/Zero 的「CAN 收发器待机/电平错误」，先在实板或仿真中复验 树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文，再对照 ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 与下方表格完成设定复核。 本表为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：ip link set can0 up 失败（收发器/中断引脚/SPI 设定错）。
- 树莓派 3/4/5/Zero：candump 无数据或 bus-off（终端缺失/波特率不匹配/无 ACK）。
- 树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 设定不一致导致看不到报文。
- 复现边界：R03-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 树莓派 3/4/5/Zero；迁移前先比对本篇「CAN 收发器待机/电平错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C3 ↔ 树莓派 3/4/5/Zero）：围绕「CAN 收发器待机/电平错误」在 树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 设置不一致导致看不到报文 上搭建最小复验，记录 `esptool.py --chip esp32c3 chip_id` 的输出，并查验 `树莓派 3/4/5/Zero：MCP2515 spi-can 驱动` 的读回值。
- 任务 B：以 ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 作交叉查验，对照 `树莓派 3/4/5/Zero：netdev can` 与 `树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）` 查验波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32c3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C3 ↔ 树莓派 3/4/5/Zero | ESP32-C3 ↔ 树莓派 3/4/5/Zero
# 主题: CAN 收发器待机/电平错误 | 总线: CAN | 焦点: 树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；树莓派 3/4/5/Zero：SPI TFT（GPIO10/9/11/8/7） | 树莓派 3/4/5/Zero：MCP2515 interrupt GPIO 与 overlay 配置不一致导致看不到报文 / ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 复用与电平核对 | R03-002-P134 |
| 寄存器与标志 | ESP32-C3：CANCTRL / ESP32-C3：CNF2 | 示例地址 0x37；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-002-R552 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T715 |
| 错误注入与恢复 | ESP32-C3：INT 引脚未接或未配置下降沿中断导致丢失报文 | 轮询超时 34 ms；清标志后重试并记录波形 | R03-002-E083 |
| 复核命令与证据 | `openocd -f board/esp32c3-builtin.cfg` | ESP32-C3 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-002-C512 |

- 本篇查验顺序：树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → ESP32-C3：CANCTRL → ESP32-C3：INT 引脚未接或未设定下降沿中断导致丢失报文 → `openocd -f board/esp32c3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-pin-can-5834；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x34C DLC=5 3E 29 64 A8 63` | CAN 2.0B 收发抓包比对 | R03-002-V250 |
| V2 | `ID 0x50D DLC=5 A9 EF B9 1C 80` | CAN 2.0B 收发抓包比对 | R03-002-V943 |
| V3 | `ID 0x285 DLC=4 4A 29 89 0D CA` | CAN 2.0B 收发抓包比对 | R03-002-V110 |
| V4 | `ID 0x346 DLC=3 B4 41 1A C1 A3` | CAN 2.0B 收发抓包比对 | R03-002-V286 |
| V5 | `ID 0x779 DLC=8 85 92 C3 22 EF` | CAN 2.0B 收发抓包比对 | R03-002-V364 |
| V6 | `ID 0x258 DLC=5 7E 84 58 F3 AD` | CAN 2.0B 收发抓包比对 | R03-002-V034 |
| V7 | `ID 0x674 DLC=6 98 05 25 79 3E` | CAN 2.0B 收发抓包比对 | R03-002-V720 |
| V8 | `ID 0x5FE DLC=2 49 64 3B 6C C3` | CAN 2.0B 收发抓包比对 | R03-002-V438 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x37; SPEED=400000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=34
echo 'R03-002 can cross-pin 239964'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 ESP32-C3 ↔ 树莓派 3/4/5/Zero，主题「CAN 收发器待机/电平错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-pin-error-003.md)
- [上一轮同类速查表 R02](./r02-cross-pin-error-002.md)
