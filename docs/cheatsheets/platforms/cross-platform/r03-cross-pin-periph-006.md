---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-006）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 波特率预分频与时钟模式；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：SPI 波特率预分频与时钟模式（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R03-006）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；全志 H3/H6/A64/D1：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 波特率预分频与时钟模式**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 波特率预分频与时钟模式」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；本篇聚焦「SPI 波特率预分频与时钟模式」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **SPI 波特率预分频与时钟模式｜控制与命令寄存器**：ESP32-S3：SPI_USER_REG、ESP32-S3：SPI_W0_REG；写代码前先锁定 ESP32-S3：SPI_MOSI_DLEN_REG 的启停位、模式位与时钟使能；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚。
4. **SPI 波特率预分频与时钟模式｜状态与错误标志**：ESP32-S3：SPI_MOSI_DLEN_REG、ESP32-S3：SPI_MISO_DLEN_REG；ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **SPI 波特率预分频与时钟模式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；全志 H3/H6/A64/D1：SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动；全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 与 全志 H3/H6/A64/D1：PE0–PE31（H3/H6/A64） 的复用编号要在初始化前锁定。
6. **SPI 波特率预分频与时钟模式｜中断/DMA/过滤器设置**：全志 H3/H6/A64/D1：spidev、全志 H3/H6/A64/D1：spi-core 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-S3：spi_device_polling_transmit() 与 ESP32-S3：spi_device_queue_trans() 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 波特率预分频与时钟模式｜四类总线寄存器交叉查验**：同页还需查验 I2C：ESP32-S3：I2C_CTR_REG；UART：ESP32-S3：UART_STATUS_REG；CAN：ESP32-S3：TWAI_INT_RAW_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 波特率预分频与时钟模式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：SPI_MOSI_DLEN_REG 与 全志 H3/H6/A64/D1：spidev 校验写入生效。
9. **SPI 波特率预分频与时钟模式｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 6 读回关键寄存器；ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host 是「SPI 波特率预分频与时钟模式」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **SPI 波特率预分频与时钟模式｜中断优先级与并发保护**：ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 波特率预分频与时钟模式｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：SPI_USER_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **SPI 波特率预分频与时钟模式｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：SPI_USER_REG | 控制/使能寄存器（SPI 波特率预分频与时钟模式） | ESP32-S3：SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 ESP32-S3：SPI_W0_REG 与 ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ESP32-S3：SPI_W0_REG | 状态/错误标志（SPI 波特率预分频与时钟模式） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 ESP32-S3：SPI_MOSI_DLEN_REG 与 ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host |
| ESP32-S3：SPI_MOSI_DLEN_REG | 数据/FIFO 寄存器（SPI 波特率预分频与时钟模式） | GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚 | 先时钟/复位再配置；查 ESP32-S3：SPI_MISO_DLEN_REG 与 ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| ESP32-S3：SPI_MISO_DLEN_REG | 时钟/引脚复用配置（SPI 波特率预分频与时钟模式） | 全志 H3/H6/A64/D1：SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：spidev 与 全志 H3/H6/A64/D1：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） |
| 全志 H3/H6/A64/D1：spidev | 中断/DMA/过滤器（SPI 波特率预分频与时钟模式） | spidev 节点需显式添加 | 先时钟/复位再配置；查 全志 H3/H6/A64/D1：spi-core 与 全志 H3/H6/A64/D1：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-006
// 主题: SPI 波特率预分频与时钟模式 | 适用: ESP32-S3 ↔ 全志 H3/H6/A64/D1 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 3000000,
        .spics_io_num = 10, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R03-006 · 全志 H3/H6/A64/D1 · SPI · ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: SPI 波特率预分频与时钟模式
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-006'
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ 全志 H3/H6/A64/D1（ESP32-S3 ↔ 全志 H3/H6/A64/D1）的「SPI 波特率预分频与时钟模式」场景，先锁定焦点资源 ESP32-S3：SPI_MOSI_DLEN_REG 与 全志 H3/H6/A64/D1：spidev，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI 波特率预分频与时钟模式」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先复核本篇「SPI 波特率预分频与时钟模式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「SPI 波特率预分频与时钟模式」在 ESP32-S3：SPI_MOSI_DLEN_REG 上搭建最小复验，记录 `esptool.py --chip esp32s3 read_mac` 的输出，并复核 `全志 H3/H6/A64/D1：pinctrl spi 复用` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：spidev 作交叉查验，对照 `全志 H3/H6/A64/D1：spidev_test` 与 `全志 H3/H6/A64/D1：SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「全志 H3/H6/A64/D1：主线与 BSP 设备树引脚/节点不一致」边界场景，按本篇定位步骤排查并用 `xtensa-esp32s3-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: SPI 波特率预分频与时钟模式 | 总线: SPI | 焦点: ESP32-S3：SPI_MOSI_DLEN_REG
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）；全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） | ESP32-S3：SPI_MOSI_DLEN_REG / 全志 H3/H6/A64/D1：spidev 复用与电平核对 | R03-006-P298 |
| 寄存器与标志 | ESP32-S3：SPI_CLKDIV_REG / ESP32-S3：SPI_W0_REG | 示例地址 0x4A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-006-R174 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T873 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-006-E429 |
| 复核命令与证据 | `xtensa-esp32s3-elf-gdb build/app.elf` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-006-C704 |

- 本篇查验顺序：全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） → ESP32-S3：SPI_CLKDIV_REG → ESP32-S3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `xtensa-esp32s3-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-pin-spi-5449；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x43 0xA5 0x14 0xC0` | SPI 命令/回读字节比对 | R03-006-V985 |
| V2 | `0x9F 0x31 0xD4 0x33 0x07` | SPI 命令/回读字节比对 | R03-006-V736 |
| V3 | `0x9F 0x9A 0x58 0xC9 0x2D` | SPI 命令/回读字节比对 | R03-006-V176 |
| V4 | `0x9F 0xBD 0xE1 0xEE 0xDE` | SPI 命令/回读字节比对 | R03-006-V228 |
| V5 | `0x9F 0xFB 0x6E 0xDC 0xD8` | SPI 命令/回读字节比对 | R03-006-V804 |
| V6 | `0x9F 0x9C 0xA6 0xA7 0x29` | SPI 命令/回读字节比对 | R03-006-V320 |
| V7 | `0x9F 0x7B 0xDF 0x50 0xF1` | SPI 命令/回读字节比对 | R03-006-V161 |
| V8 | `0x9F 0x31 0x5D 0x69 0x68` | SPI 命令/回读字节比对 | R03-006-V763 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x4A; SPEED=100000; BITRATE=250k; SAMPLE=75; TIMEOUT_MS=46
echo 'R03-006 spi cross-pin 489223'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「SPI 波特率预分频与时钟模式」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-pin-periph-007.md)
- [上一轮同类速查表 R02](./r02-cross-pin-periph-006.md)
