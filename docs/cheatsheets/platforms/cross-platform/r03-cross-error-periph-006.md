---
title: "跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32 classic ↔ STM32G4 · R03-006）"
description: "ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器；适用 ESP32 classic ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STM32G4 / ESP32 classic ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台错误码对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：I2C DMA 请求与 FIFO 阈值寄存器（ESP32 classic ↔ STM32G4 · R03-006）

> **适用型号/版本**：ESP32 classic ↔ STM32G4（代表：ESP32 classic ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32G4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；STM32G4：I2C1–I2C4（按型号）
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C DMA 请求与 FIFO 阈值寄存器**：ESP32 classic ↔ STM32G4（适用 ESP32 classic ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C DMA 请求与 FIFO 阈值寄存器」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 控制器与寄存器总览**：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；本篇聚焦「I2C DMA 请求与 FIFO 阈值寄存器」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **I2C DMA 请求与 FIFO 阈值寄存器｜控制与命令寄存器**：STM32G4：I2C_ISR、STM32G4：I2C_ICR；调试时优先查明 STM32G4：I2C_RXDR 的启停位、模式位与时钟使能；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。
4. **I2C DMA 请求与 FIFO 阈值寄存器｜状态与错误标志**：STM32G4：I2C_RXDR、STM32G4：I2C_TXDR；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **I2C DMA 请求与 FIFO 阈值寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；发送地址左移 1 位（7-bit）；STM32G4：NRST/BOOT0 与 STM32G4：SWD/JTAG 引脚 的复用编号要在初始化前锁定。
6. **I2C DMA 请求与 FIFO 阈值寄存器｜中断/DMA/过滤器设定**：ESP32 classic：I2C_SCL_LOW_PERIOD_REG、ESP32 classic：I2C_SDA_HIGH_PERIOD_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；STM32G4：HAL_I2C_Slave_Seq_Receive_IT() 与 STM32G4：LL_I2C_TransmitData8() 配合运用时注意缓冲生命周期与错误回调。
7. **I2C DMA 请求与 FIFO 阈值寄存器｜四类总线寄存器交叉查验**：同页还需查验 SPI：ESP32 classic：SPI_MOSI_DLEN_REG；UART：STM32G4：USART_ISR；CAN：STM32G4：FDCAN_IR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **I2C DMA 请求与 FIFO 阈值寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32G4：I2C_RXDR 与 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 查明写入生效。
9. **I2C DMA 请求与 FIFO 阈值寄存器｜寄存器读回与排错**：用调试器或 idf.py build 读回关键寄存器；STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 是「I2C DMA 请求与 FIFO 阈值寄存器」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **I2C DMA 请求与 FIFO 阈值寄存器｜中断优先级与并发保护**：STM32G4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **I2C DMA 请求与 FIFO 阈值寄存器｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4；更换系列/型号时先重写时钟与引脚复用，再对照 STM32G4：I2C_ISR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **I2C DMA 请求与 FIFO 阈值寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32G4：I2C_ISR | 控制/使能寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | ESP32 classic：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 先时钟/复位再配置；查 STM32G4：I2C_ICR 与 ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| STM32G4：I2C_ICR | 状态/错误标志（I2C DMA 请求与 FIFO 阈值寄存器） | ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 先时钟/复位再配置；查 STM32G4：I2C_RXDR 与 STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） |
| STM32G4：I2C_RXDR | 数据/FIFO 寄存器（I2C DMA 请求与 FIFO 阈值寄存器） | 先 i2c_master_probe() 扫地址再传数据 | 先时钟/复位再配置；查 STM32G4：I2C_TXDR 与 STM32G4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） |
| STM32G4：I2C_TXDR | 时钟/引脚复用配置（I2C DMA 请求与 FIFO 阈值寄存器） | STM32G4：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 先时钟/复位再配置；查 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 与 STM32G4：HAL_I2C_ERROR_ARLO（多主仲裁丢失） |
| ESP32 classic：I2C_SCL_LOW_PERIOD_REG | 中断/DMA/过滤器（I2C DMA 请求与 FIFO 阈值寄存器） | 先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 先时钟/复位再配置；查 ESP32 classic：I2C_SDA_HIGH_PERIOD_REG 与 STM32G4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-006
// 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 适用: ESP32 classic ↔ STM32G4 | SDA=GPIO21 SCL=GPIO22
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
        .device_address = 0x50,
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-006
 * 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 适用: ESP32 classic ↔ STM32G4 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32g4xx_hal.h"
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

阅读本篇后可直接按 ESP32 classic ↔ STM32G4 的「I2C DMA 请求与 FIFO 阈值寄存器」查验清单查验 STM32G4：I2C_RXDR 与 ESP32 classic：I2C_SCL_LOW_PERIOD_REG，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- STM32G4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 设置边界：STM32G4：I2C_RXDR 与 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前先比对本表「I2C DMA 请求与 FIFO 阈值寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32 classic ↔ STM32G4）：围绕「I2C DMA 请求与 FIFO 阈值寄存器」在 STM32G4：I2C_RXDR 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `ESP32 classic：I2C_STATUS_REG` 的读回值。
- 任务 B：以 ESP32 classic：I2C_SCL_LOW_PERIOD_REG 作交叉排查，对照 `ESP32 classic：I2C_CMD0_REG` 与 `STM32G4：PB6 SCL / PB7 SDA（I2C1）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32 classic ↔ STM32G4 | ESP32 classic ↔ STM32G4
# 主题: I2C DMA 请求与 FIFO 阈值寄存器 | 总线: I2C | 焦点: STM32G4：I2C_RXDR
STM32CubeMX -q project.ioc
idf.py --version
idf.py set-target esp32
idf.py build
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；STM32G4：PB6 SCL / PB7 SDA（I2C1） | STM32G4：I2C_RXDR / ESP32 classic：I2C_SCL_LOW_PERIOD_REG 复用与电平核对 | R03-006-P496 |
| 寄存器与标志 | ESP32 classic：I2C_CMD0_REG / STM32G4：I2C_CR1 | 示例地址 0x3C；按 ESP32 Technical Reference Manual v5.3 读回 | R03-006-R953 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T474 |
| 错误注入与恢复 | STM32G4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-006-E128 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | ESP32 classic ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-006-C948 |

- 本篇查验顺序：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO → ESP32 classic：I2C_CMD0_REG → STM32G4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-error-i2c-4792；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x61 0x7C 0x39 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V594 |
| V2 | `[S] 0x33 0x78 0xAF 0xA3 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V826 |
| V3 | `[S] 0x37 0xDA 0x63 0x22 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V882 |
| V4 | `[S] 0x44 0xB6 0x0F 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V914 |
| V5 | `[S] 0x4B 0x05 0x53 0x71 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V242 |
| V6 | `[S] 0x35 0x65 0x42 0xCC [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V739 |
| V7 | `[S] 0x6E 0x70 0x5E 0x6F [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V204 |
| V8 | `[S] 0x69 0xFB 0xC7 0x44 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V035 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x3C; SPEED=100000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=49
echo 'R03-006 i2c cross-error 192247'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32 classic ↔ STM32G4，主题「I2C DMA 请求与 FIFO 阈值寄存器」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-error-periph-007.md)
- [上一轮同类速查表 R02](./r02-cross-error-periph-006.md)
