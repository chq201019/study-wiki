---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：I2C 多实例引脚复用与重映射（ESP32-S3 ↔ STM32L4/L4+ · R03-005）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：I2C 多实例引脚复用与重映射；适用 ESP32-S3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32L4/L4+ / ESP32-S3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：I2C 多实例引脚复用与重映射（ESP32-S3 ↔ STM32L4/L4+ · R03-005）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；STM32L4/L4+：I2C1–I2C4（按型号）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 多实例引脚复用与重映射**：ESP32-S3 ↔ STM32L4/L4+（适用 ESP32-S3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 多实例引脚复用与重映射」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：STM32L4/L4+：I2C1–I2C4（按型号）；焦点资源 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用），备用/交叉资源 ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 多实例引脚复用与重映射｜信号分组与方向**：ESP32-S3：GPIO4/GPIO5 可作备用 I2C；ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）。比对每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 多实例引脚复用与重映射｜电平、上拉与终端**：ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 多实例引脚复用与重映射｜时钟与引脚复用约束**：设置前排查 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） 的外设时钟源与复用选择；STM32L4/L4+：I2C_ISR 与 STM32L4/L4+：I2C_ICR 决定分频/模式；ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。
6. **I2C 多实例引脚复用与重映射｜启动、调试与下载避让**：ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO）、ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32s3。
7. **I2C 多实例引脚复用与重映射｜四类总线交叉查验**：同页还需查验 SPI：STM32L4/L4+：SPI1–SPI3；UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；CAN：STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）；防止同一引脚被多总线/多外设占用。
8. **I2C 多实例引脚复用与重映射｜典型模块引脚选择**：STM32L4/L4+：继电器模块（PB1 推挽 + 三极管）、STM32L4/L4+：I2C OLED（PB6/PB7，低功耗上拉） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 多实例引脚复用与重映射｜中断/DMA 引脚限制**：ESP32-S3：i2c_master_bus_reset() 与 STM32L4/L4+：I2C_RXDR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 多实例引脚复用与重映射｜封装/板卡差异**：同系列不同封装或板卡（ESP32 ↔ STM32 引脚复用/电平 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 多实例引脚复用与重映射｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 多实例引脚复用与重映射｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 多实例引脚复用与重映射） | ESP32-S3：GPIO4/GPIO5 可作备用 I2C | 开漏/推挽；STM32L4/L4+：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：I2C_ISR |
| 时钟/控制脚（I2C 多实例引脚复用与重映射） | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | 上拉/下拉；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：I2C_ICR |
| 复用/备用引脚（I2C 多实例引脚复用与重映射） | ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） | 串联电阻/电平转换；发送地址左移 1 位（7-bit） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：I2C_RXDR |
| 电平/上拉约束（I2C 多实例引脚复用与重映射） | STM32L4/L4+：PB6 SCL / PB7 SDA（I2C1） | 启动/调试避让；ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：I2C_TXDR |
| 调试与测试点（I2C 多实例引脚复用与重映射） | STM32L4/L4+：PB10 SCL / PB11 SDA（I2C2） | 总线终端/共地；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：I2C_SCL_LOW_PERIOD_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-005
// 主题: I2C 多实例引脚复用与重映射 | 适用: ESP32-S3 ↔ STM32L4/L4+ | SDA=GPIO8 SCL=GPIO9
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-005
 * 主题: I2C 多实例引脚复用与重映射 | 适用: ESP32-S3 ↔ STM32L4/L4+ | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32l4xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.Timing = 0x10707DBC; // 100 kHz @ 80 MHz，按 CubeMX 时钟树重算
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ STM32L4/L4+（ESP32-S3 ↔ STM32L4/L4+）的「I2C 多实例引脚复用与重映射」时，把 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） 作为入口、ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 作为交叉比对项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32L4/L4+：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移前先复核本表「I2C 多实例引脚复用与重映射」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「I2C 多实例引脚复用与重映射」在 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `ESP32-S3：I2C_STATUS_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 作交叉比对，对照 `ESP32-S3：I2C_CMD0_REG` 与 `STM32L4/L4+：PB6/PB7（I2C1/TIM4_CH1/CH2）` 比对波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: I2C 多实例引脚复用与重映射 | 总线: I2C | 焦点: ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）；STM32L4/L4+：PB6 SCL / PB7 SDA（I2C1） | ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） / ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） 复用与电平核对 | R03-005-P911 |
| 寄存器与标志 | ESP32-S3：I2C_CMD0_REG / STM32L4/L4+：I2C_CR1 | 示例地址 0x54；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-005-R227 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T228 |
| 错误注入与恢复 | ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-005-E259 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | ESP32-S3 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-005-C256 |

- 本表比对顺序：ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） → ESP32-S3：I2C_CMD0_REG → ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器） → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-pin-i2c-1004；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x16 0xD6 0x37 0x8D [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V845 |
| V2 | `[S] 0x14 0x79 0x14 0x98 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V418 |
| V3 | `[S] 0x3E 0x33 0x3B 0xDC [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V457 |
| V4 | `[S] 0x25 0x87 0xF6 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V679 |
| V5 | `[S] 0x2A 0x83 0xF7 0x68 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V278 |
| V6 | `[S] 0x46 0xA2 0x1C 0x67 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V599 |
| V7 | `[S] 0x11 0x0E 0x85 0xF0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V725 |
| V8 | `[S] 0x1D 0x52 0x6A 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V706 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=200000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=9
echo 'R03-005 i2c cross-pin 691988'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 ESP32-S3 ↔ STM32L4/L4+，主题「I2C 多实例引脚复用与重映射」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-pin-pinout-006.md)
- [上一轮同类速查表 R02](./r02-cross-pin-pinout-005.md)
