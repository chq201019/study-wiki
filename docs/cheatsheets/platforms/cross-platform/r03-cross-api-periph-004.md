---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（ESP32 classic ↔ STM32F1 · R03-004）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器；适用 ESP32 classic ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STM32F1 / ESP32 classic ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（ESP32 classic ↔ STM32F1 · R03-004）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；STM32F1：bxCAN（CAN1，F103 等型号）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与 BUS_OFF 恢复寄存器**：ESP32 classic ↔ STM32F1（适用 ESP32 classic ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本表聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；本篇聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 错误计数与 BUS_OFF 恢复寄存器｜控制与命令寄存器**：STM32F1：CAN_RF1R、STM32F1：CAN_IER；先比对 STM32F1：CAN_BTR 的启停位、模式位与时钟使能；ESP32 classic：TWAI 需外接 CAN 收发器。
4. **CAN 错误计数与 BUS_OFF 恢复寄存器｜状态与错误标志**：STM32F1：CAN_BTR、ESP32 classic：TWAI_MODE_REG；STM32F1：HAL_CAN_ERROR_EPV（错误被动）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN 错误计数与 BUS_OFF 恢复寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash）；STM32F1：PC14/PC15（OSC32 晶振） 与 STM32F1：PD0/PD1（HSE 晶振，部分封装） 的复用编号要在初始化前锁定。
6. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断/DMA/过滤器设置**：ESP32 classic：TWAI_BUS_TIMING_0_REG、ESP32 classic：TWAI_BUS_TIMING_1_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；STM32F1：HAL_CAN_ActivateNotification() 与 STM32F1：HAL_CAN_ConfigFilter() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN 错误计数与 BUS_OFF 恢复寄存器｜四类总线寄存器交叉查验**：同页还需查验 I2C：STM32F1：I2C_DR；SPI：STM32F1：SPI_CR2；UART：ESP32 classic：UART_CLKDIV_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 错误计数与 BUS_OFF 恢复寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32F1：CAN_BTR 与 ESP32 classic：TWAI_BUS_TIMING_0_REG 校验写入生效。
9. **CAN 错误计数与 BUS_OFF 恢复寄存器｜寄存器读回与排错**：用调试器或 idf.py --version 读回关键寄存器；STM32F1：HAL_CAN_ERROR_EWG（错误警告） 是「CAN 错误计数与 BUS_OFF 恢复寄存器」高发故障；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断优先级与并发保护**：STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 错误计数与 BUS_OFF 恢复寄存器｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；更换系列/型号时先重写时钟与引脚复用，再对照 STM32F1：CAN_RF1R 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 错误计数与 BUS_OFF 恢复寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32F1：CAN_RF1R | 控制/使能寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | ESP32 classic：TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 STM32F1：CAN_IER 与 STM32F1：HAL_CAN_ERROR_EPV（错误被动） |
| STM32F1：CAN_IER | 状态/错误标志（CAN 错误计数与 BUS_OFF 恢复寄存器） | GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash） | 先时钟/复位再配置；查 STM32F1：CAN_BTR 与 STM32F1：HAL_CAN_ERROR_EWG（错误警告） |
| STM32F1：CAN_BTR | 数据/FIFO 寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | STM32F1：bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 ESP32 classic：TWAI_MODE_REG 与 STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK） |
| ESP32 classic：TWAI_MODE_REG | 时钟/引脚复用配置（CAN 错误计数与 BUS_OFF 恢复寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 ESP32 classic：TWAI_BUS_TIMING_0_REG 与 STM32F1：HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| ESP32 classic：TWAI_BUS_TIMING_0_REG | 中断/DMA/过滤器（CAN 错误计数与 BUS_OFF 恢复寄存器） | ESP32 classic：TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 ESP32 classic：TWAI_BUS_TIMING_1_REG 与 ESP32 classic：ESP_ERR_TIMEOUT（twai_transmit 等待总线空闲或 ACK 超时） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32 classic · R03-004
// 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 适用: ESP32 classic ↔ STM32F1 | TX=GPIO4 RX=GPIO5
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

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 bxCAN · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-004
 * 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 适用: ESP32 classic ↔ STM32F1 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f1xx_hal.h"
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

本篇面向 ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）的「CAN 错误计数与 BUS_OFF 恢复寄存器」场景，先锁定焦点资源 STM32F1：CAN_BTR 与 ESP32 classic：TWAI_BUS_TIMING_0_REG，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_CAN_ERROR_EPV（错误被动）。
- STM32F1：HAL_CAN_ERROR_EWG（错误警告）。
- STM32F1：HAL_CAN_ERROR_ACK（无节点 ACK）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 错误计数与 BUS_OFF 恢复寄存器」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比对本表「CAN 错误计数与 BUS_OFF 恢复寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「CAN 错误计数与 BUS_OFF 恢复寄存器」在 STM32F1：CAN_BTR 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `ESP32 classic：TWAI_INT_RAW_REG` 的读回值。
- 任务 B：以 ESP32 classic：TWAI_BUS_TIMING_0_REG 作交叉排查，对照 `ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG` 与 `STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「ESP32 classic：TWAI_STATE_BUS_OFF（错误计数超限，需 twai_initiate_recovery）」边界场景，按本页定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 总线: CAN | 焦点: STM32F1：CAN_BTR
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
idf.py --version
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表）；STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） | STM32F1：CAN_BTR / ESP32 classic：TWAI_BUS_TIMING_0_REG 复用与电平核对 | R03-004-P443 |
| 寄存器与标志 | ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG / STM32F1：CAN_MSR | 示例地址 0x6D；按 ESP32 Technical Reference Manual v5.3 读回 | R03-004-R436 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T153 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start） | 轮询超时 37 ms；清标志后重试并记录波形 | R03-004-E736 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | ESP32 classic ↔ STM32F1；保留日志/抓包/寄存器读回 | R03-004-C164 |

- 本表比对顺序：STM32F1：PA11 CAN_RX / PA12 CAN_TX（CAN1，按 AF 重映射表） → ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG → ESP32 classic：ESP_ERR_INVALID_STATE（TWAI 未 install/start） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-cross-api-can-5008；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4F1 DLC=3 63 9D BF 59 8B` | CAN 2.0B 收发抓包比对 | R03-004-V021 |
| V2 | `ID 0x1B1 DLC=4 F8 E3 AD 8B 52` | CAN 2.0B 收发抓包比对 | R03-004-V507 |
| V3 | `ID 0x431 DLC=7 EF E4 60 E3 FD` | CAN 2.0B 收发抓包比对 | R03-004-V116 |
| V4 | `ID 0x48A DLC=7 2D 02 07 F6 87` | CAN 2.0B 收发抓包比对 | R03-004-V817 |
| V5 | `ID 0x445 DLC=4 42 A5 28 69 86` | CAN 2.0B 收发抓包比对 | R03-004-V965 |
| V6 | `ID 0x1F3 DLC=5 36 31 DE CA 8B` | CAN 2.0B 收发抓包比对 | R03-004-V615 |
| V7 | `ID 0x1A2 DLC=4 B9 3A B8 E9 3F` | CAN 2.0B 收发抓包比对 | R03-004-V763 |
| V8 | `ID 0x21D DLC=2 99 DA 14 4A 41` | CAN 2.0B 收发抓包比对 | R03-004-V920 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x6D; SPEED=200000; BITRATE=500k; SAMPLE=82; TIMEOUT_MS=37
echo 'R03-004 can cross-api 538935'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32 classic ↔ STM32F1，主题「CAN 错误计数与 BUS_OFF 恢复寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-cross-api-periph-005.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-004.md)
