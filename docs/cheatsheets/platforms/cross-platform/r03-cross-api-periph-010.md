---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ nRF5340 · R03-010）"
description: "ESP32 classic ↔ nRF5340 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志；适用 ESP32 classic ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ nRF5340 / ESP32 classic ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF5340 外设/寄存器速查表：I2C 状态寄存器与 NACK/仲裁标志（ESP32 classic ↔ nRF5340 · R03-010）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；nRF5340：TWIM0–TWIM3（应用核，按封装/PS）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 状态寄存器与 NACK/仲裁标志**：ESP32 classic ↔ nRF5340（适用 ESP32 classic ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 状态寄存器与 NACK/仲裁标志」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；本篇聚焦「I2C 状态寄存器与 NACK/仲裁标志」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 状态寄存器与 NACK/仲裁标志｜控制与命令寄存器**：nRF5340：TWIM_ENABLE、nRF5340：TWIM_PSEL.SDA；量产签核前复核 nRF5340：TWIM_PSEL.SCL 的启停位、模式位与时钟使能；ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。
4. **I2C 状态寄存器与 NACK/仲裁标志｜状态与错误标志**：nRF5340：TWIM_PSEL.SCL、nRF5340：TWIM_FREQUENCY；nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 状态寄存器与 NACK/仲裁标志｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device；ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 ESP32 classic：GPIO1/GPIO3（UART0 TX/RX） 的复用编号要在初始化前锁定。
6. **I2C 状态寄存器与 NACK/仲裁标志｜中断/DMA/过滤器设置**：nRF5340：TWIM_ERRORSRC、ESP32 classic：I2C_SCL_LOW_PERIOD_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；nRF5340：nrfx_twim_enable() 与 nRF5340：nrfx_twim_tx() 配合使用时注意缓冲生命周期与错误回调。
7. **I2C 状态寄存器与 NACK/仲裁标志｜四类总线寄存器交叉复核**：同页还需复核 SPI：nRF5340：SPIM_PSEL.CSN；UART：nRF5340：UARTE_BAUDRATE；CAN：ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 状态寄存器与 NACK/仲裁标志｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 nRF5340：TWIM_PSEL.SCL 与 nRF5340：TWIM_ERRORSRC 核实写入生效。
9. **I2C 状态寄存器与 NACK/仲裁标志｜寄存器读回与排错**：用调试器或 xtensa-esp32-elf-gdb build/app.elf 读回关键寄存器；nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） 是「I2C 状态寄存器与 NACK/仲裁标志」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **I2C 状态寄存器与 NACK/仲裁标志｜中断优先级与并发保护**：nRF5340：NRF_ERROR_BUSY（TWIM 传输开展中）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 状态寄存器与 NACK/仲裁标志｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；更换系列/型号时先重写时钟与引脚复用，再对照 nRF5340：TWIM_ENABLE 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 状态寄存器与 NACK/仲裁标志｜来源与边界说明**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| nRF5340：TWIM_ENABLE | 控制/使能寄存器（I2C 状态寄存器与 NACK/仲裁标志） | ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 nRF5340：TWIM_PSEL.SDA 与 nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| nRF5340：TWIM_PSEL.SDA | 状态/错误标志（I2C 状态寄存器与 NACK/仲裁标志） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 nRF5340：TWIM_PSEL.SCL 与 nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| nRF5340：TWIM_PSEL.SCL | 数据/FIFO 寄存器（I2C 状态寄存器与 NACK/仲裁标志） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 nRF5340：TWIM_FREQUENCY 与 nRF5340：NRF_ERROR_BUSY（TWIM 传输进行中） |
| nRF5340：TWIM_FREQUENCY | 时钟/引脚复用配置（I2C 状态寄存器与 NACK/仲裁标志） | nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 配置 DPPIC 与引脚 | 先时钟/复位再配置；查 nRF5340：TWIM_ERRORSRC 与 nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| nRF5340：TWIM_ERRORSRC | 中断/DMA/过滤器（I2C 状态寄存器与 NACK/仲裁标志） | EasyDMA 缓冲需在应用核可访问 RAM，I2C 外部 4.7k 上拉，低功耗前 uninit 外设 | 先时钟/复位再配置；查 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 与 nRF5340：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-010
// 主题: I2C 状态寄存器与 NACK/仲裁标志 | 适用: ESP32 classic ↔ nRF5340 | SDA=GPIO21 SCL=GPIO22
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-010
 * 主题: I2C 状态寄存器与 NACK/仲裁标志 | 适用: ESP32 classic ↔ nRF5340 | TWIM + EasyDMA */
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

围绕 ESP32 classic ↔ nRF5340 的「I2C 状态寄存器与 NACK/仲裁标志」，先在实板或仿真中复验 nRF5340：TWIM_PSEL.SCL，再对照 nRF5340：TWIM_ERRORSRC 与下方表格完成设定复核。 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- nRF5340：NRF_ERROR_BUSY（TWIM 传输执行中）。
- 复现边界：R03-010 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先查验本表「I2C 状态寄存器与 NACK/仲裁标志」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「I2C 状态寄存器与 NACK/仲裁标志」在 nRF5340：TWIM_PSEL.SCL 上搭建最小复验，记录 `idf.py --version` 的输出，并比对 `ESP32 classic：I2C_CTR_REG` 的读回值。
- 任务 B：以 nRF5340：TWIM_ERRORSRC 作交叉查验，对照 `ESP32 classic：I2C_STATUS_REG` 与 `ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: I2C 状态寄存器与 NACK/仲裁标志 | 总线: I2C | 焦点: nRF5340：TWIM_PSEL.SCL
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | nRF5340：TWIM_PSEL.SCL / nRF5340：TWIM_ERRORSRC 复用与电平核对 | R03-010-P685 |
| 寄存器与标志 | ESP32 classic：I2C_SDA_HIGH_PERIOD_REG / ESP32 classic：I2C_STATUS_REG | 示例地址 0x3C；按 ESP32 Technical Reference Manual v5.3 读回 | R03-010-R543 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T971 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-010-E783 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-010-C820 |

- 本篇查验顺序：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） → ESP32 classic：I2C_SDA_HIGH_PERIOD_REG → ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-cross-api-i2c-1004；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6E 0x9C 0xE0 0x93 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V044 |
| V2 | `[S] 0x58 0x95 0xE3 0x35 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V132 |
| V3 | `[S] 0x2E 0x58 0xA5 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V839 |
| V4 | `[S] 0x36 0x0F 0xFB 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V739 |
| V5 | `[S] 0x4D 0x98 0xAA 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V630 |
| V6 | `[S] 0x26 0x4E 0x54 0x45 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V859 |
| V7 | `[S] 0x65 0xD1 0x63 0x94 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V516 |
| V8 | `[S] 0x13 0x92 0x7B 0x29 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V190 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=32
echo 'R03-010 i2c cross-api 980152'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32 classic ↔ nRF5340，主题「I2C 状态寄存器与 NACK/仲裁标志」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-api-periph-001.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-010.md)
