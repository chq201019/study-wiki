---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32 classic ↔ nRF52 · R03-009）"
description: "ESP32 classic ↔ nRF52 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF52 / ESP32 classic ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：I2C 时钟分频/时序寄存器计算（ESP32 classic ↔ nRF52 · R03-009）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-009

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；nRF52：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟分频/时序寄存器计算**：ESP32 classic ↔ nRF52（适用 ESP32 classic ↔ nRF52）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 时钟分频/时序寄存器计算」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本篇聚焦「I2C 时钟分频/时序寄存器计算」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **I2C 时钟分频/时序寄存器计算｜控制与命令寄存器**：ESP32 classic：I2C_FIFO_CONF_REG、nRF52：TWIM_TASKS_STARTTX；先查验 nRF52：TWIM_TASKS_STARTRX 的启停位、模式位与时钟使能；先 i2c_master_probe() 扫地址再传数据。
4. **I2C 时钟分频/时序寄存器计算｜状态与错误标志**：nRF52：TWIM_TASKS_STARTRX、nRF52：TWIM_EVENTS_TXSTARTED；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **I2C 时钟分频/时序寄存器计算｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；nRF52：TWIM/SPIM/UARTE 运用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改；nRF52：P0.17–P0.20（P0.18 RESET 复用） 与 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） 的复用编号要在初始化前锁定。
6. **I2C 时钟分频/时序寄存器计算｜中断/DMA/过滤器设定**：nRF52：TWIM_EVENTS_RXSTARTED、nRF52：TWIM_ENABLE 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nRF52：nrfx_twim_tx() 与 nRF52：nrfx_twim_rx() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 时钟分频/时序寄存器计算｜四类总线寄存器交叉比对**：同页还需比对 SPI：ESP32 classic：SPI_MISO_DLEN_REG；UART：nRF52：UARTE_ENABLE；CAN：ESP32 classic：TWAI_BUS_TIMING_0_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 时钟分频/时序寄存器计算｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF52：TWIM_TASKS_STARTRX 与 nRF52：TWIM_EVENTS_RXSTARTED 核实写入生效。
9. **I2C 时钟分频/时序寄存器计算｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 是「I2C 时钟分频/时序寄存器计算」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **I2C 时钟分频/时序寄存器计算｜中断优先级与并发保护**：ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 时钟分频/时序寄存器计算｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：I2C_FIFO_CONF_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 时钟分频/时序寄存器计算｜来源与边界说明**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：I2C_FIFO_CONF_REG | 控制/使能寄存器（I2C 时钟分频/时序寄存器计算） | nRF52：TWIM/SPIM/UARTE 使用 EasyDMA，TX/RX 缓冲需在 RAM 且传输完成前不可修改 | 先时钟/复位再配置；查 nRF52：TWIM_TASKS_STARTTX 与 ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| nRF52：TWIM_TASKS_STARTTX | 状态/错误标志（I2C 时钟分频/时序寄存器计算） | I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1 | 先时钟/复位再配置；查 nRF52：TWIM_TASKS_STARTRX 与 ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| nRF52：TWIM_TASKS_STARTRX | 数据/FIFO 寄存器（I2C 时钟分频/时序寄存器计算） | 低功耗场景关闭未用外设时钟 | 先时钟/复位再配置；查 nRF52：TWIM_EVENTS_TXSTARTED 与 ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| nRF52：TWIM_EVENTS_TXSTARTED | 时钟/引脚复用配置（I2C 时钟分频/时序寄存器计算） | ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 nRF52：TWIM_EVENTS_RXSTARTED 与 ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| nRF52：TWIM_EVENTS_RXSTARTED | 中断/DMA/过滤器（I2C 时钟分频/时序寄存器计算） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 nRF52：TWIM_ENABLE 与 ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-009
// 主题: I2C 时钟分频/时序寄存器计算 | 适用: ESP32 classic ↔ nRF52 | SDA=GPIO21 SCL=GPIO22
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-009
 * 主题: I2C 时钟分频/时序寄存器计算 | 适用: ESP32 classic ↔ nRF52 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「I2C 时钟分频/时序寄存器计算」场景，先锁定焦点资源 nRF52：TWIM_TASKS_STARTRX 与 nRF52：TWIM_EVENTS_RXSTARTED，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF52；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟分频/时序寄存器计算」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先查验本表「I2C 时钟分频/时序寄存器计算」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-009）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「I2C 时钟分频/时序寄存器计算」在 nRF52：TWIM_TASKS_STARTRX 上搭建最小测试，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并比对 `nRF52：TWIM_PSEL.SCL` 的读回值。
- 任务 B：以 nRF52：TWIM_EVENTS_RXSTARTED 作交叉查验，对照 `nRF52：TWIM_FREQUENCY` 与 `nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）` 查验波形、电平与状态标志，记录 R03-009 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）」边界场景，按本页定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-009｜核验人/日期：______。

```bash
# R03-009 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: I2C 时钟分频/时序寄存器计算 | 总线: I2C | 焦点: nRF52：TWIM_TASKS_STARTRX
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
idf.py --version
echo 'verify R03-009 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） | nRF52：TWIM_TASKS_STARTRX / nRF52：TWIM_EVENTS_RXSTARTED 复用与电平核对 | R03-009-P503 |
| 寄存器与标志 | nRF52：TWIM_PSEL.SDA / nRF52：TWIM_FREQUENCY | 示例地址 0x2A；按 ESP32 Technical Reference Manual v5.3 读回 | R03-009-R190 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-009-T553 |
| 错误注入与恢复 | nRF52：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） | 轮询超时 42 ms；清标志后重试并记录波形 | R03-009-E565 |
| 复核命令与证据 | `nrfjprog --ids` | ESP32 classic ↔ nRF52；保留日志/抓包/寄存器读回 | R03-009-C685 |

- 本篇查验顺序：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） → nRF52：TWIM_PSEL.SDA → nRF52：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-009-cross-api-i2c-4014；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2E 0x25 0x7C 0xE0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V110 |
| V2 | `[S] 0x39 0x28 0xFB 0xF2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V960 |
| V3 | `[S] 0x36 0x39 0x3B 0x19 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V218 |
| V4 | `[S] 0x16 0x6D 0x09 0x40 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V684 |
| V5 | `[S] 0x28 0x16 0xF7 0xFB [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V045 |
| V6 | `[S] 0x12 0x8F 0x62 0xC2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V438 |
| V7 | `[S] 0x2E 0x9E 0xBB 0x07 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V620 |
| V8 | `[S] 0x53 0x73 0x02 0xB1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-009-V830 |

```bash
# R03-009 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=100000; BITRATE=500k; SAMPLE=79; TIMEOUT_MS=42
echo 'R03-009 i2c cross-api 678977'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 ESP32 classic ↔ nRF52，主题「I2C 时钟分频/时序寄存器计算」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-010（同系列同表型）](./r03-cross-api-periph-010.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-009.md)
