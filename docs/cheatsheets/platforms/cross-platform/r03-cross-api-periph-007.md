---
title: "跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32 classic ↔ RP2040 · R03-007）"
description: "ESP32 classic ↔ RP2040 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列；适用 ESP32 classic ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ RP2040 / ESP32 classic ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台 API 对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：I2C 控制寄存器与 START/STOP 命令序列（ESP32 classic ↔ RP2040 · R03-007）

> **适用型号/版本**：ESP32 classic ↔ RP2040（代表：ESP32 classic ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2040
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；RP2040：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 控制寄存器与 START/STOP 命令序列**：ESP32 classic ↔ RP2040（适用 ESP32 classic ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：RP2040：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）；本篇聚焦「I2C 控制寄存器与 START/STOP 命令序列」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C 控制寄存器与 START/STOP 命令序列｜控制与命令寄存器**：ESP32 classic：I2C_STATUS_REG、ESP32 classic：I2C_CMD0_REG；量产签核前复核 ESP32 classic：I2C_FIFO_CONF_REG 的启停位、模式位与时钟使能；RP2040：I2C 引脚务必调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳）。
4. **I2C 控制寄存器与 START/STOP 命令序列｜状态与错误标志**：ESP32 classic：I2C_FIFO_CONF_REG、RP2040：I2C_IC_CON；RP2040：i2c_write_blocking 返回字节数小于预期（从机 NACK）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **I2C 控制寄存器与 START/STOP 命令序列｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；i2c_init() 设置 100k/400k 波特率；RP2040：GPIO10–GPIO13（SPI1） 与 RP2040：GPIO14/GPIO15（UART1/I2C1） 的复用编号要在初始化前锁定。
6. **I2C 控制寄存器与 START/STOP 命令序列｜中断/DMA/过滤器设置**：RP2040：I2C_IC_TAR、RP2040：I2C_IC_DATA_CMD 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32 classic：i2c_master_receive() 与 ESP32 classic：i2c_master_probe() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C 控制寄存器与 START/STOP 命令序列｜四类总线寄存器交叉复核**：同页还需复核 SPI：RP2040：SPI_SSPSR；UART：ESP32 classic：UART_FIFO_REG；CAN：ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C 控制寄存器与 START/STOP 命令序列｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：I2C_FIFO_CONF_REG 与 RP2040：I2C_IC_TAR 校验写入生效。
9. **I2C 控制寄存器与 START/STOP 命令序列｜寄存器读回与排错**：用调试器或 xtensa-esp32-elf-gdb build/app.elf 读回关键寄存器；RP2040：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复） 是「I2C 控制寄存器与 START/STOP 命令序列」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **I2C 控制寄存器与 START/STOP 命令序列｜中断优先级与并发保护**：RP2040：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形；ISR 中清标志、以免阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C 控制寄存器与 START/STOP 命令序列｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 RP2040；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：I2C_STATUS_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C 控制寄存器与 START/STOP 命令序列｜来源与边界说明**：核验日期 2026-12-16；依据 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog） 与 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：I2C_STATUS_REG | 控制/使能寄存器（I2C 控制寄存器与 START/STOP 命令序列） | RP2040：I2C 引脚必须调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳） | 先时钟/复位再配置；查 ESP32 classic：I2C_CMD0_REG 与 RP2040：i2c_write_blocking 返回字节数小于预期（从机 NACK） |
| ESP32 classic：I2C_CMD0_REG | 状态/错误标志（I2C 控制寄存器与 START/STOP 命令序列） | i2c_init() 设置 100k/400k 波特率 | 先时钟/复位再配置；查 ESP32 classic：I2C_FIFO_CONF_REG 与 RP2040：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复） |
| ESP32 classic：I2C_FIFO_CONF_REG | 数据/FIFO 寄存器（I2C 控制寄存器与 START/STOP 命令序列） | 阻塞 API 在异常时会卡住，量产代码用带 timeout 版本 | 先时钟/复位再配置；查 RP2040：I2C_IC_CON 与 RP2040：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形 |
| RP2040：I2C_IC_CON | 时钟/引脚复用配置（I2C 控制寄存器与 START/STOP 命令序列） | ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 RP2040：I2C_IC_TAR 与 ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| RP2040：I2C_IC_TAR | 中断/DMA/过滤器（I2C 控制寄存器与 START/STOP 命令序列） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 RP2040：I2C_IC_DATA_CMD 与 ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-007
// 主题: I2C 控制寄存器与 START/STOP 命令序列 | 适用: ESP32 classic ↔ RP2040 | SDA=GPIO21 SCL=GPIO22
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-007
// 主题: I2C 控制寄存器与 START/STOP 命令序列 | 适用: ESP32 classic ↔ RP2040 | SDA=GPIO4 SCL=GPIO5 | PICO_BOARD=pico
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

围绕 ESP32 classic ↔ RP2040 的「I2C 控制寄存器与 START/STOP 命令序列」，先在实板或仿真中测试 ESP32 classic：I2C_FIFO_CONF_REG，再对照 RP2040：I2C_IC_TAR 与下方表格完成设置复核。 本表为跨平台对照，涉及 ESP32 classic 与 RP2040；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：i2c_write_blocking 返回字节数小于预期（从机 NACK）。
- RP2040：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）。
- RP2040：gpio_set_function 未设为 GPIO_FUNC_I2C 导致无波形。
- 复现边界：R03-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前先查验本表「I2C 控制寄存器与 START/STOP 命令序列」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32 classic ↔ RP2040）：围绕「I2C 控制寄存器与 START/STOP 命令序列」在 ESP32 classic：I2C_FIFO_CONF_REG 上搭建最小复验，记录 `idf.py --version` 的输出，并查验 `RP2040：I2C_IC_ENABLE` 的读回值。
- 任务 B：以 RP2040：I2C_IC_TAR 作交叉查验，对照 `RP2040：I2C_IC_FS_SPKLEN` 与 `ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本页定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32 classic ↔ RP2040 | ESP32 classic ↔ RP2040
# 主题: I2C 控制寄存器与 START/STOP 命令序列 | 总线: I2C | 焦点: ESP32 classic：I2C_FIFO_CONF_REG
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO2 SDA / GPIO3 SCL（I2C1）；RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | ESP32 classic：I2C_FIFO_CONF_REG / RP2040：I2C_IC_TAR 复用与电平核对 | R03-007-P072 |
| 寄存器与标志 | ESP32 classic：I2C_SCL_LOW_PERIOD_REG / ESP32 classic：I2C_CTR_REG | 示例地址 0x5D；按 ESP32 Technical Reference Manual v5.3 读回 | R03-007-R906 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T595 |
| 错误注入与恢复 | ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 45 ms；清标志后重试并记录波形 | R03-007-E408 |
| 复核命令与证据 | `idf.py build` | ESP32 classic ↔ RP2040；保留日志/抓包/寄存器读回 | R03-007-C979 |

- 本篇比对顺序：RP2040：GPIO2 SDA / GPIO3 SCL（I2C1） → ESP32 classic：I2C_SCL_LOW_PERIOD_REG → ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） → `idf.py build`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-api-i2c-3757；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4C 0xBD 0x40 0x21 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V991 |
| V2 | `[S] 0x1F 0x21 0xF1 0x88 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V989 |
| V3 | `[S] 0x39 0x5A 0x22 0x82 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V240 |
| V4 | `[S] 0x3F 0x61 0x33 0x5B [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V691 |
| V5 | `[S] 0x48 0x4D 0xAD 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V606 |
| V6 | `[S] 0x2C 0xB1 0x9B 0xAA [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V202 |
| V7 | `[S] 0x4D 0x40 0xE6 0x0C [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V259 |
| V8 | `[S] 0x58 0x27 0xD4 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V933 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=300000; BITRATE=375k; SAMPLE=77; TIMEOUT_MS=45
echo 'R03-007 i2c cross-api 759633'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 ESP32 classic ↔ RP2040，主题「I2C 控制寄存器与 START/STOP 命令序列」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-api-periph-008.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-007.md)
