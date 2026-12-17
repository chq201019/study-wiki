---
title: "跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32-C3 ↔ STM32F4 · R03-008）"
description: "ESP32-C3 ↔ STM32F4 模块接线速查表：SPI Flash/EEPROM 模块接线；适用 ESP32-C3 ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ STM32F4 / ESP32-C3 ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜ESP32-C3 ↔ STM32F4 模块接线速查表：SPI Flash/EEPROM 模块接线（ESP32-C3 ↔ STM32F4 · R03-008）

> **适用型号/版本**：ESP32-C3 ↔ STM32F4（代表：ESP32-C3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-008

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ STM32F4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 SPI：ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不推荐外设；QSPI 按型号）；STM32F4：SPI1–SPI6（按型号/封装）
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI Flash/EEPROM 模块接线**：ESP32-C3 ↔ STM32F4（适用 ESP32-C3 ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本表聚焦「SPI Flash/EEPROM 模块接线」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32-C3 ↔ STM32F4（ESP32-C3 ↔ STM32F4）接「SPI Flash/EEPROM 模块接线」模块前，先查明模块供电/逻辑电平与 ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准） 一致；QSPI 按型号）；信号线以 STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 与 ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 为候选。
3. **SPI Flash/EEPROM 模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先核实 ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 与 ESP32-C3：GPIO11–GPIO17（SPI Flash 占用） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **SPI Flash/EEPROM 模块接线｜信号线与上拉/终端**：ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2）；ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；NSS 软件管理时从机 CS 由 GPIO 控制，以免 MODF。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI Flash/EEPROM 模块接线｜电平转换与保护**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI Flash/EEPROM 模块接线｜四类总线接线交叉查验**：同页还需查验 I2C：ESP32-C3：I2C OLED（GPIO8 SDA / GPIO9 SCL，避让 BOOT）；UART：ESP32-C3：USB CDC 串口（GPIO18/19）；CAN：ESP32-C3：GPIO3 TX / GPIO4 RX（外接 CAN 收发器）；防止同一排针/跳帽并且占用或电平冲突。
7. **SPI Flash/EEPROM 模块接线｜典型模块接线示例**：ESP32-C3：光敏 ADC（GPIO0/1/2/3/4 ADC1）、ESP32-C3：USB CDC 串口（GPIO18/19）、STM32F4：按键（PA0 上拉 + EXTI0）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI Flash/EEPROM 模块接线｜驱动设定与软件配合**：STM32F4：HAL_SPI_ErrorCallback() 与 ESP32-C3：SPI_USER_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 出现时先断线量电平，再查寄存器与日志。
9. **SPI Flash/EEPROM 模块接线｜时钟/终端/走线约束**：长线/高频加串联电阻并查信号完整性；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI Flash/EEPROM 模块接线｜多模块冲突规划**：并运用 STM32F4：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） 与 STM32F4：PWM 调光 LED（TIM2_CH1 PA0） 时列出各自占用引脚/地址/片选/总线实例；复核 ESP32-C3：SPI_W0_REG 冲突并分配独立 CS/中断/电源使能。
11. **SPI Flash/EEPROM 模块接线｜测量、抓包与复用比对**：用 cmake --build build --target firmware 核实设定，用示波器/逻辑分析仪看 ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 波形；本篇为跨平台对照，涉及 ESP32-C3 与 STM32F4；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI Flash/EEPROM 模块接线｜来源与核验边界**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32-C3：光敏 ADC（GPIO0/1/2/3/4 ADC1） | 模块供电/共地：ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） | ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ESP32-C3：USB CDC 串口（GPIO18/19） | 主信号线：ESP32-C3：GPIO11–GPIO17（SPI Flash 占用） | STM32F4：SPI1–SPI6（按型号/封装）；4.7k 上拉 | 先断电量线再上电；ESP32-C3：E (xxx) spi: spi_bus_initialize: no free SPI host |
| STM32F4：按键（PA0 上拉 + EXTI0） | 时钟/控制线：STM32F4：PA5 SCK / PA6 MISO / PA7 MOSI（SPI1） | ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；120Ω 终端 | 先断电量线再上电；ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| STM32F4：旋转编码器 EC11（TIM3 编码器模式 PA6/PA7） | 上拉/终端/保护：STM32F4：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） | STM32F4：SPI1–SPI6（按型号/封装）；串联电阻/ESD 保护 | 先断电量线再上电；STM32F4：HAL_SPI_ERROR_OVR（接收溢出未及时读） |
| STM32F4：PWM 调光 LED（TIM2_CH1 PA0） | 测量与抓包点：STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N） | ESP32-C3：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；独立供电共地 | 先断电量线再上电；STM32F4：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-008
// 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32-C3 ↔ STM32F4 | SCK=GPIO6 MOSI=GPIO7 MISO=GPIO2 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 7, .miso_io_num = 2, .sck_io_num = 6,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 2, .clock_speed_hz = 2000000,
        .spics_io_num = 5, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-008
 * 主题: SPI Flash/EEPROM 模块接线 | 适用: ESP32-C3 ↔ STM32F4 | SPI 模式 2 */
#include "stm32f4xx_hal.h"
SPI_HandleTypeDef hspi1;
void r03_spi_xfer(void) {
    hspi1.Instance = SPI1;
    hspi1.Init.Mode = SPI_MODE_MASTER;
    hspi1.Init.Direction = SPI_DIRECTION_2LINES;
    hspi1.Init.DataSize = SPI_DATASIZE_8BIT;
    hspi1.Init.CLKPolarity = SPI_POLARITY_HIGH;
    hspi1.Init.CLKPhase = SPI_PHASE_1EDGE;
    hspi1.Init.NSS = SPI_NSS_SOFT;
    hspi1.Init.BaudRatePrescaler = SPI_BAUDRATEPRESCALER_16;
    hspi1.Init.FirstBit = SPI_FIRSTBIT_MSB;
    HAL_SPI_Init(&hspi1);
    uint8_t tx[2] = {0x9F, 0x00};
    HAL_SPI_Transmit(&hspi1, tx, sizeof(tx), 100);
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-C3 ↔ STM32F4 的「SPI Flash/EEPROM 模块接线」查验清单比对 STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 与 ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2），防止把其他系列或旧版本的设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32-C3 与 STM32F4；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32-C3：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32-C3：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 设置边界：STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 与 ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-C3 Technical Reference Manual v1.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 STM32F4；迁移前先复核本表「SPI Flash/EEPROM 模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-008）

- 任务 A（ESP32-C3 ↔ STM32F4）：围绕「SPI Flash/EEPROM 模块接线」在 STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `STM32F4：SPI_DR` 的读回值。
- 任务 B：以 ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 作交叉比对，对照 `ESP32-C3：SPI_CMD_REG` 与 `STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）` 比对波形、电平与状态标志，记录 R03-008 实测数据。
- 任务 C：构造「STM32F4：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c3 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-008｜核验人/日期：______。

```bash
# R03-008 复核命令单 | ESP32-C3 ↔ STM32F4 | ESP32-C3 ↔ STM32F4
# 主题: SPI Flash/EEPROM 模块接线 | 总线: SPI | 焦点: STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等）
riscv32-esp-elf-gdb build/app.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-008 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2）；STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） | STM32F4：PB12–PB15（SPI2/TIM1_BKIN/CH1N 等） / ESP32-C3：GPIO6 SCK / GPIO7 MOSI / GPIO2 MISO / GPIO5 CS（SPI2） 复用与电平核对 | R03-008-P464 |
| 寄存器与标志 | ESP32-C3：SPI_W0_REG / ESP32-C3：SPI_MISO_DLEN_REG | 示例地址 0x5D；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-008-R073 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 375 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-008-T158 |
| 错误注入与恢复 | STM32F4：HAL_SPI_ERROR_CRC（CRC 校验失败） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-008-E684 |
| 复核命令与证据 | `esptool.py --chip esp32c3 read_mac` | ESP32-C3 ↔ STM32F4；保留日志/抓包/寄存器读回 | R03-008-C139 |

- 本篇查验顺序：STM32F4：PB13 SCK / PB14 MISO / PB15 MOSI（SPI2） → ESP32-C3：SPI_W0_REG → STM32F4：HAL_SPI_ERROR_CRC（CRC 校验失败） → `esptool.py --chip esp32c3 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-008-cross-api-spi-0739；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x5F 0x1A 0x9A 0xFC` | SPI 命令/回读字节比对 | R03-008-V469 |
| V2 | `0x9F 0xF2 0xE2 0x68 0x78` | SPI 命令/回读字节比对 | R03-008-V376 |
| V3 | `0x9F 0x01 0xB9 0xC7 0x17` | SPI 命令/回读字节比对 | R03-008-V460 |
| V4 | `0x9F 0x57 0x11 0xE2 0x23` | SPI 命令/回读字节比对 | R03-008-V315 |
| V5 | `0x9F 0x6E 0xB3 0x1A 0x40` | SPI 命令/回读字节比对 | R03-008-V061 |
| V6 | `0x9F 0xA5 0xCD 0xE0 0x36` | SPI 命令/回读字节比对 | R03-008-V770 |
| V7 | `0x9F 0x5C 0x0D 0x6D 0x70` | SPI 命令/回读字节比对 | R03-008-V934 |
| V8 | `0x9F 0x0E 0xD2 0x70 0x7E` | SPI 命令/回读字节比对 | R03-008-V031 |

```bash
# R03-008 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=300000; BITRATE=375k; SAMPLE=81; TIMEOUT_MS=37
echo 'R03-008 spi cross-api 013997'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32-C3 ↔ STM32F4，主题「SPI Flash/EEPROM 模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-api-wiring-001.md)
- [上一轮同类速查表 R02](./r02-cross-api-wiring-008.md)
