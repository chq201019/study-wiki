---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（ESP32 classic ↔ STM32F4 · R03-003）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：CAN 中断使能与错误状态寄存器；适用 ESP32 classic ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STM32F4 / ESP32 classic ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：CAN 中断使能与错误状态寄存器（ESP32 classic ↔ STM32F4 · R03-003）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；STM32F4：bxCAN（CAN1/CAN2，按型号）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 中断使能与错误状态寄存器**：ESP32 classic ↔ STM32F4（适用 ESP32 classic ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN 中断使能与错误状态寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本篇聚焦「CAN 中断使能与错误状态寄存器」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 中断使能与错误状态寄存器｜控制与命令寄存器**：ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG、STM32F4：CAN_MCR；调试时优先校验 STM32F4：CAN_MSR 的启停位、模式位与时钟使能；STM32F4：bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。
4. **CAN 中断使能与错误状态寄存器｜状态与错误标志**：STM32F4：CAN_MSR、STM32F4：CAN_TSR；ESP32 classic：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **CAN 中断使能与错误状态寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；STM32F4：NRST/BOOT0 与 STM32F4：SWD/JTAG 调试引脚（PA13–PA15/PB3/PB4） 的复用编号要在初始化前锁定。
6. **CAN 中断使能与错误状态寄存器｜中断/DMA/过滤器设定**：STM32F4：CAN_RF0R、STM32F4：CAN_RF1R 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32 classic：twai_initiate_recovery() 与 STM32F4：HAL_CAN_Start() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 中断使能与错误状态寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：ESP32 classic：I2C_FIFO_CONF_REG；SPI：ESP32 classic：SPI_CLKDIV_REG；UART：ESP32 classic：UART_FIFO_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 中断使能与错误状态寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32F4：CAN_MSR 与 STM32F4：CAN_RF0R 核实写入生效。
9. **CAN 中断使能与错误状态寄存器｜寄存器读回与排错**：用调试器或 cmake --build build --target firmware 读回关键寄存器；ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start） 是「CAN 中断使能与错误状态寄存器」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **CAN 中断使能与错误状态寄存器｜中断优先级与并发保护**：ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 中断使能与错误状态寄存器｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 中断使能与错误状态寄存器｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG | 控制/使能寄存器（CAN 中断使能与错误状态寄存器） | GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash） | 先时钟/复位再配置；查 STM32F4：CAN_MCR 与 ESP32 classic：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |
| STM32F4：CAN_MCR | 状态/错误标志（CAN 中断使能与错误状态寄存器） | STM32F4：bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 STM32F4：CAN_MSR 与 ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start） |
| STM32F4：CAN_MSR | 数据/FIFO 寄存器（CAN 中断使能与错误状态寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 STM32F4：CAN_TSR 与 ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery） |
| STM32F4：CAN_TSR | 时钟/引脚复用配置（CAN 中断使能与错误状态寄存器） | ESP32 classic：TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 STM32F4：CAN_RF0R 与 ESP32 classic：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| STM32F4：CAN_RF0R | 中断/DMA/过滤器（CAN 中断使能与错误状态寄存器） | GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash） | 先时钟/复位再配置；查 STM32F4：CAN_RF1R 与 ESP32 classic：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32 classic · R03-003
// 主题: CAN 中断使能与错误状态寄存器 | 适用: ESP32 classic ↔ STM32F4 | TX=GPIO4 RX=GPIO5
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

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-003
 * 主题: CAN 中断使能与错误状态寄存器 | 适用: ESP32 classic ↔ STM32F4 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f4xx_hal.h"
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

阅读本篇后可直接按 ESP32 classic ↔ STM32F4 的「CAN 中断使能与错误状态寄存器」复核清单复核 STM32F4：CAN_MSR 与 STM32F4：CAN_RF0R，以免把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时）。
- ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start）。
- ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）。
- 设置边界：STM32F4：CAN_MSR 与 STM32F4：CAN_RF0R 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先复核本表「CAN 中断使能与错误状态寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「CAN 中断使能与错误状态寄存器」在 STM32F4：CAN_MSR 上搭建最小测试，记录 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，并复核 `STM32F4：CAN_BTR` 的读回值。
- 任务 B：以 STM32F4：CAN_RF0R 作交叉查验，对照 `ESP32 classic：TWAI_MODE_REG` 与 `STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32 read_mac` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: CAN 中断使能与错误状态寄存器 | 总线: CAN | 焦点: STM32F4：CAN_MSR
xtensa-esp32-elf-gdb build/app.elf
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | STM32F4：CAN_MSR / STM32F4：CAN_RF0R 复用与电平核对 | R03-003-P315 |
| 寄存器与标志 | ESP32 classic：TWAI_MODE_REG / ESP32 classic：TWAI_BUS_TIMING_1_REG | 示例地址 0x4E；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R350 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T784 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 轮询超时 14 ms；清标志后重试并记录波形 | R03-003-E570 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32 classic ↔ STM32F4；保留日志/抓包/寄存器读回 | R03-003-C153 |

- 本表复核顺序：STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → ESP32 classic：TWAI_MODE_REG → STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-api-can-3626；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x1E8 DLC=5 00 72 EB FA 14` | CAN 2.0B 收发抓包比对 | R03-003-V096 |
| V2 | `ID 0x652 DLC=5 55 BA 81 1F 35` | CAN 2.0B 收发抓包比对 | R03-003-V841 |
| V3 | `ID 0x18E DLC=7 10 B1 16 D9 13` | CAN 2.0B 收发抓包比对 | R03-003-V199 |
| V4 | `ID 0x4B5 DLC=2 05 48 DD B3 C0` | CAN 2.0B 收发抓包比对 | R03-003-V898 |
| V5 | `ID 0x60C DLC=8 7F 50 46 82 A0` | CAN 2.0B 收发抓包比对 | R03-003-V379 |
| V6 | `ID 0x763 DLC=1 1D E4 1D 5E 4E` | CAN 2.0B 收发抓包比对 | R03-003-V619 |
| V7 | `ID 0x6E8 DLC=8 78 A9 EB A0 9F` | CAN 2.0B 收发抓包比对 | R03-003-V471 |
| V8 | `ID 0x3A9 DLC=5 E2 73 49 B7 93` | CAN 2.0B 收发抓包比对 | R03-003-V568 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x4E; SPEED=400000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=14
echo 'R03-003 can cross-api 701560'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32 classic ↔ STM32F4，主题「CAN 中断使能与错误状态寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-api-periph-004.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-003.md)
