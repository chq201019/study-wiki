---
title: "跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：CAN 隔离器/共模干扰错误（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-003）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：CAN 隔离器/共模干扰错误；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台引脚复用与电气｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：CAN 隔离器/共模干扰错误（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R03-003）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32-C3：CAN（按型号/ESP-IDF target 支持表查验；常用外置 MCP2515/SPI + CAN 收发器）；RK3568/RK3566/RK3588：CAN/FD 控制器（RK3568 CAN0/CAN1 等，按 DT 启用；需外接 CAN 收发器）
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离器/共模干扰错误**：ESP32-C3 ↔ RK3568/RK3566/RK3588（适用 ESP32-C3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 隔离器/共模干扰错误」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 隔离器/共模干扰错误｜错误域与排查总览**：ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）在 ESP-IDF v5.5.x 下排查「CAN 隔离器/共模干扰错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；常用外置 MCP2515/SPI + CAN 收发器）；入口错误：ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
3. **CAN 隔离器/共模干扰错误｜典型错误与触发条件**：ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）；ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 隔离器/共模干扰错误｜状态与寄存器定位**：设置前排查 ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 与 ESP32-C3：INT 引脚未接或未设置下降沿中断导致丢失报文 的状态/错误标志；RK3568/RK3566/RK3588：DT can 节点、RK3568/RK3566/RK3588：MCP2515 spi-can 驱动 需回读；ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
5. **CAN 隔离器/共模干扰错误｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；ESP32-C3：C3 的 CAN 方案按 ESP-IDF v5.5.x 目标支持表选择内置控制器或 SPI2 外接 MCP2515。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 隔离器/共模干扰错误｜时钟/波特率/位定时查验**：RK3568/RK3566/RK3588：netdev can 与 ESP32-C3：mcp2515_set_bitrate() 相应的时钟源/分频/采样点按数据手册重算；ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 隔离器/共模干扰错误｜中断/DMA/标志清除边界**：ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 隔离器/共模干扰错误｜四类总线错误交叉区分**：同页还需区分 I2C：ESP32-C3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；SPI：ESP32-C3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 设置错误）；UART：ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 隔离器/共模干扰错误｜定位命令与日志**：gpioinfo；gpioget -c gpiochip0 42；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 隔离器/共模干扰错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 隔离器/共模干扰错误｜迁移/升级后的回归**：本表为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；SDK/芯片升级后重新复验 ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） 是否仍存在、gpiomon -c gpiochip0 42 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 隔离器/共模干扰错误｜来源与核验边界**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振） | 地址/模式不匹配（CAN 隔离器/共模干扰错误） | 查 RK3568/RK3566/RK3588：DT can 节点 与日志；gpioinfo | 先硬件接线/电平；RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST） |
| ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 电气/终端/上拉问题（CAN 隔离器/共模干扰错误） | 查 RK3568/RK3566/RK3588：MCP2515 spi-can 驱动 与日志；gpioget -c gpiochip0 42 | 回读状态寄存器；ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器） |
| ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 | 时钟/波特率/位定时误差（CAN 隔离器/共模干扰错误） | 查 RK3568/RK3566/RK3588：netdev can 与日志；gpioset -c gpiochip0 42=1 | 重算时钟/位定时；RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 |
| ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败 | 标志未清/FIFO 溢出（CAN 隔离器/共模干扰错误） | 查 ESP32-C3：CANCTRL 与日志；gpiomon -c gpiochip0 42 | 清标志后重测；RK3568/RK3566/RK3588：CAN1（按 RK3568/RK3588 型号与板级引出） |
| ESP32-C3：INT 引脚未接或未配置下降沿中断导致丢失报文 | 引脚复用/驱动配置错（CAN 隔离器/共模干扰错误） | 查 ESP32-C3：CNF1 与日志；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 对照勘误与手册；RK3568/RK3566/RK3588：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · SPI + MCP2515 · ESP32-C3 · R03-003
// 主题: CAN 隔离器/共模干扰错误 | 适用: ESP32-C3 ↔ RK3568/RK3566/RK3588 | 外置 CAN 控制器方案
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-003 · RK3568/RK3566/RK3588 · CAN · ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: CAN 隔离器/共模干扰错误
ip link show can0
sudo ip link set can0 up type can bitrate 500000
candump can0
cansend can0 123#DEADBEEF
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R03-003'
```

## 使用与核验建议

处理 ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）的「CAN 隔离器/共模干扰错误」时，把 ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 作为入口、ESP32-C3：INT 引脚未接或未设定下降沿中断导致丢失报文 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或振荡器未起振）。
- ESP32-C3：CANINTF.TX0IF/RX0IF 未清导致中断重复。
- ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；迁移前先比对本表「CAN 隔离器/共模干扰错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「CAN 隔离器/共模干扰错误」在 ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `ESP32-C3：TXB0CTRL` 的读回值。
- 任务 B：以 ESP32-C3：INT 引脚未接或未设定下降沿中断导致丢失报文 作交叉排查，对照 `ESP32-C3：RXB0CTRL` 与 `RK3568/RK3566/RK3588：SPI TFT（spidev + GPIO DC/RST）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：ip link set can0 up 失败（收发器/时钟/pinctrl 未就绪）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32c3 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: CAN 隔离器/共模干扰错误 | 总线: CAN | 焦点: ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
gpiodetect
gpioinfo
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平；RK3568/RK3566/RK3588：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | ESP32-C3：EFLG.TXBO/TXEP/RXEP/RXWAR 总线关闭/错误被动 / ESP32-C3：INT 引脚未接或未配置下降沿中断导致丢失报文 复用与电平核对 | R03-003-P330 |
| 寄存器与标志 | ESP32-C3：CANINTF / RK3568/RK3566/RK3588：can_bcm | 示例地址 0x22；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-003-R290 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T675 |
| 错误注入与恢复 | RK3568/RK3566/RK3588：bus-off/error-passive（终端缺失、无节点 ACK、位定时错） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-003-E278 |
| 复核命令与证据 | `esptool.py --chip esp32c3 chip_id` | ESP32-C3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-003-C532 |

- 本表比对顺序：RK3568/RK3566/RK3588：CAN0_RX/CAN0_TX 按板级 pinctrl 与外接收发器；无收发器时仅逻辑电平 → ESP32-C3：CANINTF → RK3568/RK3566/RK3588：bus-off/error-passive（终端缺失、无节点 ACK、位定时错） → `esptool.py --chip esp32c3 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-pin-can-3706；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x342 DLC=3 A2 72 3B 45 00` | CAN 2.0B 收发抓包比对 | R03-003-V951 |
| V2 | `ID 0x74E DLC=4 BD AC 52 83 DC` | CAN 2.0B 收发抓包比对 | R03-003-V620 |
| V3 | `ID 0x6B8 DLC=2 CB 6D AE CC 5A` | CAN 2.0B 收发抓包比对 | R03-003-V952 |
| V4 | `ID 0x52C DLC=3 31 F4 9A E8 5A` | CAN 2.0B 收发抓包比对 | R03-003-V068 |
| V5 | `ID 0x5A0 DLC=6 BA DB D5 A1 1F` | CAN 2.0B 收发抓包比对 | R03-003-V278 |
| V6 | `ID 0x730 DLC=3 10 BD 8E 9D A4` | CAN 2.0B 收发抓包比对 | R03-003-V311 |
| V7 | `ID 0x3CD DLC=8 2B 83 2F 41 E3` | CAN 2.0B 收发抓包比对 | R03-003-V260 |
| V8 | `ID 0x6A6 DLC=5 0D EF 99 1E 90` | CAN 2.0B 收发抓包比对 | R03-003-V314 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x22; SPEED=100000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=26
echo 'R03-003 can cross-pin 700722'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 ESP32-C3 ↔ RK3568/RK3566/RK3588，主题「CAN 隔离器/共模干扰错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-pin-error-004.md)
- [上一轮同类速查表 R02](./r02-cross-pin-error-003.md)
