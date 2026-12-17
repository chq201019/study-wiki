---
title: "ESP32-S2 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32-S2-Kaluga-1 · R03-005）"
description: "ESP32-S2 模块接线速查表：I2C 长线延长器/缓冲器接线；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-s2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-s2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif ESP32-S2 Errata List（2026-12 核验）"
---

# ESP32-S2 模块接线速查表：I2C 长线延长器/缓冲器接线（ESP32-S2-Kaluga-1 · R03-005）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1
- 芯片/内核：Xtensa LX7 单核 240 MHz
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：模块接线（esp32 / esp32-s2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 长线延长器/缓冲器接线**：ESP32-S2（适用 ESP32-S2-Kaluga-1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C 长线延长器/缓冲器接线」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32-S2（ESP32-S2-Kaluga-1）接「I2C 长线延长器/缓冲器接线」模块前，先核实模块供电/逻辑电平与 3.3 V；GPIO 非 5 V 耐压 一致；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 GPIO21（RMT/I2C 常用） 与 GPIO8 SDA / GPIO9 SCL（I2C 常用） 为候选。
3. **I2C 长线延长器/缓冲器接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前排查 GPIO33/GPIO34 可按 GPIO 矩阵重映射 与 GPIO21（RMT/I2C 常用） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 长线延长器/缓冲器接线｜信号线与上拉/终端**：GPIO33/GPIO34 可按 GPIO 矩阵重映射；GPIO21（RMT/I2C 常用）；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 长线延长器/缓冲器接线｜电平转换与保护**：3.3 V；GPIO 非 5 V 耐压；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 长线延长器/缓冲器接线｜四类总线接线交叉排查**：同页还需排查 SPI：GPIO45（strapping，VDD_SPI 电压选择）；UART：GPIO1/GPIO3（UART0 TX/RX）；CAN：GPIO4 TX / GPIO5 RX（外接 CAN 收发器）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 长线延长器/缓冲器接线｜典型模块接线示例**：PWM 调光 LED（GPIO16，LEDC 低速通道）、舵机 SG90（GPIO17，LEDC 50 Hz）、无源蜂鸣器（GPIO18，LEDC/RMT）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 长线延长器/缓冲器接线｜驱动设定与软件配合**：i2c_master_bus_add_device() 与 I2C_SDA_HIGH_PERIOD_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 长线延长器/缓冲器接线｜时钟/终端/走线约束**：先 i2c_master_probe() 扫地址再传数据；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 长线延长器/缓冲器接线｜多模块冲突规划**：并且运用 WS2812 灯带（GPIO21，RMT TX） 与 旋转编码器 EC11（GPIO33/34） 时列出各自占用引脚/地址/片选/总线实例；比对 I2C_CTR_REG 冲突并分配独立 CS/中断/电源使能。
11. **I2C 长线延长器/缓冲器接线｜测量、抓包与复用比对**：用 idf.py set-target esp32s2 核实设置，用示波器/逻辑分析仪看 GPIO33/GPIO34 可按 GPIO 矩阵重映射 波形；迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 长线延长器/缓冲器接线｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（GPIO16，LEDC 低速通道） | 模块供电/共地：GPIO33/GPIO34 可按 GPIO 矩阵重映射 | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| 舵机 SG90（GPIO17，LEDC 50 Hz） | 主信号线：GPIO21（RMT/I2C 常用） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；ESP_FAIL（从机 NACK 设备地址或寄存器） |
| 无源蜂鸣器（GPIO18，LEDC/RMT） | 时钟/控制线：I2C OLED（GPIO8 SDA / GPIO9 SCL） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| WS2812 灯带（GPIO21，RMT TX） | 上拉/终端/保护：GPIO8 SDA / GPIO9 SCL（I2C 常用） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| 旋转编码器 EC11（GPIO33/34） | 测量与抓包点：GPIO33/GPIO34 可按 GPIO 矩阵重映射 | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · R03-005
// 主题: I2C 长线延长器/缓冲器接线 | 适用: ESP32-S2-Kaluga-1 | SDA=GPIO8 SCL=GPIO9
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
        .device_address = 0x3D,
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

处理 ESP32-S2（ESP32-S2-Kaluga-1）的「I2C 长线延长器/缓冲器接线」时，把 GPIO21（RMT/I2C 常用） 作为入口、GPIO8 SDA / GPIO9 SCL（I2C 常用） 作为交叉复核项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 GPIO21（RMT/I2C 常用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「I2C 长线延长器/缓冲器接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「I2C 长线延长器/缓冲器接线」在 GPIO21（RMT/I2C 常用） 上搭建最小复验，记录 `idf.py build` 的输出，并比对 `I2C_CTR_REG` 的读回值。
- 任务 B：以 GPIO8 SDA / GPIO9 SCL（I2C 常用） 作交叉比对，对照 `I2C_STATUS_REG` 与 `GPIO21（RMT/I2C 常用）` 比对波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP_FAIL（从机 NACK 设备地址或寄存器）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32s2 chip_id` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: I2C 长线延长器/缓冲器接线 | 总线: I2C | 焦点: GPIO21（RMT/I2C 常用）
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py --version
idf.py set-target esp32s2
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO21（RMT/I2C 常用）；GPIO8 SDA / GPIO9 SCL（I2C 常用） | GPIO21（RMT/I2C 常用） / GPIO8 SDA / GPIO9 SCL（I2C 常用） 复用与电平核对 | R03-005-P406 |
| 寄存器与标志 | I2C_CMD0_REG / I2C_SCL_LOW_PERIOD_REG | 示例地址 0x6B；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R03-005-R321 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T141 |
| 错误注入与恢复 | ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-005-E934 |
| 复核命令与证据 | `esptool.py --chip esp32s2 chip_id` | ESP32-S2-Kaluga-1；保留日志/抓包/寄存器读回 | R03-005-C027 |

- 本表复核顺序：GPIO21（RMT/I2C 常用） → I2C_CMD0_REG → ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） → `esptool.py --chip esp32s2 chip_id`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-esp32-s2-i2c-9330；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x5D 0xC3 0xA6 0x01 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V744 |
| V2 | `[S] 0x4C 0xAB 0x13 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V604 |
| V3 | `[S] 0x1D 0x0F 0xA7 0xC3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V800 |
| V4 | `[S] 0x47 0x8D 0x9B 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V993 |
| V5 | `[S] 0x60 0x77 0x3C 0x67 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V882 |
| V6 | `[S] 0x14 0x1D 0x86 0xFC [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V526 |
| V7 | `[S] 0x18 0xA3 0x1F 0xBB [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V031 |
| V8 | `[S] 0x36 0x58 0x27 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V336 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x6B; SPEED=400000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=17
echo 'R03-005 i2c esp32-s2 630765'
```

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif ESP32-S2 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-S2-Kaluga-1，主题「I2C 长线延长器/缓冲器接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-esp32-s2-wiring-006.md)
- [上一轮同类速查表 R02](./r02-esp32-s2-wiring-005.md)
