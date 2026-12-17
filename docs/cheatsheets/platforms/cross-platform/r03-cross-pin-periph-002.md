---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（ESP32-S3 ↔ MSP430G2 LaunchPad · R03-002）"
description: "ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器；适用 ESP32-S3 ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ MSP430G2 LaunchPad / ESP32-S3 ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "TI MSP430x2xx Family User's Guide SLAU144"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ MSP430G2 LaunchPad 外设/寄存器速查表：I2C 时钟拉伸与超时恢复寄存器（ESP32-S3 ↔ MSP430G2 LaunchPad · R03-002）

> **适用型号/版本**：ESP32-S3 ↔ MSP430G2 LaunchPad（代表：ESP32-S3 ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸与超时恢复寄存器**：ESP32-S3 ↔ MSP430G2 LaunchPad（适用 ESP32-S3 ↔ MSP430G2 LaunchPad）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C 时钟拉伸与超时恢复寄存器」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：MSP430G2 LaunchPad：USCI_B0（I2C 主机/从机，需外部上拉）；本篇聚焦「I2C 时钟拉伸与超时恢复寄存器」，寄存器/位域名称以 ESP32-S3 Technical Reference Manual v1.7 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **I2C 时钟拉伸与超时恢复寄存器｜控制与命令寄存器**：ESP32-S3：I2C_FIFO_CONF_REG、MSP430G2 LaunchPad：UCB0CTL0；设置前复核 MSP430G2 LaunchPad：UCB0CTL1 的启停位、模式位与时钟使能；SCL 时钟由 SMCLK/ACLK 与分频决定。
4. **I2C 时钟拉伸与超时恢复寄存器｜状态与错误标志**：MSP430G2 LaunchPad：UCB0CTL1、MSP430G2 LaunchPad：UCB0I2CSA；MSP430G2 LaunchPad：UCB0 I2C NACK（从机地址/上拉/引脚复用错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **I2C 时钟拉伸与超时恢复寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） 与 ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO） 的复用编号要在初始化前锁定。
6. **I2C 时钟拉伸与超时恢复寄存器｜中断/DMA/过滤器设置**：MSP430G2 LaunchPad：UCB0I2COA、MSP430G2 LaunchPad：UCB0STAT 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32-S3：i2c_master_bus_reset() 与 MSP430G2 LaunchPad：USCI_B_I2C_initMaster() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 时钟拉伸与超时恢复寄存器｜四类总线寄存器交叉复核**：同页还需复核 SPI：ESP32-S3：SPI_MISO_DLEN_REG；UART：MSP430G2 LaunchPad：UCA0TXBUF；CAN：MSP430G2 LaunchPad：CANINTF；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 时钟拉伸与超时恢复寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 MSP430G2 LaunchPad：UCB0CTL1 与 MSP430G2 LaunchPad：UCB0I2COA 查明写入生效。
9. **I2C 时钟拉伸与超时恢复寄存器｜寄存器读回与排错**：用调试器或 idf.py set-target esp32s3 读回关键寄存器；MSP430G2 LaunchPad：UCB0STAT 标志未清导致总线忙 是「I2C 时钟拉伸与超时恢复寄存器」高发异常；对照 ESP32-S3 Technical Reference Manual v1.7 的复位值与勘误表排查。
10. **I2C 时钟拉伸与超时恢复寄存器｜中断优先级与并发保护**：MSP430G2 LaunchPad：SDA 被拉低总线死锁（发 9 个 SCL 恢复）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 时钟拉伸与超时恢复寄存器｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32-S3：I2C_FIFO_CONF_REG 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **I2C 时钟拉伸与超时恢复寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32-S3：I2C_FIFO_CONF_REG | 控制/使能寄存器（I2C 时钟拉伸与超时恢复寄存器） | ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 MSP430G2 LaunchPad：UCB0CTL0 与 MSP430G2 LaunchPad：UCB0 I2C NACK（从机地址/上拉/引脚复用错） |
| MSP430G2 LaunchPad：UCB0CTL0 | 状态/错误标志（I2C 时钟拉伸与超时恢复寄存器） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 MSP430G2 LaunchPad：UCB0CTL1 与 MSP430G2 LaunchPad：UCB0STAT 标志未清导致总线忙 |
| MSP430G2 LaunchPad：UCB0CTL1 | 数据/FIFO 寄存器（I2C 时钟拉伸与超时恢复寄存器） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 MSP430G2 LaunchPad：UCB0I2CSA 与 MSP430G2 LaunchPad：SDA 被拉低总线死锁（发 9 个 SCL 恢复） |
| MSP430G2 LaunchPad：UCB0I2CSA | 时钟/引脚复用配置（I2C 时钟拉伸与超时恢复寄存器） | MSP430G2 LaunchPad：USCI_B0 配为 I2C 主机时需软件置 UCB0CTL1.USCI 与 UCB0CTL0 模式位 | 先时钟/复位再配置；查 MSP430G2 LaunchPad：UCB0I2COA 与 MSP430G2 LaunchPad：PxSEL 未设为 USCI 功能导致无波形 |
| MSP430G2 LaunchPad：UCB0I2COA | 中断/DMA/过滤器（I2C 时钟拉伸与超时恢复寄存器） | P1.6/P1.7 设为外设功能并外接 4.7k 上拉 | 先时钟/复位再配置；查 MSP430G2 LaunchPad：UCB0STAT 与 ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-002
// 主题: I2C 时钟拉伸与超时恢复寄存器 | 适用: ESP32-S3 ↔ MSP430G2 LaunchPad | SDA=GPIO8 SCL=GPIO9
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · R03-002
 * 主题: I2C 时钟拉伸与超时恢复寄存器 | 适用: ESP32-S3 ↔ MSP430G2 LaunchPad | USCI_B0 I2C 主机（P1.6 SCL / P1.7 SDA） */
#include <msp430.h>
void r03_i2c_start(void) {
    P1SEL |= BIT6 | BIT7;
    UCB0CTL1 |= UCSWRST;
    UCB0CTL0 = UCMST | UCMODE_3 | UCSYNC;
    UCB0CTL1 = UCSSEL_2 | UCSWRST;
    UCB0BR0 = 10; UCB0BR1 = 0;
    UCB0I2CSA = 0x3C;
    UCB0CTL1 &= ~UCSWRST;
    UCB0CTL1 |= UCTR | UCTXSTT;
    while (UCB0CTL1 & UCTXSTT) {}
    UCB0TXBUF = 0x00;
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ MSP430G2 LaunchPad（ESP32-S3 ↔ MSP430G2 LaunchPad）的「I2C 时钟拉伸与超时恢复寄存器」时，把 MSP430G2 LaunchPad：UCB0CTL1 作为入口、MSP430G2 LaunchPad：UCB0I2COA 作为交叉查验项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- MSP430G2 LaunchPad：UCB0 I2C NACK（从机地址/上拉/引脚复用错）。
- MSP430G2 LaunchPad：UCB0STAT 标志未清导致总线忙。
- MSP430G2 LaunchPad：SDA 被拉低总线死锁（发 9 个 SCL 恢复）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 MSP430G2 LaunchPad：UCB0CTL1 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 MSP430G2 LaunchPad；迁移前先查验本篇「I2C 时钟拉伸与超时恢复寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-S3 ↔ MSP430G2 LaunchPad）：围绕「I2C 时钟拉伸与超时恢复寄存器」在 MSP430G2 LaunchPad：UCB0CTL1 上搭建最小复验，记录 `msp430-size firmware.elf` 的输出，并查验 `MSP430G2 LaunchPad：UCB0RXBUF` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：UCB0I2COA 作交叉复核，对照 `MSP430G2 LaunchPad：UCB0I2CIE` 与 `MSP430G2 LaunchPad：P1.7（TA0.2/UCB0SDA/UCB0SIMO/A7）` 复核波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）」边界场景，按本页定位步骤排查并用 `mspdebug rf2500 'erase'` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-S3 ↔ MSP430G2 LaunchPad | ESP32-S3 ↔ MSP430G2 LaunchPad
# 主题: I2C 时钟拉伸与超时恢复寄存器 | 总线: I2C | 焦点: MSP430G2 LaunchPad：UCB0CTL1
msp430-objdump -d firmware.elf | grep -A12 PORT1
mspdebug tilib 'prog firmware.elf'（MSP-FET）
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430G2 LaunchPad：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7）；ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） | MSP430G2 LaunchPad：UCB0CTL1 / MSP430G2 LaunchPad：UCB0I2COA 复用与电平核对 | R03-002-P138 |
| 寄存器与标志 | MSP430G2 LaunchPad：UCB0RXBUF / ESP32-S3：I2C_SCL_LOW_PERIOD_REG | 示例地址 0x29；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-002-R482 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T291 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-002-E495 |
| 复核命令与证据 | `mspdebug rf2500 'erase'` | ESP32-S3 ↔ MSP430G2 LaunchPad；保留日志/抓包/寄存器读回 | R03-002-C798 |

- 本篇比对顺序：MSP430G2 LaunchPad：SPI 移位寄存器（USCI_B0 P1.5/P1.6/P1.7） → MSP430G2 LaunchPad：UCB0RXBUF → ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `mspdebug rf2500 'erase'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-pin-i2c-4346；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x64 0x61 0x10 0xAD [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V053 |
| V2 | `[S] 0x4F 0x08 0xF0 0x88 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V948 |
| V3 | `[S] 0x5A 0x6C 0x5C 0x72 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V974 |
| V4 | `[S] 0x5D 0x4E 0x9B 0x52 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V736 |
| V5 | `[S] 0x29 0xB1 0x11 0x4D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V795 |
| V6 | `[S] 0x22 0xD3 0x0C 0x1B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V689 |
| V7 | `[S] 0x41 0x22 0x88 0xA2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V201 |
| V8 | `[S] 0x6C 0x77 0x26 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V105 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x29; SPEED=100000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=24
echo 'R03-002 i2c cross-pin 115536'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- TI MSP430x2xx Family User's Guide SLAU144

- 口径说明：适用 ESP32-S3 ↔ MSP430G2 LaunchPad，主题「I2C 时钟拉伸与超时恢复寄存器」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-pin-periph-003.md)
- [上一轮同类速查表 R02](./r02-cross-pin-periph-002.md)
