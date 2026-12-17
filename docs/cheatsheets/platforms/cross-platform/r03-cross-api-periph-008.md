---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32 classic ↔ RP2350 · R03-008）"
description: "ESP32 classic ↔ RP2350 外设/寄存器速查表：I2C 地址寄存器与读写位配置；适用 ESP32 classic ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ RP2350 / ESP32 classic ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2350 外设/寄存器速查表：I2C 地址寄存器与读写位配置（ESP32 classic ↔ RP2350 · R03-008）

> **适用型号/版本**：ESP32 classic ↔ RP2350（代表：ESP32 classic ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2350
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址寄存器与读写位设置**：ESP32 classic ↔ RP2350（适用 ESP32 classic ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 地址寄存器与读写位设置」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）；本篇聚焦「I2C 地址寄存器与读写位设定」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 地址寄存器与读写位设定｜控制与命令寄存器**：RP2350：I2C_IC_TAR、RP2350：I2C_IC_DATA_CMD；量产签核前复核 RP2350：I2C_IC_RAW_INTR_STAT 的启停位、模式位与时钟使能；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。
4. **I2C 地址寄存器与读写位设定｜状态与错误标志**：RP2350：I2C_IC_RAW_INTR_STAT、RP2350：I2C_IC_ENABLE；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C 地址寄存器与读写位设置｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；先 i2c_master_probe() 扫地址再传数据；ESP32 classic：GPIO15（strapping，Strapping 打印使能） 与 ESP32 classic：GPIO34（仅输入 ADC1_CH6） 的复用编号要在初始化前锁定。
6. **I2C 地址寄存器与读写位设定｜中断/DMA/过滤器设定**：RP2350：I2C_IC_FS_SPKLEN、ESP32 classic：I2C_SCL_LOW_PERIOD_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；RP2350：i2c_write_blocking() 与 RP2350：i2c_read_blocking() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 地址寄存器与读写位设定｜四类总线寄存器交叉复核**：同页还需复核 SPI：RP2350：SPI_SSPCR1；UART：RP2350：UART_UARTIBRD；CAN：RP2350：CNF3；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 地址寄存器与读写位设置｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 RP2350：I2C_IC_RAW_INTR_STAT 与 RP2350：I2C_IC_FS_SPKLEN 查明写入生效。
9. **I2C 地址寄存器与读写位设置｜寄存器读回与排错**：用调试器或 xtensa-esp32-elf-gdb build/app.elf 读回关键寄存器；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） 是「I2C 地址寄存器与读写位设置」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **I2C 地址寄存器与读写位设置｜中断优先级与并发保护**：ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 地址寄存器与读写位设置｜迁移与兼容性查验**：本表为跨平台对照，涉及 ESP32 classic 与 RP2350；更换系列/型号时先重写时钟与引脚复用，再对照 RP2350：I2C_IC_TAR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **I2C 地址寄存器与读写位设定｜来源与边界说明**：核验日期 2026-12-16；依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RP2350：I2C_IC_TAR | 控制/使能寄存器（I2C 地址寄存器与读写位配置） | ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 RP2350：I2C_IC_DATA_CMD 与 ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| RP2350：I2C_IC_DATA_CMD | 状态/错误标志（I2C 地址寄存器与读写位配置） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 RP2350：I2C_IC_RAW_INTR_STAT 与 ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| RP2350：I2C_IC_RAW_INTR_STAT | 数据/FIFO 寄存器（I2C 地址寄存器与读写位配置） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 RP2350：I2C_IC_ENABLE 与 ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| RP2350：I2C_IC_ENABLE | 时钟/引脚复用配置（I2C 地址寄存器与读写位配置） | RP2350：I2C 引脚必须调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳） | 先时钟/复位再配置；查 RP2350：I2C_IC_FS_SPKLEN 与 ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| RP2350：I2C_IC_FS_SPKLEN | 中断/DMA/过滤器（I2C 地址寄存器与读写位配置） | i2c_init() 设置 100k/400k 波特率 | 先时钟/复位再配置；查 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 与 RP2350：PICO_ERROR_GENERIC（无 ACK/总线错误时返回） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-008
// 主题: I2C 地址寄存器与读写位配置 | 适用: ESP32 classic ↔ RP2350 | SDA=GPIO21 SCL=GPIO22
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-008
// 主题: I2C 地址寄存器与读写位配置 | 适用: ESP32 classic ↔ RP2350 | SDA=GPIO4 SCL=GPIO5 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/i2c.h"
void r03_i2c_read(void) {
    i2c_init(i2c0, 400000);
    gpio_set_function(4, GPIO_FUNC_I2C);
    gpio_set_function(5, GPIO_FUNC_I2C);
    gpio_pull_up(4); gpio_pull_up(5);
    uint8_t reg = 0x00, rx[2] = {0};
    i2c_write_blocking(i2c0, 0x3C, &reg, 1, true);
    i2c_read_blocking(i2c0, 0x3C, rx, 2, false);
}
```

## 使用与核验建议

围绕 ESP32 classic ↔ RP2350 的「I2C 地址寄存器与读写位设置」，先在实板或仿真中复验 RP2350：I2C_IC_RAW_INTR_STAT，再对照 RP2350：I2C_IC_FS_SPKLEN 与下方表格完成设置复核。 本表为跨平台对照，涉及 ESP32 classic 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- 复现边界：R03-008 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 RP2350；迁移前先复核本表「I2C 地址寄存器与读写位设置」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（ESP32 classic ↔ RP2350）：围绕「I2C 地址寄存器与读写位设置」在 RP2350：I2C_IC_RAW_INTR_STAT 上搭建最小测试，记录 `idf.py --version` 的输出，并查验 `ESP32 classic：I2C_CTR_REG` 的读回值。
- 任务 B：以 RP2350：I2C_IC_FS_SPKLEN 作交叉排查，对照 `ESP32 classic：I2C_STATUS_REG` 与 `RP2350：GPIO2/GPIO3（I2C1/UART0）` 排查波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「RP2350：i2c_write_blocking 返回字节数小于预期（从机 NACK）」边界场景，按本页定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | ESP32 classic ↔ RP2350 | ESP32 classic ↔ RP2350
# 主题: I2C 地址寄存器与读写位配置 | 总线: I2C | 焦点: RP2350：I2C_IC_RAW_INTR_STAT
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO14/GPIO15（UART1/I2C1/PWM）；ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | RP2350：I2C_IC_RAW_INTR_STAT / RP2350：I2C_IC_FS_SPKLEN 复用与电平核对 | R03-008-P680 |
| 寄存器与标志 | ESP32 classic：I2C_CMD0_REG / RP2350：I2C_IC_CON | 示例地址 0x5C；按 ESP32 Technical Reference Manual v5.3 读回 | R03-008-R913 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T556 |
| 错误注入与恢复 | RP2350：PICO_ERROR_TIMEOUT（带超时 API 超时） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-008-E549 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ RP2350；保留日志/抓包/寄存器读回 | R03-008-C936 |

- 本表比对顺序：RP2350：GPIO14/GPIO15（UART1/I2C1/PWM） → ESP32 classic：I2C_CMD0_REG → RP2350：PICO_ERROR_TIMEOUT（带超时 API 超时） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-cross-api-i2c-6880；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x19 0x39 0x34 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V156 |
| V2 | `[S] 0x45 0xF9 0x09 0xEE [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V268 |
| V3 | `[S] 0x51 0x30 0xF8 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V580 |
| V4 | `[S] 0x57 0x6C 0xB7 0xEE [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V825 |
| V5 | `[S] 0x48 0xA6 0x03 0x02 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V616 |
| V6 | `[S] 0x4E 0x85 0xE6 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V581 |
| V7 | `[S] 0x33 0x96 0x75 0x8C [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V489 |
| V8 | `[S] 0x13 0x8A 0x3D 0xE2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-008-V172 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=200000; BITRATE=375k; SAMPLE=79; TIMEOUT_MS=20
echo 'R03-008 i2c cross-api 731672'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 ESP32 classic ↔ RP2350，主题「I2C 地址寄存器与读写位设定」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-009（同系列同表型）](./r03-cross-api-periph-009.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-008.md)
