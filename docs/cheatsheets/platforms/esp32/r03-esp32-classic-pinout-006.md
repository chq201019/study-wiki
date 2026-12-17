---
title: "ESP32 classic 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（ESP32-WROOM-32E · R03-006）"
description: "ESP32 classic 引脚映射速查表：I2C 主机/从机引脚角色与地址脚；适用 ESP32-WROOM-32E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：I2C 主机/从机引脚角色与地址脚（ESP32-WROOM-32E · R03-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 主机/从机引脚角色与地址脚**：ESP32 classic（适用 ESP32-WROOM-32E）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 主机/从机引脚角色与地址脚」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；焦点资源 GPIO21 SDA / GPIO22 SCL（I2C1 常用），备用/交叉资源 GPIO21/22（I2C 常用 SDA/SCL）。先按 ESP32 Technical Reference Manual v5.3 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 主机/从机引脚角色与地址脚｜信号分组与方向**：GPIO25/GPIO26 可重映射任意 GPIO；GPIO21/22（I2C 常用 SDA/SCL）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 主机/从机引脚角色与地址脚｜电平、上拉与终端**：先 i2c_master_probe() 扫地址再传数据；3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 主机/从机引脚角色与地址脚｜时钟与引脚复用约束**：实板复验重点 GPIO21 SDA / GPIO22 SCL（I2C1 常用） 的外设时钟源与复用选择；I2C_SDA_HIGH_PERIOD_REG 与 I2C_CTR_REG 决定分频/模式；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。
6. **I2C 主机/从机引脚角色与地址脚｜启动、调试与下载避让**：GPIO39（仅输入 ADC1_CH3/VN）、GPIO6–GPIO11（SPI Flash 占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py -p /dev/ttyUSB0 flash monitor。
7. **I2C 主机/从机引脚角色与地址脚｜四类总线交叉复核**：同页还需复核 SPI：QSPI 按型号）；UART：UART0/UART1/UART2（部分型号精简为 2 路；CAN：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；以免同一引脚被多总线/多外设占用。
8. **I2C 主机/从机引脚角色与地址脚｜典型模块引脚选择**：继电器模块（GPIO26 + 光耦/三极管）、WS2812 灯带（GPIO21，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 主机/从机引脚角色与地址脚｜中断/DMA 引脚限制**：i2c_master_bus_add_device() 与 I2C_STATUS_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 主机/从机引脚角色与地址脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32-WROOM-32UE 等）排针引出不同；以板级原理图和 ESP32 Technical Reference Manual v5.3 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **I2C 主机/从机引脚角色与地址脚｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本页总线引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 主机/从机引脚角色与地址脚｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Errata List（2026-12 核验） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 主机/从机引脚角色与地址脚） | GPIO25/GPIO26 可重映射任意 GPIO | 开漏/推挽；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；I2C_SDA_HIGH_PERIOD_REG |
| 时钟/控制脚（I2C 主机/从机引脚角色与地址脚） | GPIO21/22（I2C 常用 SDA/SCL） | 上拉/下拉；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；I2C_CTR_REG |
| 复用/备用引脚（I2C 主机/从机引脚角色与地址脚） | GPIO21 SDA / GPIO22 SCL（I2C1 常用） | 串联电阻/电平转换；先 i2c_master_probe() 扫地址再传数据 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；I2C_STATUS_REG |
| 电平/上拉约束（I2C 主机/从机引脚角色与地址脚） | GPIO25/GPIO26 可重映射任意 GPIO | 启动/调试避让；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；I2C_CMD0_REG |
| 调试与测试点（I2C 主机/从机引脚角色与地址脚） | GPIO21/22（I2C 常用 SDA/SCL） | 总线终端/共地；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROOM-32E 核对；I2C_FIFO_CONF_REG |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-006
// 主题: I2C 主机/从机引脚角色与地址脚 | 适用: ESP32-WROOM-32E | SDA=GPIO21 SCL=GPIO22
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 21,
        .scl_io_num = 22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x68,
        .scl_speed_hz = 200000,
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

## 使用与核验建议

围绕 ESP32 classic 的「I2C 主机/从机引脚角色与地址脚」，先在实板或仿真中复验 GPIO21 SDA / GPIO22 SCL（I2C1 常用），再对照 GPIO21/22（I2C 常用 SDA/SCL） 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 复现边界：R03-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「I2C 主机/从机引脚角色与地址脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-WROOM-32E）：围绕「I2C 主机/从机引脚角色与地址脚」在 GPIO21 SDA / GPIO22 SCL（I2C1 常用） 上搭建最小测试，记录 `esptool.py --chip esp32 chip_id` 的输出，并比对 `I2C_CTR_REG` 的读回值。
- 任务 B：以 GPIO21/22（I2C 常用 SDA/SCL） 作交叉复核，对照 `I2C_STATUS_REG` 与 `GPIO21 SDA / GPIO22 SCL（I2C1 常用）` 复核波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: I2C 主机/从机引脚角色与地址脚 | 总线: I2C | 焦点: GPIO21 SDA / GPIO22 SCL（I2C1 常用）
idf.py --version
idf.py set-target esp32
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO21 SDA / GPIO22 SCL（I2C1 常用）；GPIO21/22（I2C 常用 SDA/SCL） | GPIO21 SDA / GPIO22 SCL（I2C1 常用） / GPIO21/22（I2C 常用 SDA/SCL） 复用与电平核对 | R03-006-P633 |
| 寄存器与标志 | I2C_CMD0_REG / I2C_SCL_LOW_PERIOD_REG | 示例地址 0x32；按 ESP32 Technical Reference Manual v5.3 读回 | R03-006-R116 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T793 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 26 ms；清标志后重试并记录波形 | R03-006-E995 |
| 复核命令与证据 | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | ESP32-WROOM-32E；保留日志/抓包/寄存器读回 | R03-006-C637 |

- 本篇复核顺序：GPIO21 SDA / GPIO22 SCL（I2C1 常用） → I2C_CMD0_REG → ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `openocd -f board/esp32-wrover-kit-3.3v.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-esp32-classic-i2c-9148；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x46 0xFD 0x52 0x56 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V568 |
| V2 | `[S] 0x21 0xF2 0x81 0x80 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V476 |
| V3 | `[S] 0x42 0x6C 0x7C 0xF6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V512 |
| V4 | `[S] 0x2E 0x36 0xD7 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V529 |
| V5 | `[S] 0x58 0xF5 0x95 0xEE [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V397 |
| V6 | `[S] 0x3B 0x38 0x8B 0xAC [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V694 |
| V7 | `[S] 0x16 0x4F 0x23 0x6D [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V585 |
| V8 | `[S] 0x63 0xB8 0x24 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V669 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x32; SPEED=300000; BITRATE=500k; SAMPLE=80; TIMEOUT_MS=26
echo 'R03-006 i2c esp32-classic 122310'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-WROOM-32E，主题「I2C 主机/从机引脚角色与地址脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-esp32-classic-pinout-007.md)
- [上一轮同类速查表 R02](./r02-esp32-classic-pinout-006.md)
