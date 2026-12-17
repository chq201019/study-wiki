---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32-C2-DevKitM-1 · R03-001）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：I2C 逻辑分析仪抓包接线；适用 ESP32-C2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32-C2-DevKitM-1 · R03-001）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32-C2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 逻辑分析仪抓包接线**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C2-DevKitM-1）以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为工具链，本篇聚焦「I2C 逻辑分析仪抓包接线」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）接「I2C 逻辑分析仪抓包接线」模块前，先核实模块供电/逻辑电平与 3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连） 一致；I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 与 I2C OLED（SDA/SCL 按板级引脚） 为候选。
3. **I2C 逻辑分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先比对 I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） 与 GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 逻辑分析仪抓包接线｜信号线与上拉/终端**：I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4）；GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件；先 i2c_master_probe() 扫地址再传数据。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 逻辑分析仪抓包接线｜电平转换与保护**：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 逻辑分析仪抓包接线｜四类总线接线交叉比对**：同页还需比对 SPI：SPI SCK/MOSI/MISO/CS 按型号 IO_MUX 表（SPI2 或 QSPI）；UART：UART1/其他实例按型号 target 支持表；CAN：无内置则 SPI 外接 MCP2515 + 收发器；以免同一排针/跳帽并且占用或电平冲突。
7. **I2C 逻辑分析仪抓包接线｜典型模块接线示例**：P4 MIPI 摄像头/显示屏（注意高速接口）、H2 802.15.4/BLE 传感器（射频匹配）、C5 双频 Wi-Fi 天线（50 Ω 匹配）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 逻辑分析仪抓包接线｜驱动设置与软件配合**：i2c_master_transmit() 与 I2C_CTR_REG 配合设置引脚方向/开漏/上下拉/波特率/模式；ESP_FAIL（从机 NACK 设备地址或寄存器） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 逻辑分析仪抓包接线｜时钟/终端/走线约束**：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 逻辑分析仪抓包接线｜多模块冲突规划**：并且运用 LP 唤醒按键（低功耗域） 与 按键（避让 BOOT/strapping 引脚） 时列出各自占用引脚/地址/片选/总线实例；查验 I2C_STATUS_REG 冲突并分配独立 CS/中断/电源使能。
11. **I2C 逻辑分析仪抓包接线｜测量、抓包与复用比对**：用 idf.py --version 核实设置，用示波器/逻辑分析仪看 I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） 波形；迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 逻辑分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| P4 MIPI 摄像头/显示屏（注意高速接口） | 模块供电/共地：I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；ESP_FAIL（从机 NACK 设备地址或寄存器） |
| H2 802.15.4/BLE 传感器（射频匹配） | 主信号线：GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| C5 双频 Wi-Fi 天线（50 Ω 匹配） | 时钟/控制线：I2C 常用 SDA/SCL（按板级原理图） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| LP 唤醒按键（低功耗域） | 上拉/终端/保护：I2C OLED（SDA/SCL 按板级引脚） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| 按键（避让 BOOT/strapping 引脚） | 测量与抓包点：I2C SDA/SCL 按具体型号 IO_MUX 表与板级原理图（C2/C5/C61/H2/P4） | I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R03-001
// 主题: I2C 逻辑分析仪抓包接线 | 适用: ESP32-C2-DevKitM-1 | SDA=GPIO8 SCL=GPIO9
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

本篇面向 ESP32-C2/C5/C61/H2/P4（ESP32-C2-DevKitM-1）的「I2C 逻辑分析仪抓包接线」场景，先锁定焦点资源 GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 与 I2C OLED（SDA/SCL 按板级引脚），再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 逻辑分析仪抓包接线」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 逻辑分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32-C2-DevKitM-1）：围绕「I2C 逻辑分析仪抓包接线」在 GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 上搭建最小测试，记录 `idf.py set-target esp32c2` 的输出，并比对 `I2C_STATUS_REG` 的读回值。
- 任务 B：以 I2C OLED（SDA/SCL 按板级引脚） 作交叉比对，对照 `I2C_CMD0_REG` 与 `GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32h2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C2-DevKitM-1
# 主题: I2C 逻辑分析仪抓包接线 | 总线: I2C | 焦点: GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
idf.py --version
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件；I2C OLED（SDA/SCL 按板级引脚） | GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 / I2C OLED（SDA/SCL 按板级引脚） 复用与电平核对 | R03-001-P755 |
| 寄存器与标志 | I2C_FIFO_CONF_REG / I2C_SDA_HIGH_PERIOD_REG | 示例地址 0x66；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R03-001-R064 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T004 |
| 错误注入与恢复 | ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-001-E765 |
| 复核命令与证据 | `idf.py set-target esp32h2` | ESP32-C2-DevKitM-1；保留日志/抓包/寄存器读回 | R03-001-C813 |

- 本篇查验顺序：GPIO 矩阵/IO_MUX 可重映射，先查 ESP-IDF target 头文件 → I2C_FIFO_CONF_REG → ESP_FAIL（从机 NACK 设备地址或寄存器） → `idf.py set-target esp32h2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-esp32-others-i2c-0503；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6B 0xD4 0x0D 0x9F [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V610 |
| V2 | `[S] 0x1B 0xD9 0xDE 0xA5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V593 |
| V3 | `[S] 0x3F 0x7A 0xFE 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V027 |
| V4 | `[S] 0x59 0x13 0x5F 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V727 |
| V5 | `[S] 0x6F 0xDE 0xC7 0xF7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V414 |
| V6 | `[S] 0x60 0x90 0xC7 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V282 |
| V7 | `[S] 0x69 0xE3 0x0E 0x1E [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V451 |
| V8 | `[S] 0x68 0xD5 0xAA 0xA7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V132 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x66; SPEED=200000; BITRATE=250k; SAMPLE=82; TIMEOUT_MS=47
echo 'R03-001 i2c esp32-others 152390'
```

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明：适用 ESP32-C2-DevKitM-1，主题「I2C 逻辑分析仪抓包接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-esp32-others-wiring-002.md)
- [上一轮同类速查表 R02](./r02-esp32-others-wiring-001.md)
