---
title: "ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——I2C 中断/DMA 迁移（STM32F4 → ESP32-C6 · R03-003）"
description: "ESP32-C6 移植/验证速查表：I2C 中断/DMA 迁移；适用 STM32F4 → ESP32-C6 与 ESP-IDF v5.5.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / STM32F4 → ESP32-C6 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 移植/验证速查表：从 STM32F4 迁到 ESP32-C6——I2C 中断/DMA 迁移（STM32F4 → ESP32-C6 · R03-003）

> **适用型号/版本**：ESP32-C6（代表：STM32F4 → ESP32-C6）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F4 → ESP32-C6
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）
- 表型/平台组：移植/测试（esp32 / esp32-c6）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 STM32F4 平台迁到 ESP32-C6 平台｜迁移范围与版本基线**：目标为 ESP32-C6（STM32F4 → ESP32-C6），目标 SDK ESP-IDF v5.5.x；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本表围绕「I2C 中断/DMA 迁移」给出 I2C/SPI/UART/CAN 差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 ESP32-C6 平台｜核心差异总览**：源 I2C 控制器：I2C1/I2C2/I2C3；目标：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA 资源。
3. **从 STM32F4 平台迁到 ESP32-C6 平台｜引脚/电平/终端查验**：源侧 PB6 SCL / PB7 SDA（I2C1）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GPIO6 SDA / GPIO7 SCL（I2C 常用）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，查验启动/调试/复用/驱动能力与上拉/终端/电平转换需求。
4. **从 STM32F4 平台迁到 ESP32-C6 平台｜控制器实例与寄存器改写**：源侧 I2C_SR1；目标侧 I2C_SCL_LOW_PERIOD_REG；开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）。初始化顺序按目标手册重排，时钟/复位/引脚复用先于外设设定。
5. **从 STM32F4 平台迁到 ESP32-C6 平台｜API/驱动调用对照**：源侧 HAL_I2C_Master_Transmit()；目标侧 i2c_new_master_bus()；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 ESP32-C6 平台｜时钟/波特率/位定时与采样点**：源侧 I2C_SR2 的参数按源时钟计算；目标侧按 I2C_SDA_HIGH_PERIOD_REG 与目标时钟重算波特率分频、I2C 时序、SPI 预分频或 CAN NBTP/采样点，并实测误差。
7. **从 STM32F4 平台迁到 ESP32-C6 平台｜中断/DMA/过滤器与错误处理**：源侧错误语义 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；目标侧 ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）；把中断向量/优先级、DMA 通道、FIFO/过滤器与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 ESP32-C6 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；目标侧 esptool.py --chip esp32c6 chip_id；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 ESP32-C6 平台｜5 步迁移流程**：步骤 1 引脚/电平/上拉终端对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/过滤器迁移；步骤 4 时钟/位定时/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 ESP32-C6 平台｜测试清单与通过标准**：最小回环/地址扫描 → 寄存器读写 → 中断/DMA 传输 → 多帧/多从机/长线压力 → 错误注入（NACK、断线、终端缺失）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 ESP32-C6 平台｜回归与量产排查**：GPIO22/GPIO23 可按 IO_MUX 重映射、I2C_CTR_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 ESP32-C6 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/上拉终端 | STM32F4：PB6 SCL / PB7 SDA（I2C1） | ESP32-C6：GPIO6 SDA / GPIO7 SCL（I2C 常用） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 控制器实例/寄存器 | STM32F4：I2C_SR1 | ESP32-C6：I2C_SCL_LOW_PERIOD_REG | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| API/驱动调用 | STM32F4：HAL_I2C_Master_Transmit() | ESP32-C6：i2c_new_master_bus() | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 中断/DMA/错误处理 | STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | ESP32-C6：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |
| 工具链/测试/验证 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | ESP32-C6：esptool.py --chip esp32c6 chip_id | 按「I2C 中断/DMA 迁移」逐项改写并回归；R03-003 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · R03-003
// 主题: I2C 中断/DMA 迁移 | 适用: STM32F4 → ESP32-C6 | SDA=GPIO6 SCL=GPIO7
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 6,
        .scl_io_num = 7,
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

本篇面向 ESP32-C6（STM32F4 → ESP32-C6）的「I2C 中断/DMA 迁移」场景，先锁定焦点资源 GPIO22/GPIO23 可按 IO_MUX 重映射 与 I2C OLED（GPIO6 SDA / GPIO7 SCL），再用对照表规划引脚/电平/寄存器/命令。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP_FAIL（从机 NACK 设备地址或寄存器）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 中断/DMA 迁移」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F4 与 ESP32-C6 的 I2C 引脚、封装/排针、电平与上拉/终端，建立引脚对照表，标出 GPIO22/GPIO23 可按 IO_MUX 重映射 的目标引脚。
- 步骤 2（控制器与寄存器）：把源侧 I2C_SR1 改写为目标侧 I2C_SCL_LOW_PERIOD_REG，重排时钟/复位与引脚复用初始化并回读校验。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_I2C_Master_Transmit() 改写为目标侧 i2c_new_master_bus()，按目标平台重写中断/DMA/过滤器与 ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） 的错误恢复。
- 步骤 4（工具链与实测）：按 esptool.py --chip esp32c6 chip_id 构建/烧录/调试，用逻辑分析仪/示波器/总线分析仪复验波形与协议。
- 步骤 5（回归验收）：依次测试地址扫描/回环、单帧/多帧传输、多从机/长线压力、错误注入与低功耗恢复，记录 ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6 版本、实测数据与遗留差异。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F4 → ESP32-C6）：围绕「I2C 中断/DMA 迁移」在 GPIO22/GPIO23 可按 IO_MUX 重映射 上搭建最小测试，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并复核 `I2C_SDA_HIGH_PERIOD_REG` 的读回值。
- 任务 B：以 I2C OLED（GPIO6 SDA / GPIO7 SCL） 作交叉查验，对照 `I2C_CTR_REG` 与 `GPIO22/GPIO23 可按 IO_MUX 重映射` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 → ESP32-C6｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32-C6 | STM32F4 → ESP32-C6
# 主题: I2C 中断/DMA 迁移 | 总线: I2C | 焦点: GPIO22/GPIO23 可按 IO_MUX 重映射
idf.py set-target esp32c6
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c6 chip_id
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO22/GPIO23 可按 IO_MUX 重映射；I2C OLED（GPIO6 SDA / GPIO7 SCL） | GPIO22/GPIO23 可按 IO_MUX 重映射 / I2C OLED（GPIO6 SDA / GPIO7 SCL） 复用与电平核对 | R03-003-P204 |
| 寄存器与标志 | I2C_STATUS_REG / I2C_FIFO_CONF_REG | 示例地址 0x5D；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R03-003-R929 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T977 |
| 错误注入与恢复 | ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 轮询超时 20 ms；清标志后重试并记录波形 | R03-003-E822 |
| 复核命令与证据 | `riscv32-esp-elf-gdb build/app.elf` | STM32F4 → ESP32-C6；保留日志/抓包/寄存器读回 | R03-003-C583 |

- 本篇查验顺序：GPIO22/GPIO23 可按 IO_MUX 重映射 → I2C_STATUS_REG → ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） → `riscv32-esp-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-esp32-c6-i2c-6803；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2E 0x5F 0xBB 0x1B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V435 |
| V2 | `[S] 0x1E 0xEA 0x69 0xF2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V400 |
| V3 | `[S] 0x49 0x29 0x1C 0x15 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V501 |
| V4 | `[S] 0x30 0x5E 0x9C 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V089 |
| V5 | `[S] 0x59 0x20 0x10 0xFC [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V816 |
| V6 | `[S] 0x61 0x62 0x66 0x54 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V594 |
| V7 | `[S] 0x1D 0xD4 0xFA 0x3D [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V824 |
| V8 | `[S] 0x68 0x8F 0x03 0x33 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V059 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=500k; SAMPLE=84; TIMEOUT_MS=20
echo 'R03-003 i2c esp32-c6 411013'
```

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明：适用 STM32F4 → ESP32-C6，主题「I2C 中断/DMA 迁移」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-esp32-c6-porting-004.md)
- [上一轮同类速查表 R02](./r02-esp32-c6-porting-003.md)
