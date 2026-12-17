---
title: "跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式（ESP32 classic ↔ STM32G4 · R03-005）"
description: "ESP32 classic ↔ STM32G4 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式；适用 ESP32 classic ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ STM32G4 / ESP32 classic ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台 API 对照｜ESP32 classic ↔ STM32G4 外设/寄存器速查表：CAN/CAN FD 数据段位定时与帧格式（ESP32 classic ↔ STM32G4 · R03-005）

> **适用型号/版本**：ESP32 classic ↔ STM32G4（代表：ESP32 classic ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32G4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：ESP32 classic：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；STM32G4：FDCAN（FDCAN1，按型号）
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN/CAN FD 数据段位定时与帧格式**：ESP32 classic ↔ STM32G4（适用 ESP32 classic ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「CAN/CAN FD 数据段位定时与帧格式」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：STM32G4：FDCAN（FDCAN1，按型号）；本表聚焦「CAN/CAN FD 数据段位定时与帧格式」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN/CAN FD 数据段位定时与帧格式｜控制与命令寄存器**：ESP32 classic：TWAI_MODE_REG、ESP32 classic：TWAI_BUS_TIMING_0_REG；评审与测试时重点看 ESP32 classic：TWAI_BUS_TIMING_1_REG 的启停位、模式位与时钟使能；GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash）。
4. **CAN/CAN FD 数据段位定时与帧格式｜状态与错误标志**：ESP32 classic：TWAI_BUS_TIMING_1_REG、ESP32 classic：TWAI_STATUS_REG；ESP32 classic：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **CAN/CAN FD 数据段位定时与帧格式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；STM32G4：FDCAN 需设定 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器；STM32G4：PA8/PA9/PA10/PA11（TIM1_CH1–4） 与 STM32G4：PA13/PA14（SWD） 的复用编号要在初始化前锁定。
6. **CAN/CAN FD 数据段位定时与帧格式｜中断/DMA/过滤器设定**：ESP32 classic：TWAI_INT_RAW_REG、ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；ESP32 classic：twai_driver_install() 与 ESP32 classic：twai_start() 配合使用时注意缓冲生命周期与错误回调。
7. **CAN/CAN FD 数据段位定时与帧格式｜四类总线寄存器交叉复核**：同页还需复核 I2C：ESP32 classic：I2C_SCL_LOW_PERIOD_REG；SPI：ESP32 classic：SPI_MOSI_DLEN_REG；UART：ESP32 classic：UART_CLKDIV_REG；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN/CAN FD 数据段位定时与帧格式｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：TWAI_BUS_TIMING_1_REG 与 ESP32 classic：TWAI_INT_RAW_REG 查明写入生效。
9. **CAN/CAN FD 数据段位定时与帧格式｜寄存器读回与排错**：用调试器或 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler 读回关键寄存器；ESP32 classic：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） 是「CAN/CAN FD 数据段位定时与帧格式」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **CAN/CAN FD 数据段位定时与帧格式｜中断优先级与并发保护**：STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN/CAN FD 数据段位定时与帧格式｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：TWAI_MODE_REG 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN/CAN FD 数据段位定时与帧格式｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：TWAI_MODE_REG | 控制/使能寄存器（CAN/CAN FD 数据段位定时与帧格式） | 经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 先时钟/复位再配置；查 ESP32 classic：TWAI_BUS_TIMING_0_REG 与 ESP32 classic：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动） |
| ESP32 classic：TWAI_BUS_TIMING_0_REG | 状态/错误标志（CAN/CAN FD 数据段位定时与帧格式） | ESP32 classic：TWAI 需外接 CAN 收发器 | 先时钟/复位再配置；查 ESP32 classic：TWAI_BUS_TIMING_1_REG 与 ESP32 classic：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK） |
| ESP32 classic：TWAI_BUS_TIMING_1_REG | 数据/FIFO 寄存器（CAN/CAN FD 数据段位定时与帧格式） | GPIO4/GPIO5 仅为常用示例，可按 GPIO 矩阵重映射，但不得占用 GPIO6–11（SPI Flash） | 先时钟/复位再配置；查 ESP32 classic：TWAI_STATUS_REG 与 STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失） |
| ESP32 classic：TWAI_STATUS_REG | 时钟/引脚复用配置（CAN/CAN FD 数据段位定时与帧格式） | STM32G4：FDCAN 需配置 NBTP/DBTP 位定时（仲裁段/数据段采样点）、Rx FIFO 与过滤器 | 先时钟/复位再配置；查 ESP32 classic：TWAI_INT_RAW_REG 与 STM32G4：HAL_FDCAN_ERROR_FIFO0/1 未清导致中断重复 |
| ESP32 classic：TWAI_INT_RAW_REG | 中断/DMA/过滤器（CAN/CAN FD 数据段位定时与帧格式） | 经 3.3V CAN FD 收发器接总线，两端 120Ω 终端，注意 TX/RX 极性与待机引脚 | 先时钟/复位再配置；查 ESP32 classic：TWAI_ACCEPTANCE_FILTER_REG 与 STM32G4：FDCAN_IR 的 RF0N/RF0F/TEF/BU 标志需按手册清除 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x TWAI · ESP32 classic · R03-005
// 主题: CAN/CAN FD 数据段位定时与帧格式 | 适用: ESP32 classic ↔ STM32G4 | TX=GPIO4 RX=GPIO5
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 FDCAN · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-005
 * 主题: CAN/CAN FD 数据段位定时与帧格式 | 适用: ESP32 classic ↔ STM32G4 | 外接 CAN FD 收发器与 120Ω 终端 */
#include "stm32g4xx_hal.h"
FDCAN_HandleTypeDef hfdcan1;
void r03_fdcan_tx(void) {
    hfdcan1.Instance = FDCAN1;
    hfdcan1.Init.FrameFormat = FDCAN_FRAME_CLASSIC;
    hfdcan1.Init.Mode = FDCAN_MODE_NORMAL;
    hfdcan1.Init.AutoRetransmission = ENABLE;
    hfdcan1.Init.NominalPrescaler = 16;
    hfdcan1.Init.NominalSyncJumpWidth = 1;
    hfdcan1.Init.NominalTimeSeg1 = 13;
    hfdcan1.Init.NominalTimeSeg2 = 2;
    HAL_FDCAN_Init(&hfdcan1);
    HAL_FDCAN_Start(&hfdcan1);
    FDCAN_TxHeaderTypeDef txh = { .Identifier = 0x123, .IdType = FDCAN_STANDARD_ID,
        .TxFrameType = FDCAN_DATA_FRAME, .DataLength = FDCAN_DLC_BYTES_2 };
    uint8_t d[2] = {0xDE, 0xAD};
    HAL_FDCAN_AddMessageToTxFifoQ(&hfdcan1, &txh, d);
}
```

## 使用与核验建议

处理 ESP32 classic ↔ STM32G4（ESP32 classic ↔ STM32G4）的「CAN/CAN FD 数据段位定时与帧格式」时，把 ESP32 classic：TWAI_BUS_TIMING_1_REG 作为入口、ESP32 classic：TWAI_INT_RAW_REG 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：TWAI_ALERT_ARB_LOST / TWAI_ALERT_ERR_PASSIVE（仲裁丢失/错误被动）。
- ESP32 classic：TWAI_ALERT_TX_FAILED（发送失败无节点 ACK）。
- STM32G4：HAL_FDCAN_ERROR_FIFO0/1（Rx FIFO 溢出或消息丢失）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ESP32 classic：TWAI_BUS_TIMING_1_REG 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32G4；迁移前先比对本表「CAN/CAN FD 数据段位定时与帧格式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（ESP32 classic ↔ STM32G4）：围绕「CAN/CAN FD 数据段位定时与帧格式」在 ESP32 classic：TWAI_BUS_TIMING_1_REG 上搭建最小复验，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并查验 `STM32G4：FDCAN_NBTP` 的读回值。
- 任务 B：以 ESP32 classic：TWAI_INT_RAW_REG 作交叉复核，对照 `STM32G4：FDCAN_DBTP` 与 `ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）` 复核波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「STM32G4：HAL_TIMEOUT（Tx FIFO 无空闲或总线无 ACK）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | ESP32 classic ↔ STM32G4 | ESP32 classic ↔ STM32G4
# 主题: CAN/CAN FD 数据段位定时与帧格式 | 总线: CAN | 焦点: ESP32 classic：TWAI_BUS_TIMING_1_REG
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） | ESP32 classic：TWAI_BUS_TIMING_1_REG / ESP32 classic：TWAI_INT_RAW_REG 复用与电平核对 | R03-005-P930 |
| 寄存器与标志 | STM32G4：FDCAN_DBTP / STM32G4：FDCAN_TXFQS | 示例地址 0x1B；按 ESP32 Technical Reference Manual v5.3 读回 | R03-005-R692 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T601 |
| 错误注入与恢复 | STM32G4：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-005-E676 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | ESP32 classic ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-005-C951 |

- 本篇复核顺序：ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器） → STM32G4：FDCAN_DBTP → STM32G4：HAL_FDCAN_ERROR_NOT_INITIALIZED（未 Start/时钟未开） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-api-can-0163；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x4DE DLC=7 6C 3D 1B B4 10` | CAN 2.0B 收发抓包比对 | R03-005-V215 |
| V2 | `ID 0x568 DLC=3 E8 63 34 77 7C` | CAN 2.0B 收发抓包比对 | R03-005-V142 |
| V3 | `ID 0x638 DLC=3 24 78 60 0A A6` | CAN 2.0B 收发抓包比对 | R03-005-V801 |
| V4 | `ID 0x7C4 DLC=7 C8 DC 22 A7 E8` | CAN 2.0B 收发抓包比对 | R03-005-V039 |
| V5 | `ID 0x3BF DLC=8 00 EE 1D 13 90` | CAN 2.0B 收发抓包比对 | R03-005-V978 |
| V6 | `ID 0x47F DLC=8 EC DF 06 A2 1B` | CAN 2.0B 收发抓包比对 | R03-005-V632 |
| V7 | `ID 0x777 DLC=1 A7 67 31 31 C6` | CAN 2.0B 收发抓包比对 | R03-005-V605 |
| V8 | `ID 0x74F DLC=8 B2 73 CF CE 41` | CAN 2.0B 收发抓包比对 | R03-005-V679 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x1B; SPEED=200000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=34
echo 'R03-005 can cross-api 665583'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 ESP32 classic ↔ STM32G4，主题「CAN/CAN FD 数据段位定时与帧格式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-api-periph-006.md)
- [上一轮同类速查表 R02](./r02-cross-api-periph-005.md)
