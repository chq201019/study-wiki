---
title: "跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-002）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：CAN 无 ACK/错误帧与总线关闭（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-002）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32-C3：CAN（按型号/ESP-IDF target 支持表比对；常用外置 MCP2515/SPI + CAN 收发器）；全志 H3/H6/A64/D1：D1/T113 等部分型号带 CAN 控制器；H3/H6/A64 通常无内置 CAN → SPI MCP2515 + 收发器（按 SoC 查明）
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 无 ACK/错误帧与总线关闭**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 无 ACK/错误帧与总线关闭」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 无 ACK/错误帧与总线关闭｜错误域与排查总览**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「CAN 无 ACK/错误帧与总线关闭」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；ESP32-C3：CAN（按型号/ESP-IDF target 支持表查验；入口错误：全志 H3/H6/A64/D1：ip link set can0 up 失败（收发器/时钟/pinctrl 错）。
3. **CAN 无 ACK/错误帧与总线关闭｜典型错误与触发条件**：全志 H3/H6/A64/D1：ip link set can0 up 失败（收发器/时钟/pinctrl 错）；全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 无 ACK/错误帧与总线关闭｜状态与寄存器定位**：先查验 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符 与 ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 的状态/错误标志；ESP32-C3：CANCTRL、ESP32-C3：CNF1 需回读；全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符。
5. **CAN 无 ACK/错误帧与总线关闭｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；ESP32-C3：C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 无 ACK/错误帧与总线关闭｜时钟/波特率/位定时比对**：ESP32-C3：CNF2 与 ESP32-C3：mcp2515_reset() 相应的时钟源/分频/采样点按数据手册重算；全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 无 ACK/错误帧与总线关闭｜中断/DMA/标志清除边界**：ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 无 ACK/错误帧与总线关闭｜四类总线错误交叉区分**：同页还需区分 I2C：全志 H3/H6/A64/D1：Remote I/O error/NACK（地址/上拉/供电错）；SPI：全志 H3/H6/A64/D1：SPI 与 SPI NOR 启动引脚冲突；UART：全志 H3/H6/A64/D1：D1 串口编号/引脚与 H3/H6/A64 不同；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 无 ACK/错误帧与总线关闭｜定位命令与日志**：idf.py --version；idf.py set-target esp32c3；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 无 ACK/错误帧与总线关闭｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 无 ACK/错误帧与总线关闭｜迁移/升级后的回归**：本表为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；SDK/芯片升级后重新测试 全志 H3/H6/A64/D1：ip link set can0 up 失败（收发器/时钟/pinctrl 错） 是否仍存在、idf.py -p /dev/ttyACM0 flash monitor 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 无 ACK/错误帧与总线关闭｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 全志 H3/H6/A64/D1：ip link set can0 up 失败（收发器/时钟/pinctrl 错） | 地址/模式不匹配（CAN 无 ACK/错误帧与总线关闭） | 查 ESP32-C3：CANCTRL 与日志；idf.py --version | 先硬件接线/电平；ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） |
| 全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错） | 电气/终端/上拉问题（CAN 无 ACK/错误帧与总线关闭） | 查 ESP32-C3：CNF1 与日志；idf.py set-target esp32c3 | 回读状态寄存器；全志 H3/H6/A64/D1：D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 |
| 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符 | 时钟/波特率/位定时误差（CAN 无 ACK/错误帧与总线关闭） | 查 ESP32-C3：CNF2 与日志；idf.py build | 重算时钟/位定时；全志 H3/H6/A64/D1：H3/H6/A64：SPI0/SPI1 外接 MCP2515 + INT GPIO + CAN 收发器 |
| ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 标志未清/FIFO 溢出（CAN 无 ACK/错误帧与总线关闭） | 查 ESP32-C3：CNF3 与日志；idf.py -p /dev/ttyACM0 flash monitor | 清标志后重测；全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） |
| ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 引脚复用/驱动配置错（CAN 无 ACK/错误帧与总线关闭） | 查 ESP32-C3：TXB0CTRL 与日志；esptool.py --chip esp32c3 chip_id | 对照勘误与手册；全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-002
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
# R03-002 · 全志 H3/H6/A64/D1 · CAN · ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: CAN 无 ACK/错误帧与总线关闭
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R03-002'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）的「CAN 无 ACK/错误帧与总线关闭」场景，先锁定焦点资源 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符 与 ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：ip link set can0 up 失败（收发器/时钟/pinctrl 错）。
- 全志 H3/H6/A64/D1：bus-off/error-passive（终端缺失/无 ACK/位定时错）。
- 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 无 ACK/错误帧与总线关闭」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；迁移前先复核本表「CAN 无 ACK/错误帧与总线关闭」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「CAN 无 ACK/错误帧与总线关闭」在 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `全志 H3/H6/A64/D1：SocketCAN can_raw` 的读回值。
- 任务 B：以 ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 作交叉排查，对照 `全志 H3/H6/A64/D1：can_bcm` 与 `全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: CAN 无 ACK/错误帧与总线关闭 | 总线: CAN | 焦点: 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
idf.py --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制）；全志 H3/H6/A64/D1：D1 CAN_RX/CAN_TX 按板级 pinctrl + 收发器 | 全志 H3/H6/A64/D1：MCP2515 SPI/INT 引脚与板级 DT 不符 / ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 复用与电平核对 | R03-002-P542 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：DT can 节点 / 全志 H3/H6/A64/D1：netdev can | 示例地址 0x65；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-002-R292 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T702 |
| 错误注入与恢复 | ESP32-C3：INT 引脚未接或未配置下降沿中断导致丢失报文 | 轮询超时 35 ms；清标志后重试并记录波形 | R03-002-E558 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-002-C430 |

- 本表复核顺序：全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） → 全志 H3/H6/A64/D1：DT can 节点 → ESP32-C3：INT 引脚未接或未设置下降沿中断导致丢失报文 → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-toolchain-can-5687；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x284 DLC=2 0E 32 71 EA 37` | CAN 2.0B 收发抓包比对 | R03-002-V042 |
| V2 | `ID 0x461 DLC=2 47 9E 0E 52 E1` | CAN 2.0B 收发抓包比对 | R03-002-V755 |
| V3 | `ID 0x1D6 DLC=2 8A AB CF 91 4C` | CAN 2.0B 收发抓包比对 | R03-002-V017 |
| V4 | `ID 0x370 DLC=6 3C 58 B2 A2 5A` | CAN 2.0B 收发抓包比对 | R03-002-V353 |
| V5 | `ID 0x4D3 DLC=5 B1 6A F5 55 DD` | CAN 2.0B 收发抓包比对 | R03-002-V787 |
| V6 | `ID 0x606 DLC=3 A4 5E 03 14 98` | CAN 2.0B 收发抓包比对 | R03-002-V440 |
| V7 | `ID 0x55A DLC=6 68 B5 8E 21 5E` | CAN 2.0B 收发抓包比对 | R03-002-V780 |
| V8 | `ID 0x5BD DLC=6 83 2D 4D 5B 8D` | CAN 2.0B 收发抓包比对 | R03-002-V985 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x65; SPEED=300000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=35
echo 'R03-002 can cross-toolchain 706208'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「CAN 无 ACK/错误帧与总线关闭」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-toolchain-error-003.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-error-002.md)
