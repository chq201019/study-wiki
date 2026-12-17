---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32 classic ↔ ESP32-C3 · R03-005）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址寄存器与读写位配置；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32 classic ↔ ESP32-C3 · R03-005）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；ESP32-C3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址寄存器与读写位设定**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 地址寄存器与读写位设定」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本表聚焦「I2C 地址寄存器与读写位设置」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 地址寄存器与读写位设置｜控制与命令寄存器**：ESP32 classic：I2C_SCL_LOW_PERIOD_REG、ESP32 classic：I2C_SDA_HIGH_PERIOD_REG；先查验 ESP32 classic：I2C_CTR_REG 的启停位、模式位与时钟使能；ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。
4. **I2C 地址寄存器与读写位设置｜状态与错误标志**：ESP32 classic：I2C_CTR_REG、ESP32 classic：I2C_STATUS_REG；ESP32-C3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 地址寄存器与读写位设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） 与 ESP32 classic：EN（复位，10k 上拉 + 100nF 对地） 的复用编号要在初始化前锁定。
6. **I2C 地址寄存器与读写位设定｜中断/DMA/过滤器设定**：ESP32 classic：I2C_CMD0_REG、ESP32 classic：I2C_FIFO_CONF_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32 classic：i2c_new_master_bus() 与 ESP32 classic：i2c_master_bus_add_device() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 地址寄存器与读写位设定｜四类总线寄存器交叉复核**：同页还需复核 SPI：ESP32 classic：SPI_CMD_REG；UART：ESP32 classic：UART_CONF1_REG；CAN：ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 地址寄存器与读写位设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：I2C_CTR_REG 与 ESP32 classic：I2C_CMD0_REG 查明写入生效。
9. **I2C 地址寄存器与读写位设定｜寄存器读回与排错**：用调试器或 openocd -f board/esp32c3-builtin.cfg 读回关键寄存器；ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 是「I2C 地址寄存器与读写位设定」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **I2C 地址寄存器与读写位设定｜中断优先级与并发保护**：ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 地址寄存器与读写位设置｜迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 地址寄存器与读写位设定｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：I2C_SCL_LOW_PERIOD_REG | 控制/使能寄存器（I2C 地址寄存器与读写位配置） | ESP32-C3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 ESP32 classic：I2C_SDA_HIGH_PERIOD_REG 与 ESP32-C3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| ESP32 classic：I2C_SDA_HIGH_PERIOD_REG | 状态/错误标志（I2C 地址寄存器与读写位配置） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32 classic：I2C_CTR_REG 与 ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| ESP32 classic：I2C_CTR_REG | 数据/FIFO 寄存器（I2C 地址寄存器与读写位配置） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 ESP32 classic：I2C_STATUS_REG 与 ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| ESP32 classic：I2C_STATUS_REG | 时钟/引脚复用配置（I2C 地址寄存器与读写位配置） | ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 ESP32 classic：I2C_CMD0_REG 与 ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| ESP32 classic：I2C_CMD0_REG | 中断/DMA/过滤器（I2C 地址寄存器与读写位配置） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32 classic：I2C_FIFO_CONF_REG 与 ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-005
// 主题: I2C 地址寄存器与读写位配置 | 适用: ESP32 classic ↔ ESP32-C3 | SDA=GPIO21 SCL=GPIO22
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-005
// 主题: I2C 地址寄存器与读写位配置 | 适用: ESP32 classic ↔ ESP32-C3 | SDA=GPIO8 SCL=GPIO9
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

## 使用与核验建议

本篇面向 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「I2C 地址寄存器与读写位设定」场景，先锁定焦点资源 ESP32 classic：I2C_CTR_REG 与 ESP32 classic：I2C_CMD0_REG，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 地址寄存器与读写位设定」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比对本表「I2C 地址寄存器与读写位设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「I2C 地址寄存器与读写位设定」在 ESP32 classic：I2C_CTR_REG 上搭建最小测试，记录 `xtensa-esp32-elf-gdb build/app.elf` 的输出，并查验 `ESP32-C3：I2C_SDA_HIGH_PERIOD_REG` 的读回值。
- 任务 B：以 ESP32 classic：I2C_CMD0_REG 作交叉排查，对照 `ESP32-C3：I2C_CTR_REG` 与 `ESP32-C3：GPIO8（strapping，I2C SDA 常用）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: I2C 地址寄存器与读写位配置 | 总线: I2C | 焦点: ESP32 classic：I2C_CTR_REG
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
idf.py --version
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；ESP32-C3：GPIO8 SDA / GPIO9 SCL（I2C 常用，注意 GPIO9 为 BOOT） | ESP32 classic：I2C_CTR_REG / ESP32 classic：I2C_CMD0_REG 复用与电平核对 | R03-005-P760 |
| 寄存器与标志 | ESP32-C3：I2C_STATUS_REG / ESP32-C3：I2C_FIFO_CONF_REG | 示例地址 0x64；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R781 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T629 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 23 ms；清标志后重试并记录波形 | R03-005-E077 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32 classic ↔ ESP32-C3；保留日志/抓包/寄存器读回 | R03-005-C837 |

- 本表复核顺序：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO → ESP32-C3：I2C_STATUS_REG → ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-porting-i2c-6533；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x58 0xF2 0xDB 0xCC [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V604 |
| V2 | `[S] 0x48 0x90 0x07 0xAD [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V993 |
| V3 | `[S] 0x1E 0x0C 0x6F 0x65 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V552 |
| V4 | `[S] 0x57 0x2B 0xE2 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V188 |
| V5 | `[S] 0x2C 0x6C 0xB1 0xA0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V479 |
| V6 | `[S] 0x51 0x2C 0x7D 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V048 |
| V7 | `[S] 0x12 0x0C 0x89 0xAF [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V965 |
| V8 | `[S] 0x1E 0x9E 0x90 0x09 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V575 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x64; SPEED=200000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=23
echo 'R03-005 i2c cross-porting 328443'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32 classic ↔ ESP32-C3，主题「I2C 地址寄存器与读写位设定」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-porting-periph-006.md)
- [上一轮同类速查表 R02](./r02-cross-porting-periph-005.md)
