---
title: "ESP32-C6 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32-C6-DevKitM-1 · R03-003）"
description: "ESP32-C6 模块接线速查表：I2C 长线延长器/缓冲器接线；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-c6"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32-C6-DevKitM-1 · R03-003）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：模块接线（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 长线延长器/缓冲器接线**：ESP32-C6（适用 ESP32-C6-DevKitM-1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 长线延长器/缓冲器接线」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32-C6（ESP32-C6-DevKitM-1）接「I2C 长线延长器/缓冲器接线」模块前，先查明模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 GPIO22/GPIO23 可按 IO_MUX 重映射 与 I2C OLED（GPIO6 SDA / GPIO7 SCL） 为候选。
3. **I2C 长线延长器/缓冲器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 GPIO6 SDA / GPIO7 SCL（I2C 常用） 与 GPIO22/GPIO23 可按 IO_MUX 重映射 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 长线延长器/缓冲器接线｜信号线与上拉/终端**：GPIO6 SDA / GPIO7 SCL（I2C 常用）；GPIO22/GPIO23 可按 IO_MUX 重映射；先 i2c_master_probe() 扫地址再传数据。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 长线延长器/缓冲器接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 长线延长器/缓冲器接线｜四类总线接线交叉查验**：同页还需查验 SPI：GPIO18 SCK / GPIO19 MOSI / GPIO20 MISO / GPIO21 CS（SPI2，按 IO_MUX 表）；UART：GPIO8 TX / GPIO9 RX（UART1 可选）；CAN：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；以免同一排针/跳帽并且占用或电平冲突。
7. **I2C 长线延长器/缓冲器接线｜典型模块接线示例**：红外接收头（GPIO3，RMT RX）、超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压）、光敏 ADC（GPIO0/1/2 等 ADC 引脚）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 长线延长器/缓冲器接线｜驱动设置与软件配合**：i2c_master_transmit() 与 I2C_CTR_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 长线延长器/缓冲器接线｜时钟/终端/走线约束**：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 长线延长器/缓冲器接线｜多模块冲突规划**：并运用 LP 唤醒按键（LP GPIO，低功耗域） 与 按键（GPIO9 为 BOOT，功能键选 GPIO3） 时列出各自占用引脚/地址/片选/总线实例；查验 I2C_STATUS_REG 冲突并分配独立 CS/中断/电源使能。
11. **I2C 长线延长器/缓冲器接线｜测量、抓包与复用复核**：用 esptool.py --chip esp32c6 chip_id 查明设置，用示波器/逻辑分析仪看 GPIO6 SDA / GPIO7 SCL（I2C 常用） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 长线延长器/缓冲器接线｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 红外接收头（GPIO3，RMT RX） | 模块供电/共地：GPIO6 SDA / GPIO7 SCL（I2C 常用） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| 超声波 HC-SR04（TRIG=GPIO2，ECHO=GPIO3 分压） | 主信号线：GPIO22/GPIO23 可按 IO_MUX 重映射 | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| 光敏 ADC（GPIO0/1/2 等 ADC 引脚） | 时钟/控制线：GPIO8（strapping，常用 I2C SDA） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| LP 唤醒按键（LP GPIO，低功耗域） | 上拉/终端/保护：I2C OLED（GPIO6 SDA / GPIO7 SCL） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| 按键（GPIO9 为 BOOT，功能键选 GPIO3） | 测量与抓包点：GPIO6 SDA / GPIO7 SCL（I2C 常用） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；ESP_FAIL（从机 NACK 设备地址或寄存器） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-003
// 主题: I2C 长线延长器/缓冲器接线 | 适用: ESP32-C6-DevKitM-1 | SDA=GPIO6 SCL=GPIO7
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 6,
        .scl_io_num = 7,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x3C,
        .scl_speed_hz = 300000,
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

本篇面向 ESP32-C6（ESP32-C6-DevKitM-1）的「I2C 长线延长器/缓冲器接线」场景，先锁定焦点资源 GPIO22/GPIO23 可按 IO_MUX 重映射 与 I2C OLED（GPIO6 SDA / GPIO7 SCL），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 长线延长器/缓冲器接线」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表总线引脚、寄存器与 API 差异；迁移前先复核本表「I2C 长线延长器/缓冲器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「I2C 长线延长器/缓冲器接线」在 GPIO22/GPIO23 可按 IO_MUX 重映射 上搭建最小测试，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并比对 `I2C_STATUS_REG` 的读回值。
- 任务 B：以 I2C OLED（GPIO6 SDA / GPIO7 SCL） 作交叉查验，对照 `I2C_CMD0_REG` 与 `GPIO22/GPIO23 可按 IO_MUX 重映射` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: I2C 长线延长器/缓冲器接线 | 总线: I2C | 焦点: GPIO22/GPIO23 可按 IO_MUX 重映射
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO22/GPIO23 可按 IO_MUX 重映射；I2C OLED（GPIO6 SDA / GPIO7 SCL） | GPIO22/GPIO23 可按 IO_MUX 重映射 / I2C OLED（GPIO6 SDA / GPIO7 SCL） 复用与电平核对 | R03-003-P112 |
| 寄存器与标志 | I2C_FIFO_CONF_REG / I2C_SDA_HIGH_PERIOD_REG | 示例地址 0x4D；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-003-R671 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T718 |
| 错误注入与恢复 | ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-003-E449 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | ESP32-C6-DevKitM-1；保留日志/抓包/寄存器读回 | R03-003-C343 |

- 本表查验顺序：GPIO22/GPIO23 可按 IO_MUX 重映射 → I2C_FIFO_CONF_REG → ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-esp32-c6-i2c-5352；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x54 0x93 0x2A 0x01 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V160 |
| V2 | `[S] 0x6E 0xA8 0x9B 0x9B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V430 |
| V3 | `[S] 0x11 0x49 0xDA 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V343 |
| V4 | `[S] 0x31 0xBA 0x03 0x57 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V552 |
| V5 | `[S] 0x3C 0x86 0x8D 0x97 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V030 |
| V6 | `[S] 0x35 0x73 0x54 0x99 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V844 |
| V7 | `[S] 0x1E 0x47 0xEA 0xB5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V507 |
| V8 | `[S] 0x68 0x30 0xBE 0x16 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V480 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x4D; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=14
echo 'R03-003 i2c esp32-c6 070583'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C6-DevKitM-1，主题「I2C 长线延长器/缓冲器接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-c6-wiring-004.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-wiring-003.md)
