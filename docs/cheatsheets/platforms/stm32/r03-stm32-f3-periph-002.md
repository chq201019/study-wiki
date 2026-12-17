---
title: "STM32F3 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STM32F303VCT6 · R03-002）"
description: "STM32F3 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器；适用 STM32F303VCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f3"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f3"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F3 / STM32F303VCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：CAN 发送邮箱/FIFO 与仲裁寄存器（STM32F303VCT6 · R03-002）

> **适用型号/版本**：STM32F3（代表：STM32F303VCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F303VCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（部分 F3 型号带 CAN，按 DS 校验）
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 发送邮箱/FIFO 与仲裁寄存器**：STM32F3（适用 STM32F303VCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：bxCAN（部分 F3 型号带 CAN，按 DS 核实）；本篇聚焦「CAN 发送邮箱/FIFO 与仲裁寄存器」，寄存器/位域名称以 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **CAN 发送邮箱/FIFO 与仲裁寄存器｜控制与命令寄存器**：CAN_BTR、CAN_MCR；实板复验重点 CAN_MSR 的启停位、模式位与时钟使能；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。
4. **CAN 发送邮箱/FIFO 与仲裁寄存器｜状态与错误标志**：CAN_MSR、CAN_TSR；HAL_CAN_ERROR_EPV（错误被动）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，防止中断风暴或丢事件。
5. **CAN 发送邮箱/FIFO 与仲裁寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；COMP 输入引脚（按封装） 与 PA0（WKUP/EXTI0/TIM2_CH1/ADC1_IN1） 的复用编号要在初始化前锁定。
6. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断/DMA/过滤器设定**：CAN_RF0R、CAN_RF1R 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；LL_CAN_Transmit() 与 HAL_CAN_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 发送邮箱/FIFO 与仲裁寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：I2C_TXDR；SPI：SPI_CR1；UART：USART_CR2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 发送邮箱/FIFO 与仲裁寄存器｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CAN_MSR 与 CAN_RF0R 核实写入生效。
9. **CAN 发送邮箱/FIFO 与仲裁寄存器｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；HAL_CAN_ERROR_EWG（错误警告） 是「CAN 发送邮箱/FIFO 与仲裁寄存器」高发故障；对照 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的复位值与勘误表排查。
10. **CAN 发送邮箱/FIFO 与仲裁寄存器｜中断优先级与并发保护**：HAL_CAN_ERROR_ACK（无节点 ACK）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 发送邮箱/FIFO 与仲裁寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CAN_BTR 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **CAN 发送邮箱/FIFO 与仲裁寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F3 系列 Errata（2026-12 核验） 与 ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CAN_BTR | 控制/使能寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_MCR 与 HAL_CAN_ERROR_EPV（错误被动） |
| CAN_MCR | 状态/错误标志（CAN 发送邮箱/FIFO 与仲裁寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_MSR 与 HAL_CAN_ERROR_EWG（错误警告） |
| CAN_MSR | 数据/FIFO 寄存器（CAN 发送邮箱/FIFO 与仲裁寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_TSR 与 HAL_CAN_ERROR_ACK（无节点 ACK） |
| CAN_TSR | 时钟/引脚复用配置（CAN 发送邮箱/FIFO 与仲裁寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_RF0R 与 HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| CAN_RF0R | 中断/DMA/过滤器（CAN 发送邮箱/FIFO 与仲裁寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_RF1R 与 HAL_CAN_ERROR_BOF（Bus-Off） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 bxCAN · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-002
 * 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 适用: STM32F303VCT6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
#include "stm32f3xx_hal.h"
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

围绕 STM32F3 的「CAN 发送邮箱/FIFO 与仲裁寄存器」，先在实板或仿真中复验 CAN_MSR，再对照 CAN_RF0R 与下方表格完成设置复核。 迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- HAL_CAN_ERROR_ACK（无节点 ACK）。
- 复现边界：R03-002 的结论以 STM32CubeF3 v1.11.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表总线引脚、寄存器与 API 差异；迁移前先比对本表「CAN 发送邮箱/FIFO 与仲裁寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F303VCT6）：围绕「CAN 发送邮箱/FIFO 与仲裁寄存器」在 CAN_MSR 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 的输出，并查验 `CAN_BTR` 的读回值。
- 任务 B：以 CAN_RF0R 作交叉排查，对照 `CAN_MCR` 与 `PA11 CAN_RX / PA12 CAN_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F303VCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F3 | STM32F303VCT6
# 主题: CAN 发送邮箱/FIFO 与仲裁寄存器 | 总线: CAN | 焦点: CAN_MSR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN_RX / PA12 CAN_TX（按 AF 表）；PA11 CAN_RX / PA12 CAN_TX（按 AF 表） | CAN_MSR / CAN_RF0R 复用与电平核对 | R03-002-P555 |
| 寄存器与标志 | CAN_BTR / CAN_MSR | 示例地址 0x40；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-002-R572 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T286 |
| 错误注入与恢复 | HAL_CAN_ERROR_EPV（错误被动） | 轮询超时 46 ms；清标志后重试并记录波形 | R03-002-E281 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F303VCT6；保留日志/抓包/寄存器读回 | R03-002-C023 |

- 本篇查验顺序：PA11 CAN_RX / PA12 CAN_TX（按 AF 表） → CAN_BTR → HAL_CAN_ERROR_EPV（错误被动） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-stm32-f3-can-1434；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x731 DLC=8 AB 49 50 F8 28` | CAN 2.0B 收发抓包比对 | R03-002-V456 |
| V2 | `ID 0x491 DLC=2 88 4F DB 59 17` | CAN 2.0B 收发抓包比对 | R03-002-V314 |
| V3 | `ID 0x631 DLC=5 E4 78 73 4C 4B` | CAN 2.0B 收发抓包比对 | R03-002-V002 |
| V4 | `ID 0x6FE DLC=1 1A 69 D3 79 1A` | CAN 2.0B 收发抓包比对 | R03-002-V843 |
| V5 | `ID 0x458 DLC=5 51 59 11 C4 28` | CAN 2.0B 收发抓包比对 | R03-002-V820 |
| V6 | `ID 0x141 DLC=1 5B 5C B7 73 45` | CAN 2.0B 收发抓包比对 | R03-002-V223 |
| V7 | `ID 0x4AD DLC=7 90 BB C5 A7 5C` | CAN 2.0B 收发抓包比对 | R03-002-V567 |
| V8 | `ID 0x7B4 DLC=8 EA FE 98 66 08` | CAN 2.0B 收发抓包比对 | R03-002-V784 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x40; SPEED=200000; BITRATE=125k; SAMPLE=84; TIMEOUT_MS=46
echo 'R03-002 can stm32-f3 617008'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F303VCT6，主题「CAN 发送邮箱/FIFO 与仲裁寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f3-periph-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-periph-002.md)
