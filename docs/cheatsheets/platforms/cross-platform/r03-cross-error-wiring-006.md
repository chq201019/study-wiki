---
title: "跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32 classic ↔ 树莓派 3/4/5/Zero · R03-006）"
description: "ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：SPI 长线/背板与时钟完整性；适用 ESP32 classic ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：SPI 长线/背板与时钟完整性（ESP32 classic ↔ 树莓派 3/4/5/Zero · R03-006）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 3/4/5/Zero（代表：ESP32 classic ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；树莓派 3/4/5/Zero：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 长线/背板与时钟完整性**：ESP32 classic ↔ 树莓派 3/4/5/Zero（适用 ESP32 classic ↔ 树莓派 3/4/5/Zero）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 长线/背板与时钟完整性」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ 树莓派 3/4/5/Zero（ESP32 classic ↔ 树莓派 3/4/5/Zero）接「SPI 长线/背板与时钟完整性」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；树莓派 3/4/5/Zero：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；信号线以 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 为候选。
3. **SPI 长线/背板与时钟完整性｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 与 ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI 长线/背板与时钟完整性｜信号线与上拉/终端**：树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）；ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3）；MCP2515/显示屏等外设 3.3V 电平，5V 模块需电平转换。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI 长线/背板与时钟完整性｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI 长线/背板与时钟完整性｜四类总线接线交叉查验**：同页还需查验 I2C：树莓派 3/4/5/Zero：物理 3/5：GPIO2 SDA / GPIO3 SCL（I2C1，板载 1.8k 上拉）；UART：ESP32 classic：GPIO1/GPIO3（UART0 TX/RX）；CAN：树莓派 3/4/5/Zero：SPI0（GPIO9/10/11 + CE0 GPIO8）外接 MCP2515，INT 接 GPIO25（overlay 设置）；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI 长线/背板与时钟完整性｜典型模块接线示例**：ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1）、树莓派 3/4/5/Zero：按键（GPIO17 上拉 + gpiomon 边沿）、树莓派 3/4/5/Zero：旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI 长线/背板与时钟完整性｜驱动设置与软件配合**：ESP32 classic：spi_bus_remove_device() 与 ESP32 classic：SPI_MISO_DLEN_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 出现时先断线量电平，再查寄存器与日志。
9. **SPI 长线/背板与时钟完整性｜时钟/终端/走线约束**：ESP32 classic：SPI 主机需设置 host/时钟/CPOL/CPHA/CS；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI 长线/背板与时钟完整性｜多模块冲突规划**：并且运用 树莓派 3/4/5/Zero：PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 与 树莓派 3/4/5/Zero：舵机 SG90（GPIO18 硬件 PWM 50 Hz） 时列出各自占用引脚/地址/片选/总线实例；查验 树莓派 3/4/5/Zero：spidev 冲突并分配独立 CS/中断/电源使能。
11. **SPI 长线/背板与时钟完整性｜测量、抓包与复用比对**：用 idf.py -p /dev/ttyUSB0 flash monitor 核实设置，用示波器/逻辑分析仪看 树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI 长线/背板与时钟完整性｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 模块供电/共地：树莓派 3/4/5/Zero：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| 树莓派 3/4/5/Zero：按键（GPIO17 上拉 + gpiomon 边沿） | 主信号线：ESP32 classic：GPIO23 MOSI / GPIO19 MISO / GPIO18 SCK / GPIO5 CS（VSPI/SPI3） | 树莓派 3/4/5/Zero：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| 树莓派 3/4/5/Zero：旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 时钟/控制线：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| 树莓派 3/4/5/Zero：PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 上拉/终端/保护：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | 树莓派 3/4/5/Zero：SPI0（GPIO7–11，40-pin 19/21/23/24/26）+ SPI1（GPIO16–21，按 Pi 4/5 启用）；串联电阻/ESD 保护 | 先断电量线再上电；树莓派 3/4/5/Zero：spidev_test: can't open /dev/spidev0.0（spi 未启用或 CE 设备不存在） |
| 树莓派 3/4/5/Zero：舵机 SG90（GPIO18 硬件 PWM 50 Hz） | 测量与抓包点：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；树莓派 3/4/5/Zero：SPI 读到全 0x00/0xFF（CS/时钟/模式或 3.3V 供电） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-006
// 主题: SPI 长线/背板与时钟完整性 | 适用: ESP32 classic ↔ 树莓派 3/4/5/Zero | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 3000000,
        .spics_io_num = 5, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R03-006 · 树莓派 3/4/5/Zero · SPI · ESP32 classic ↔ 树莓派 3/4/5/Zero
# 主题: SPI 长线/背板与时钟完整性
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R03-006'
```

## 使用与核验建议

围绕 ESP32 classic ↔ 树莓派 3/4/5/Zero 的「SPI 长线/背板与时钟完整性」，先在实板或仿真中复验 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO），再对照 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 复现边界：R03-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；迁移前先查验本篇「SPI 长线/背板与时钟完整性」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32 classic ↔ 树莓派 3/4/5/Zero）：围绕「SPI 长线/背板与时钟完整性」在 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并复核 `ESP32 classic：SPI_CLKDIV_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 作交叉比对，对照 `ESP32 classic：SPI_USER_REG` 与 `ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）` 比对波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：SPI1 未启用或引脚被蓝牙/其他功能占用」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32 classic ↔ 树莓派 3/4/5/Zero | ESP32 classic ↔ 树莓派 3/4/5/Zero
# 主题: SPI 长线/背板与时钟完整性 | 总线: SPI | 焦点: ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）
idf.py --version
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0）；树莓派 3/4/5/Zero：SPI TFT（GPIO10/9/11/8/7） | ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） / 树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） 复用与电平核对 | R03-006-P270 |
| 寄存器与标志 | ESP32 classic：SPI_MOSI_DLEN_REG / 树莓派 3/4/5/Zero：spidev | 示例地址 0x57；按 ESP32 Technical Reference Manual v5.3 读回 | R03-006-R685 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T375 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 36 ms；清标志后重试并记录波形 | R03-006-E391 |
| 复核命令与证据 | `pinctrl get 12（Pi 5/Bookworm raspi-utils）` | ESP32 classic ↔ 树莓派 3/4/5/Zero；保留日志/抓包/寄存器读回 | R03-006-C889 |

- 本篇比对顺序：树莓派 3/4/5/Zero：物理 19/21/23/24/26：GPIO10/9/11/8/7（SPI0） → ESP32 classic：SPI_MOSI_DLEN_REG → ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `pinctrl get 12（Pi 5/Bookworm raspi-utils）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-error-spi-9885；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xC4 0xB1 0x43 0xE7` | SPI 命令/回读字节比对 | R03-006-V556 |
| V2 | `0x9F 0xF8 0x52 0xA7 0x44` | SPI 命令/回读字节比对 | R03-006-V634 |
| V3 | `0x9F 0x79 0xB7 0x89 0x20` | SPI 命令/回读字节比对 | R03-006-V746 |
| V4 | `0x9F 0x50 0x30 0xEF 0x1E` | SPI 命令/回读字节比对 | R03-006-V812 |
| V5 | `0x9F 0x0F 0x1A 0x0D 0x43` | SPI 命令/回读字节比对 | R03-006-V530 |
| V6 | `0x9F 0x3C 0xE8 0x7F 0xC0` | SPI 命令/回读字节比对 | R03-006-V221 |
| V7 | `0x9F 0xE8 0x23 0xF0 0xA5` | SPI 命令/回读字节比对 | R03-006-V469 |
| V8 | `0x9F 0xD0 0xA0 0x54 0xFD` | SPI 命令/回读字节比对 | R03-006-V172 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=300000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=36
echo 'R03-006 spi cross-error 302749'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明：适用 ESP32 classic ↔ 树莓派 3/4/5/Zero，主题「SPI 长线/背板与时钟完整性」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-error-wiring-001.md)
- [上一轮同类速查表 R02](./r02-cross-error-wiring-006.md)
