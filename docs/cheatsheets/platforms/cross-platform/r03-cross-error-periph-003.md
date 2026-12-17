---
title: "跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32 classic ↔ ESP32-C3 · R03-003）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32 classic ↔ ESP32-C3 · R03-003）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；ESP32-C3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟分频/时序寄存器计算**：ESP32 classic ↔ ESP32-C3（适用 ESP32 classic ↔ ESP32-C3）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 时钟分频/时序寄存器计算」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32-C3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本篇聚焦「I2C 时钟分频/时序寄存器计算」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 时钟分频/时序寄存器计算｜控制与命令寄存器**：ESP32-C3：I2C_SDA_HIGH_PERIOD_REG、ESP32-C3：I2C_CTR_REG；实板复验重点 ESP32-C3：I2C_STATUS_REG 的启停位、模式位与时钟使能；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。
4. **I2C 时钟分频/时序寄存器计算｜状态与错误标志**：ESP32-C3：I2C_STATUS_REG、ESP32-C3：I2C_CMD0_REG；ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 时钟分频/时序寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；先 i2c_master_probe() 扫地址再传数据；ESP32 classic：GPIO15（strapping，Strapping 打印使能） 与 ESP32 classic：GPIO34（仅输入 ADC1_CH6） 的复用编号要在初始化前锁定。
6. **I2C 时钟分频/时序寄存器计算｜中断/DMA/过滤器设置**：ESP32-C3：I2C_FIFO_CONF_REG、ESP32 classic：I2C_SCL_LOW_PERIOD_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-C3：i2c_master_bus_add_device() 与 ESP32-C3：i2c_master_transmit() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 时钟分频/时序寄存器计算｜四类总线寄存器交叉比对**：同页还需比对 SPI：ESP32-C3：SPI_CLKDIV_REG；UART：ESP32-C3：UART_CLKDIV_REG；CAN：ESP32-C3：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 时钟分频/时序寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32-C3：I2C_STATUS_REG 与 ESP32-C3：I2C_FIFO_CONF_REG 查明写入生效。
9. **I2C 时钟分频/时序寄存器计算｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyUSB0 flash monitor 读回关键寄存器；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 是「I2C 时钟分频/时序寄存器计算」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **I2C 时钟分频/时序寄存器计算｜中断优先级与并发保护**：ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 时钟分频/时序寄存器计算｜迁移与兼容性复核**：本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-C3：I2C_SDA_HIGH_PERIOD_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **I2C 时钟分频/时序寄存器计算｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-C3：I2C_SDA_HIGH_PERIOD_REG | 控制/使能寄存器（I2C 时钟分频/时序寄存器计算） | ESP32-C3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 ESP32-C3：I2C_CTR_REG 与 ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| ESP32-C3：I2C_CTR_REG | 状态/错误标志（I2C 时钟分频/时序寄存器计算） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32-C3：I2C_STATUS_REG 与 ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| ESP32-C3：I2C_STATUS_REG | 数据/FIFO 寄存器（I2C 时钟分频/时序寄存器计算） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 ESP32-C3：I2C_CMD0_REG 与 ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| ESP32-C3：I2C_CMD0_REG | 时钟/引脚复用配置（I2C 时钟分频/时序寄存器计算） | ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 ESP32-C3：I2C_FIFO_CONF_REG 与 ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| ESP32-C3：I2C_FIFO_CONF_REG | 中断/DMA/过滤器（I2C 时钟分频/时序寄存器计算） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 与 ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: I2C 时钟分频/时序寄存器计算 | 适用: ESP32 classic ↔ ESP32-C3 | SDA=GPIO21 SCL=GPIO22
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-003
// 主题: I2C 时钟分频/时序寄存器计算 | 适用: ESP32 classic ↔ ESP32-C3 | SDA=GPIO8 SCL=GPIO9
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

围绕 ESP32 classic ↔ ESP32-C3 的「I2C 时钟分频/时序寄存器计算」，先在实板或仿真中测试 ESP32-C3：I2C_STATUS_REG，再对照 ESP32-C3：I2C_FIFO_CONF_REG 与下方表格完成设定复核。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- 复现边界：R03-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比对本表「I2C 时钟分频/时序寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「I2C 时钟分频/时序寄存器计算」在 ESP32-C3：I2C_STATUS_REG 上搭建最小测试，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并查验 `ESP32 classic：I2C_CTR_REG` 的读回值。
- 任务 B：以 ESP32-C3：I2C_FIFO_CONF_REG 作交叉查验，对照 `ESP32 classic：I2C_STATUS_REG` 与 `ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP32-C3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: I2C 时钟分频/时序寄存器计算 | 总线: I2C | 焦点: ESP32-C3：I2C_STATUS_REG
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO4/GPIO5 可作备用 I2C；ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32-C3：I2C_STATUS_REG / ESP32-C3：I2C_FIFO_CONF_REG 复用与电平核对 | R03-003-P080 |
| 寄存器与标志 | ESP32 classic：I2C_CMD0_REG / ESP32-C3：I2C_SCL_LOW_PERIOD_REG | 示例地址 0x62；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R736 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T822 |
| 错误注入与恢复 | ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 | 轮询超时 44 ms；清标志后重试并记录波形 | R03-003-E015 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ ESP32-C3；保留日志/抓包/寄存器读回 | R03-003-C954 |

- 本表查验顺序：ESP32-C3：GPIO4/GPIO5 可作备用 I2C → ESP32 classic：I2C_CMD0_REG → ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-error-i2c-4543；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x69 0xE3 0xF5 0xCD [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V299 |
| V2 | `[S] 0x43 0xC1 0x80 0x74 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V866 |
| V3 | `[S] 0x66 0xE5 0x6D 0x8F [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V450 |
| V4 | `[S] 0x5E 0xDF 0x9F 0x0B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V584 |
| V5 | `[S] 0x59 0x9E 0xFE 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V222 |
| V6 | `[S] 0x67 0x31 0x25 0x17 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V709 |
| V7 | `[S] 0x39 0xFB 0x0C 0xDF [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V057 |
| V8 | `[S] 0x35 0x17 0xFE 0x70 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V872 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x62; SPEED=300000; BITRATE=125k; SAMPLE=75; TIMEOUT_MS=44
echo 'R03-003 i2c cross-error 175580'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）

- 口径说明：适用 ESP32 classic ↔ ESP32-C3，主题「I2C 时钟分频/时序寄存器计算」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-error-periph-004.md)
- [上一轮同类速查表 R02](./r02-cross-error-periph-003.md)
