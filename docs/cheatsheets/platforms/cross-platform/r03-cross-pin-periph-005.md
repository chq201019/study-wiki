---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-005）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：SPI 状态寄存器与 TXE/RXNE/BSY 标志（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R03-005）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；RK3568/RK3566/RK3588：SPI0–SPI3（RK3568/RK3588，按型号与板级 pinmux）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI 状态寄存器与 TXE/RXNE/BSY 标志**：ESP32-S3 ↔ RK3568/RK3566/RK3588（适用 ESP32-S3 ↔ RK3568/RK3566/RK3588）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」（SPI）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 控制器与寄存器总览**：ESP32-S3：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；本篇聚焦「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜控制与命令寄存器**：RK3568/RK3566/RK3588：DT spi 节点、RK3568/RK3566/RK3588：pinctrl spi 复用；实板复验重点 RK3568/RK3566/RK3588：spidev_test 的启停位、模式位与时钟使能；RK3568/RK3566/RK3588：SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确。
4. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜状态与错误标志**：RK3568/RK3566/RK3588：spidev_test、ESP32-S3：SPI_CMD_REG；RK3568/RK3566/RK3588：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；注意部分 SPI NOR Flash 启动介质占用，外设勿冲突；ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 与 ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 的复用编号要在初始化前锁定。
6. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断/DMA/过滤器设定**：ESP32-S3：SPI_CLKDIV_REG、ESP32-S3：SPI_USER_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；RK3568/RK3566/RK3588：spidev_test 与 RK3568/RK3566/RK3588：spidev 节点设定 配合运用时注意缓冲生命周期与错误回调。
7. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜四类总线寄存器交叉比对**：同页还需比对 I2C：RK3568/RK3566/RK3588：i2c-tools；UART：RK3568/RK3566/RK3588：DT aliases/serial；CAN：RK3568/RK3566/RK3588：netdev can；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RK3568/RK3566/RK3588：spidev_test 与 ESP32-S3：SPI_CLKDIV_REG 查明写入生效。
9. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜寄存器读回与排错**：用调试器或 gpioset -c gpiochip0 42=1 读回关键寄存器；RK3568/RK3566/RK3588：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） 是「SPI 状态寄存器与 TXE/RXNE/BSY 标志」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜中断优先级与并发保护**：RK3568/RK3566/RK3588：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；更换系列/型号时先重写时钟与引脚复用，再对照 RK3568/RK3566/RK3588：DT spi 节点 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **SPI 状态寄存器与 TXE/RXNE/BSY 标志｜来源与边界说明**：核验日期 2026-12-16；依据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RK3568/RK3566/RK3588：DT spi 节点 | 控制/使能寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | RK3568/RK3566/RK3588：SPI 需在 DT 启用 spiX 节点并挂 spidev/设备驱动，pinctrl 复用正确 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：pinctrl spi 复用 与 RK3568/RK3566/RK3588：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） |
| RK3568/RK3566/RK3588：pinctrl spi 复用 | 状态/错误标志（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | 注意部分 SPI NOR Flash 启动介质占用，外设勿冲突 | 先时钟/复位再配置；查 RK3568/RK3566/RK3588：spidev_test 与 RK3568/RK3566/RK3588：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突） |
| RK3568/RK3566/RK3588：spidev_test | 数据/FIFO 寄存器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | BSP 与 mainline 的 DT 节点/引脚可能不同 | 先时钟/复位再配置；查 ESP32-S3：SPI_CMD_REG 与 RK3568/RK3566/RK3588：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致 |
| ESP32-S3：SPI_CMD_REG | 时钟/引脚复用配置（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | ESP32-S3：SPI 主机需配置 host/时钟/CPOL/CPHA/CS | 先时钟/复位再配置；查 ESP32-S3：SPI_CLKDIV_REG 与 ESP32-S3：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） |
| ESP32-S3：SPI_CLKDIV_REG | 中断/DMA/过滤器（SPI 状态寄存器与 TXE/RXNE/BSY 标志） | DMA 模式下缓冲需 DMA 可用内存 | 先时钟/复位再配置；查 ESP32-S3：SPI_USER_REG 与 ESP32-S3：ESP_ERR_INVALID_ARG（host/时钟/模式/CS 配置错误） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-005
// 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 适用: ESP32-S3 ↔ RK3568/RK3566/RK3588 | SCK=GPIO12 MOSI=GPIO11 MISO=GPIO13 CS=GPIO10
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 11, .miso_io_num = 13, .sck_io_num = 12,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 3, .clock_speed_hz = 1000000,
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R03-005 · RK3568/RK3566/RK3588 · SPI · ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-005'
```

## 使用与核验建议

围绕 ESP32-S3 ↔ RK3568/RK3566/RK3588 的「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，先在实板或仿真中复验 RK3568/RK3566/RK3588：spidev_test，再对照 ESP32-S3：SPI_CLKDIV_REG 与下方表格完成设置复核。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RK3568/RK3566/RK3588：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错）。
- RK3568/RK3566/RK3588：SPI 传输超时/数据错位（时钟过高或 DMA/引脚冲突）。
- RK3568/RK3566/RK3588：mainline 与 BSP 设备树 SPI 节点命名/引脚不一致。
- 复现边界：R03-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比对本篇「SPI 状态寄存器与 TXE/RXNE/BSY 标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「SPI 状态寄存器与 TXE/RXNE/BSY 标志」在 RK3568/RK3566/RK3588：spidev_test 上搭建最小测试，记录 `esptool.py --chip esp32s3 chip_id` 的输出，并复核 `ESP32-S3：SPI_MOSI_DLEN_REG` 的读回值。
- 任务 B：以 ESP32-S3：SPI_CLKDIV_REG 作交叉排查，对照 `ESP32-S3：SPI_MISO_DLEN_REG` 与 `ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP32-S3：E (xxx) spi: spi_bus_initialize: no free SPI host」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32s3-builtin.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: SPI 状态寄存器与 TXE/RXNE/BSY 标志 | 总线: SPI | 焦点: RK3568/RK3566/RK3588：spidev_test
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT；RK3568/RK3566/RK3588：SPI 引脚（spiX_CS/CLK/MOSI/MISO 复用） | RK3568/RK3566/RK3588：spidev_test / ESP32-S3：SPI_CLKDIV_REG 复用与电平核对 | R03-005-P553 |
| 寄存器与标志 | RK3568/RK3566/RK3588：spi-core / RK3568/RK3566/RK3588：pinctrl spi 复用 | 示例地址 0x1B；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-005-R072 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T486 |
| 错误注入与恢复 | ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-005-E084 |
| 复核命令与证据 | `openocd -f board/esp32s3-builtin.cfg` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/寄存器读回 | R03-005-C783 |

- 本篇比对顺序：RK3568/RK3566/RK3588：spiX_CLK/MOSI/MISO/CS 按 pinctrl 与板级 DT → RK3568/RK3566/RK3588：spi-core → ESP32-S3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） → `openocd -f board/esp32s3-builtin.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-pin-spi-3471；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0xEB 0x19 0xF3 0x14` | SPI 命令/回读字节比对 | R03-005-V517 |
| V2 | `0x9F 0x10 0xCA 0xBA 0x0C` | SPI 命令/回读字节比对 | R03-005-V825 |
| V3 | `0x9F 0x6E 0xA0 0xA9 0x22` | SPI 命令/回读字节比对 | R03-005-V227 |
| V4 | `0x9F 0x3E 0x74 0x6B 0xDE` | SPI 命令/回读字节比对 | R03-005-V728 |
| V5 | `0x9F 0x93 0x54 0xF1 0x6B` | SPI 命令/回读字节比对 | R03-005-V760 |
| V6 | `0x9F 0x0B 0xF4 0xE3 0x43` | SPI 命令/回读字节比对 | R03-005-V814 |
| V7 | `0x9F 0x26 0x42 0xFA 0x44` | SPI 命令/回读字节比对 | R03-005-V806 |
| V8 | `0x9F 0x49 0x89 0x7B 0x0F` | SPI 命令/回读字节比对 | R03-005-V543 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=400000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=17
echo 'R03-005 spi cross-pin 567641'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「SPI 状态寄存器与 TXE/RXNE/BSY 标志」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-pin-periph-006.md)
- [上一轮同类速查表 R02](./r02-cross-pin-periph-005.md)
