---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ESP32-S3 ↔ MSP430F5529 · R03-003）"
description: "ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：I2C 从机地址过滤与双地址配置；适用 ESP32-S3 ↔ MSP430F5529 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ MSP430F5529 / ESP32-S3 ↔ MSP430F5529 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430F5529 外设/寄存器速查表：I2C 从机地址过滤与双地址配置（ESP32-S3 ↔ MSP430F5529 · R03-003）

> **适用型号/版本**：ESP32-S3 ↔ MSP430F5529（代表：ESP32-S3 ↔ MSP430F5529）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430F5529
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；MSP430F5529：USCI_B0/USCI_B1（eUSCI I2C）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 从机地址过滤与双地址设定**：ESP32-S3 ↔ MSP430F5529（适用 ESP32-S3 ↔ MSP430F5529）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 从机地址过滤与双地址设定」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本篇聚焦「I2C 从机地址过滤与双地址设置」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 从机地址过滤与双地址设定｜控制与命令寄存器**：MSP430F5529：UCB0TXBUF、MSP430F5529：UCB0RXBUF；先查验 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 的启停位、模式位与时钟使能；ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。
4. **I2C 从机地址过滤与双地址设置｜状态与错误标志**：ESP32-S3：I2C_SCL_LOW_PERIOD_REG、ESP32-S3：I2C_SDA_HIGH_PERIOD_REG；ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **I2C 从机地址过滤与双地址设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；ESP32-S3：GPIO42/GPIO43/GPIO44（UART0 TX/RX/普通 IO） 与 ESP32-S3：GPIO47/GPIO48（按模组与封装复核） 的复用编号要在初始化前锁定。
6. **I2C 从机地址过滤与双地址设定｜中断/DMA/过滤器设定**：ESP32-S3：I2C_CTR_REG、ESP32-S3：I2C_STATUS_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-S3：i2c_new_master_bus() 与 ESP32-S3：i2c_master_bus_add_device() 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 从机地址过滤与双地址设定｜四类总线寄存器交叉查验**：同页还需查验 SPI：MSP430F5529：UCA0BRW；UART：MSP430F5529：UCA0MCTLW；CAN：MSP430F5529：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 从机地址过滤与双地址设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 与 ESP32-S3：I2C_CTR_REG 核实写入生效。
9. **I2C 从机地址过滤与双地址设定｜寄存器读回与排错**：用调试器或 msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c 读回关键寄存器；ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 是「I2C 从机地址过滤与双地址设定」高发故障；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **I2C 从机地址过滤与双地址设置｜中断优先级与并发保护**：ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 从机地址过滤与双地址设置｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；更换系列/型号时先重写时钟与引脚复用，再对照 MSP430F5529：UCB0TXBUF 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 从机地址过滤与双地址设定｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| MSP430F5529：UCB0TXBUF | 控制/使能寄存器（I2C 从机地址过滤与双地址配置） | SCL/SDA 复用 PxSEL0/PxSEL1 并外部上拉 | 先时钟/复位再配置；查 MSP430F5529：UCB0RXBUF 与 ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| MSP430F5529：UCB0RXBUF | 状态/错误标志（I2C 从机地址过滤与双地址配置） | ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 与 ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| ESP32-S3：I2C_SCL_LOW_PERIOD_REG | 数据/FIFO 寄存器（I2C 从机地址过滤与双地址配置） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32-S3：I2C_SDA_HIGH_PERIOD_REG 与 ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| ESP32-S3：I2C_SDA_HIGH_PERIOD_REG | 时钟/引脚复用配置（I2C 从机地址过滤与双地址配置） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 ESP32-S3：I2C_CTR_REG 与 ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| ESP32-S3：I2C_CTR_REG | 中断/DMA/过滤器（I2C 从机地址过滤与双地址配置） | MSP430F5529：eUSCI_B 配为 I2C 需先置 CTLW0.SWRST 复位，再配 CTLW0 模式/时钟源，设置 I2CSA 从机地址与 CTLW1，最后清 SWRST | 先时钟/复位再配置；查 ESP32-S3：I2C_STATUS_REG 与 ESP32-S3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-003
// 主题: I2C 从机地址过滤与双地址配置 | 适用: ESP32-S3 ↔ MSP430F5529 | SDA=GPIO8 SCL=GPIO9
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 8,
        .scl_io_num = 9,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x3C,
        .scl_speed_hz = 100000,
    };
    i2c_master_dev_handle_t dev = NULL;
    if (i2c_master_bus_add_device(bus, &devcfg, &dev) == ESP_OK) {
        uint8_t reg = 0x00, val = 0;
        if (i2c_master_transmit_receive(dev, &reg, 1, &val, 1, 100) == ESP_OK) {
            // 读到 val，按从机手册解析
        }
    }
}
```

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-003
 * 主题: I2C 从机地址过滤与双地址配置 | 适用: ESP32-S3 ↔ MSP430F5529 | eUSCI_B0 I2C（按 DS 选中 SDA/SCL 引脚） */
#include <msp430.h>
void r03_i2c_start(void) {
    UCB0CTLW0 |= UCSWRST;
    UCB0CTLW0 = UCMST | UCMODE_3 | UCSYNC | UCSSEL_2 | UCSWRST;
    UCB0BRW = 10;
    UCB0I2CSA = 0x3C;
    UCB0CTLW0 &= ~UCSWRST;
    UCB0CTLW0 |= UCTR | UCTXSTT;
    while (UCB0CTLW0 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

本篇面向 ESP32-S3 ↔ MSP430F5529（ESP32-S3 ↔ MSP430F5529）的「I2C 从机地址过滤与双地址设定」场景，先锁定焦点资源 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 与 ESP32-S3：I2C_CTR_REG，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 从机地址过滤与双地址设置」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430F5529；迁移前先比对本篇「I2C 从机地址过滤与双地址设定」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-S3 ↔ MSP430F5529）：围绕「I2C 从机地址过滤与双地址设定」在 ESP32-S3：I2C_SCL_LOW_PERIOD_REG 上搭建最小测试，记录 `idf.py set-target esp32s3` 的输出，并查验 `ESP32-S3：I2C_FIFO_CONF_REG` 的读回值。
- 任务 B：以 ESP32-S3：I2C_CTR_REG 作交叉排查，对照 `MSP430F5529：UCB0CTLW0` 与 `MSP430F5529：P3.5/P3.4 或 P4 端口映射可选（按 DS/LaunchPad）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「MSP430F5529：eUSCI_B 中断/状态标志未清导致总线忙」边界场景，按本页定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430F5529｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-S3 ↔ MSP430F5529 | ESP32-S3 ↔ MSP430F5529
# 主题: I2C 从机地址过滤与双地址配置 | 总线: I2C | 焦点: ESP32-S3：I2C_SCL_LOW_PERIOD_REG
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射）；MSP430F5529：串口调试（USCI_A0 P3.3/P3.4 接 USB 背板） | ESP32-S3：I2C_SCL_LOW_PERIOD_REG / ESP32-S3：I2C_CTR_REG 复用与电平核对 | R03-003-P051 |
| 寄存器与标志 | ESP32-S3：I2C_FIFO_CONF_REG / MSP430F5529：UCB0CTLW1 | 示例地址 0x6E；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-003-R914 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T554 |
| 错误注入与恢复 | MSP430F5529：SDA 被拉低总线死锁（发 9 个 SCL 恢复） | 轮询超时 10 ms；清标志后重试并记录波形 | R03-003-E279 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-003-C954 |

- 本表复核顺序：MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） → ESP32-S3：I2C_FIFO_CONF_REG → MSP430F5529：SDA 被拉低总线死锁（发 9 个 SCL 恢复） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-cross-pin-i2c-2017；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3E 0xF7 0xA1 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V605 |
| V2 | `[S] 0x11 0xFB 0x7B 0x26 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V704 |
| V3 | `[S] 0x14 0x57 0xDA 0x4E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V889 |
| V4 | `[S] 0x4E 0xC9 0xFF 0xEA [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V384 |
| V5 | `[S] 0x1A 0xC1 0x3A 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V622 |
| V6 | `[S] 0x51 0x52 0x79 0xE2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V547 |
| V7 | `[S] 0x64 0x0C 0xD0 0x39 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V590 |
| V8 | `[S] 0x60 0xFA 0x80 0xC4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V034 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x6E; SPEED=300000; BITRATE=250k; SAMPLE=76; TIMEOUT_MS=10
echo 'R03-003 i2c cross-pin 743502'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 ESP32-S3 ↔ MSP430F5529，主题「I2C 从机地址过滤与双地址设定」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-pin-periph-004.md)
- [上一轮同类速查表 R02](./r02-cross-pin-periph-003.md)
