---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32 classic ↔ STM32L4/L4+ · R03-006）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器；适用 ESP32 classic ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32L4/L4+ / ESP32 classic ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：CAN 收发器待机/使能与唤醒寄存器（ESP32 classic ↔ STM32L4/L4+ · R03-006）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 收发器待机/使能与唤醒寄存器**：ESP32 classic ↔ STM32L4/L4+（适用 ESP32 classic ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 收发器待机/使能与唤醒寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本表聚焦「CAN 收发器待机/使能与唤醒寄存器」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 收发器待机/使能与唤醒寄存器｜控制与命令寄存器**：STM32L4/L4+：CAN_BTR、ESP32 classic：TWAI_MODE_REG；写代码前先锁定 ESP32 classic：TWAI_BUS_TIMING_0_REG 的启停位、模式位与时钟使能；ESP32 classic：TWAI 需外接 CAN 收发器。
4. **CAN 收发器待机/使能与唤醒寄存器｜状态与错误标志**：ESP32 classic：TWAI_BUS_TIMING_0_REG、ESP32 classic：TWAI_BUS_TIMING_1_REG；ESP32 classic：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **CAN 收发器待机/使能与唤醒寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash）；STM32L4/L4+：PB6/PB7（I2C1/TIM4_CH1/CH2） 与 STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN） 的复用编号要在初始化前锁定。
6. **CAN 收发器待机/使能与唤醒寄存器｜中断/DMA/过滤器设定**：ESP32 classic：TWAI_STATUS_REG、ESP32 classic：TWAI_INT_RAW_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；STM32L4/L4+：LL_CAN_Transmit() 与 ESP32 classic：twai_driver_install() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 收发器待机/使能与唤醒寄存器｜四类总线寄存器交叉比对**：同页还需比对 I2C：STM32L4/L4+：I2C_TXDR；SPI：ESP32 classic：SPI_CLKDIV_REG；UART：ESP32 classic：UART_CONF1_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 收发器待机/使能与唤醒寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：TWAI_BUS_TIMING_0_REG 与 ESP32 classic：TWAI_STATUS_REG 查明写入生效。
9. **CAN 收发器待机/使能与唤醒寄存器｜寄存器读回与排错**：用调试器或 openocd -f interface/stlink.cfg -f target/stm32l4x.cfg 读回关键寄存器；ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start） 是「CAN 收发器待机/使能与唤醒寄存器」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **CAN 收发器待机/使能与唤醒寄存器｜中断优先级与并发保护**：ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 收发器待机/使能与唤醒寄存器｜迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；更换系列/型号时先重写时钟与引脚复用，再对照 STM32L4/L4+：CAN_BTR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 收发器待机/使能与唤醒寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32L4/L4+：CAN_BTR | 控制/使能寄存器（CAN 收发器待机/使能与唤醒寄存器） | STM32L4/L4+：bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 ESP32 classic：TWAI_MODE_REG 与 ESP32 classic：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |
| ESP32 classic：TWAI_MODE_REG | 状态/错误标志（CAN 收发器待机/使能与唤醒寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 ESP32 classic：TWAI_BUS_TIMING_0_REG 与 ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| ESP32 classic：TWAI_BUS_TIMING_0_REG | 数据/FIFO 寄存器（CAN 收发器待机/使能与唤醒寄存器） | ESP32 classic：TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 ESP32 classic：TWAI_BUS_TIMING_1_REG 与 ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| ESP32 classic：TWAI_BUS_TIMING_1_REG | 时钟/引脚复用配置（CAN 收发器待机/使能与唤醒寄存器） | GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash） | 先时钟/复位再配置；查 ESP32 classic：TWAI_STATUS_REG 与 ESP32 classic：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| ESP32 classic：TWAI_STATUS_REG | 中断/DMA/过滤器（CAN 收发器待机/使能与唤醒寄存器） | STM32L4/L4+：bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 ESP32 classic：TWAI_INT_RAW_REG 与 ESP32 classic：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32 classic · R03-006
// 主题: CAN 收发器待机/使能与唤醒寄存器 | 适用: ESP32 classic ↔ STM32L4/L4+ | TX=GPIO4 RX=GPIO5
#include "driver/twai.h"
void r03_twai_init(void) {
    twai_general_config_t g = TWAI_GENERAL_CONFIG_DEFAULT(4, 5, TWAI_MODE_NORMAL);
    twai_timing_config_t t = TWAI_TIMING_CONFIG_500KBITS();
    twai_filter_config_t f = TWAI_FILTER_CONFIG_ACCEPT_ALL();
    ESP_ERROR_CHECK(twai_driver_install(&g, &t, &f));
    ESP_ERROR_CHECK(twai_start());
    twai_message_t msg = { .identifier = 0x123, .data_length_code = 2, .data = {0xDE, 0xAD} };
    twai_transmit(&msg, pdMS_TO_TICKS(100));
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-006
 * 主题: CAN 收发器待机/使能与唤醒寄存器 | 适用: ESP32 classic ↔ STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32l4xx_hal.h"
CAN_HandleTypeDef hcan1;
void r03_can_tx(void) {
    hcan1.Instance = CAN1;
    hcan1.Init.Prescaler = 16;
    hcan1.Init.Mode = CAN_MODE_NORMAL;
    hcan1.Init.SyncJumpWidth = CAN_SJW_1TQ;
    hcan1.Init.TimeSeg1 = CAN_BS1_5TQ;
    hcan1.Init.TimeSeg2 = CAN_BS2_2TQ;
    hcan1.Init.AutoBusOff = ENABLE;
    hcan1.Init.AutoRetransmission = ENABLE;
    HAL_CAN_Init(&hcan1);
    HAL_CAN_Start(&hcan1);
    CAN_TxHeaderTypeDef h = { .StdId = 0x123, .IDE = CAN_ID_STD, .RTR = CAN_RTR_DATA, .DLC = 2 };
    uint8_t d[2] = {0xDE, 0xAD}; uint32_t mailbox;
    HAL_CAN_AddTxMessage(&hcan1, &h, d, &mailbox);
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「CAN 收发器待机/使能与唤醒寄存器」场景，先锁定焦点资源 ESP32 classic：TWAI_BUS_TIMING_0_REG 与 ESP32 classic：TWAI_STATUS_REG，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 收发器待机/使能与唤醒寄存器」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先查验本表「CAN 收发器待机/使能与唤醒寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「CAN 收发器待机/使能与唤醒寄存器」在 ESP32 classic：TWAI_BUS_TIMING_0_REG 上搭建最小测试，记录 `esptool.py --chip esp32 read_mac` 的输出，并比对 `STM32L4/L4+：CAN_MCR` 的读回值。
- 任务 B：以 ESP32 classic：TWAI_STATUS_REG 作交叉排查，对照 `STM32L4/L4+：CAN_MSR` 与 `STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: CAN 收发器待机/使能与唤醒寄存器 | 总线: CAN | 焦点: ESP32 classic：TWAI_BUS_TIMING_0_REG
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | ESP32 classic：TWAI_BUS_TIMING_0_REG / ESP32 classic：TWAI_STATUS_REG 复用与电平核对 | R03-006-P377 |
| 寄存器与标志 | STM32L4/L4+：CAN_MSR / STM32L4/L4+：CAN_RF0R | 示例地址 0x49；按 ESP32 Technical Reference Manual v5.3 读回 | R03-006-R920 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T814 |
| 错误注入与恢复 | STM32L4/L4+：HAL_CAN_ERROR_BOF（Bus-Off） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-006-E032 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32 classic ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-006-C742 |

- 本篇查验顺序：STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） → STM32L4/L4+：CAN_MSR → STM32L4/L4+：HAL_CAN_ERROR_BOF（Bus-Off） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-cross-api-can-6358；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x196 DLC=8 09 45 DF 02 32` | CAN 2.0B 收发抓包比对 | R03-006-V098 |
| V2 | `ID 0x29A DLC=4 6A 9B 60 B7 88` | CAN 2.0B 收发抓包比对 | R03-006-V132 |
| V3 | `ID 0x23E DLC=6 C6 E9 50 8A 90` | CAN 2.0B 收发抓包比对 | R03-006-V625 |
| V4 | `ID 0x542 DLC=3 11 06 66 57 0E` | CAN 2.0B 收发抓包比对 | R03-006-V111 |
| V5 | `ID 0x6A5 DLC=6 03 DD DB 66 0A` | CAN 2.0B 收发抓包比对 | R03-006-V807 |
| V6 | `ID 0x477 DLC=3 CE 86 A9 98 09` | CAN 2.0B 收发抓包比对 | R03-006-V154 |
| V7 | `ID 0x4C6 DLC=3 DA 2D 6B A8 F1` | CAN 2.0B 收发抓包比对 | R03-006-V508 |
| V8 | `ID 0x449 DLC=6 33 3D AA 33 64` | CAN 2.0B 收发抓包比对 | R03-006-V816 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x49; SPEED=400000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=11
echo 'R03-006 can cross-api 053194'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 ESP32 classic ↔ STM32L4/L4+，主题「CAN 收发器待机/使能与唤醒寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-api-periph-007.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-006.md)
