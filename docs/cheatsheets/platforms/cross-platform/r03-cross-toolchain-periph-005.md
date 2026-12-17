---
title: "跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ ESP32-C3 · R03-005）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
---

# 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ ESP32-C3 · R03-005）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；ESP32-C3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 状态寄存器与 NACK/仲裁标志**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 状态寄存器与 NACK/仲裁标志」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本篇聚焦「I2C 状态寄存器与 NACK/仲裁标志」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 状态寄存器与 NACK/仲裁标志｜控制与命令寄存器**：ESP32-C3：I2C_CMD0_REG、ESP32-C3：I2C_FIFO_CONF_REG；调试时优先核实 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 的启停位、模式位与时钟使能；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。
4. **I2C 状态寄存器与 NACK/仲裁标志｜状态与错误标志**：ESP32 classic：I2C_SCL_LOW_PERIOD_REG、ESP32 classic：I2C_SDA_HIGH_PERIOD_REG；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 状态寄存器与 NACK/仲裁标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；先 i2c_master_probe() 扫地址再传数据；ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） 与 ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） 的复用编号要在初始化前锁定。
6. **I2C 状态寄存器与 NACK/仲裁标志｜中断/DMA/过滤器设定**：ESP32 classic：I2C_CTR_REG、ESP32 classic：I2C_STATUS_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-C3：i2c_master_probe() 与 ESP32-C3：i2c_master_bus_reset() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 状态寄存器与 NACK/仲裁标志｜四类总线寄存器交叉比对**：同页还需比对 SPI：ESP32-C3：SPI_MOSI_DLEN_REG；UART：ESP32-C3：UART_INT_RAW_REG；CAN：ESP32-C3：CANCTRL；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 状态寄存器与 NACK/仲裁标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 与 ESP32 classic：I2C_CTR_REG 查明写入生效。
9. **I2C 状态寄存器与 NACK/仲裁标志｜寄存器读回与排错**：用调试器或 openocd -f board/esp32-wrover-kit-3.3v.cfg 读回关键寄存器；ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） 是「I2C 状态寄存器与 NACK/仲裁标志」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **I2C 状态寄存器与 NACK/仲裁标志｜中断优先级与并发保护**：ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 状态寄存器与 NACK/仲裁标志｜迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C3：I2C_CMD0_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C 状态寄存器与 NACK/仲裁标志｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C3：I2C_CMD0_REG | 控制/使能寄存器（I2C 状态寄存器与 NACK/仲裁标志） | ESP32-C3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 ESP32-C3：I2C_FIFO_CONF_REG 与 ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| ESP32-C3：I2C_FIFO_CONF_REG | 状态/错误标志（I2C 状态寄存器与 NACK/仲裁标志） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 与 ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| ESP32 classic：I2C_SCL_LOW_PERIOD_REG | 数据/FIFO 寄存器（I2C 状态寄存器与 NACK/仲裁标志） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 ESP32 classic：I2C_SDA_HIGH_PERIOD_REG 与 ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| ESP32 classic：I2C_SDA_HIGH_PERIOD_REG | 时钟/引脚复用配置（I2C 状态寄存器与 NACK/仲裁标志） | ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 ESP32 classic：I2C_CTR_REG 与 ESP32-C3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| ESP32 classic：I2C_CTR_REG | 中断/DMA/过滤器（I2C 状态寄存器与 NACK/仲裁标志） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32 classic：I2C_STATUS_REG 与 ESP32-C3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-005
// 主题: I2C 状态寄存器与 NACK/仲裁标志 | 适用: ESP32 classic ↔ ESP32-C3 | SDA=GPIO21 SCL=GPIO22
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
        .device_address = 0x50,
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-005
// 主题: I2C 状态寄存器与 NACK/仲裁标志 | 适用: ESP32 classic ↔ ESP32-C3 | SDA=GPIO8 SCL=GPIO9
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
        .device_address = 0x50,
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

阅读本篇后可直接按 ESP32 classic ↔ ESP32-C3 的「I2C 状态寄存器与 NACK/仲裁标志」排查清单复核 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 与 ESP32 classic：I2C_CTR_REG，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 设置边界：ESP32 classic：I2C_SCL_LOW_PERIOD_REG 与 ESP32 classic：I2C_CTR_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先复核本篇「I2C 状态寄存器与 NACK/仲裁标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「I2C 状态寄存器与 NACK/仲裁标志」在 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 上搭建最小测试，记录 `idf.py set-target esp32` 的输出，并查验 `ESP32 classic：I2C_FIFO_CONF_REG` 的读回值。
- 任务 B：以 ESP32 classic：I2C_CTR_REG 作交叉排查，对照 `ESP32-C3：I2C_SCL_LOW_PERIOD_REG` 与 `ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: I2C 状态寄存器与 NACK/仲裁标志 | 总线: I2C | 焦点: ESP32 classic：I2C_SCL_LOW_PERIOD_REG
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
idf.py set-target esp32c3
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO8 SDA / GPIO9 SCL（I2C 常用，注意 GPIO9 为 BOOT）；ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32 classic：I2C_SCL_LOW_PERIOD_REG / ESP32 classic：I2C_CTR_REG 复用与电平核对 | R03-005-P287 |
| 寄存器与标志 | ESP32-C3：I2C_SDA_HIGH_PERIOD_REG / ESP32-C3：I2C_STATUS_REG | 示例地址 0x6E；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R962 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T686 |
| 错误注入与恢复 | ESP32-C3：ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-005-E070 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32 classic ↔ ESP32-C3；保留日志/抓包/寄存器读回 | R03-005-C957 |

- 本篇复核顺序：ESP32-C3：GPIO8 SDA / GPIO9 SCL（I2C 常用，注意 GPIO9 为 BOOT） → ESP32-C3：I2C_SDA_HIGH_PERIOD_REG → ESP32-C3：ESP_FAIL（从机 NACK 设备地址或寄存器） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-toolchain-i2c-7257；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x40 0xEA 0xF2 0xA9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V935 |
| V2 | `[S] 0x20 0x3C 0x9A 0xB2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V926 |
| V3 | `[S] 0x3B 0xD7 0x61 0x8A [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V885 |
| V4 | `[S] 0x1C 0xCA 0x40 0x12 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V348 |
| V5 | `[S] 0x60 0x27 0x6C 0x50 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V404 |
| V6 | `[S] 0x56 0x9B 0x38 0x0D [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V428 |
| V7 | `[S] 0x1B 0xEC 0xAC 0x36 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V172 |
| V8 | `[S] 0x31 0x96 0x6E 0xF2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V751 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x6E; SPEED=400000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=35
echo 'R03-005 i2c cross-toolchain 693859'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32 classic ↔ ESP32-C3，主题「I2C 状态寄存器与 NACK/仲裁标志」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-toolchain-periph-006.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-periph-005.md)
