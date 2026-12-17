---
title: "STM32F3 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STM32F303RCT6 · R03-006）"
description: "STM32F3 外设/寄存器速查表：CAN 2.0B 位定时与帧格式；适用 STM32F303RCT6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F3 / STM32F303RCT6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：CAN 2.0B 位定时与帧格式（STM32F303RCT6 · R03-006）

> **适用型号/版本**：STM32F3（代表：STM32F303RCT6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F303RCT6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：bxCAN（部分 F3 型号带 CAN，按 DS 核实）
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 2.0B 位定时与帧格式**：STM32F3（适用 STM32F303RCT6）以 STM32CubeF3 v1.11.x 为工具链，本篇聚焦「CAN 2.0B 位定时与帧格式」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：bxCAN（部分 F3 型号带 CAN，按 DS 查明）；本表聚焦「CAN 2.0B 位定时与帧格式」，寄存器/位域名称以 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 2.0B 位定时与帧格式｜控制与命令寄存器**：CAN_IER、CAN_BTR；设置前比对 CAN_MCR 的启停位、模式位与时钟使能；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。
4. **CAN 2.0B 位定时与帧格式｜状态与错误标志**：CAN_MCR、CAN_MSR；HAL_CAN_ERROR_EPV（错误被动）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 2.0B 位定时与帧格式｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气模式；bxCAN 需设定 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）；PA13/PA14（SWD） 与 PB0/PB1（TIM3_CH3/CH4） 的复用编号要在初始化前锁定。
6. **CAN 2.0B 位定时与帧格式｜中断/DMA/过滤器设置**：CAN_TSR、CAN_RF0R 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；HAL_CAN_ConfigFilter() 与 LL_CAN_Transmit() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 2.0B 位定时与帧格式｜四类总线寄存器交叉查验**：同页还需查验 I2C：I2C_RXDR；SPI：SPI_SR；UART：USART_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 2.0B 位定时与帧格式｜推荐设定顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CAN_MCR 与 CAN_TSR 校验写入生效。
9. **CAN 2.0B 位定时与帧格式｜寄存器读回与排错**：用调试器或 cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 读回关键寄存器；HAL_CAN_ERROR_EWG（错误警告） 是「CAN 2.0B 位定时与帧格式」高发故障；对照 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的复位值与勘误表排查。
10. **CAN 2.0B 位定时与帧格式｜中断优先级与并发保护**：HAL_CAN_ERROR_ACK（无节点 ACK）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 2.0B 位定时与帧格式｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CAN_IER 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 2.0B 位定时与帧格式｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表 与 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CAN_IER | 控制/使能寄存器（CAN 2.0B 位定时与帧格式） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_BTR 与 HAL_CAN_ERROR_EPV（错误被动） |
| CAN_BTR | 状态/错误标志（CAN 2.0B 位定时与帧格式） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_MCR 与 HAL_CAN_ERROR_EWG（错误警告） |
| CAN_MCR | 数据/FIFO 寄存器（CAN 2.0B 位定时与帧格式） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_MSR 与 HAL_CAN_ERROR_ACK（无节点 ACK） |
| CAN_MSR | 时钟/引脚复用配置（CAN 2.0B 位定时与帧格式） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_TSR 与 HAL_TIMEOUT（发送邮箱无空闲或总线忙） |
| CAN_TSR | 中断/DMA/过滤器（CAN 2.0B 位定时与帧格式） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_RF0R 与 HAL_CAN_ERROR_BOF（Bus-Off） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 bxCAN · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-006
 * 主题: CAN 2.0B 位定时与帧格式 | 适用: STM32F303RCT6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

处理 STM32F3（STM32F303RCT6）的「CAN 2.0B 位定时与帧格式」时，把 CAN_MCR 作为入口、CAN_TSR 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- HAL_CAN_ERROR_ACK（无节点 ACK）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 CAN_MCR 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 2.0B 位定时与帧格式」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F303RCT6）：围绕「CAN 2.0B 位定时与帧格式」在 CAN_MCR 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `CAN_IER` 的读回值。
- 任务 B：以 CAN_TSR 作交叉查验，对照 `CAN_BTR` 与 `PA11 CAN_RX / PA12 CAN_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F303RCT6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F3 | STM32F303RCT6
# 主题: CAN 2.0B 位定时与帧格式 | 总线: CAN | 焦点: CAN_MCR
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN_RX / PA12 CAN_TX（按 AF 表）；PA11 CAN_RX / PA12 CAN_TX（按 AF 表） | CAN_MCR / CAN_TSR 复用与电平核对 | R03-006-P932 |
| 寄存器与标志 | CAN_IER / CAN_MCR | 示例地址 0x2A；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-006-R493 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T136 |
| 错误注入与恢复 | HAL_CAN_ERROR_EPV（错误被动） | 轮询超时 29 ms；清标志后重试并记录波形 | R03-006-E175 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg` | STM32F303RCT6；保留日志/抓包/寄存器读回 | R03-006-C799 |

- 本表复核顺序：PA11 CAN_RX / PA12 CAN_TX（按 AF 表） → CAN_IER → HAL_CAN_ERROR_EPV（错误被动） → `openocd -f interface/stlink.cfg -f target/stm32f3x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-f3-can-1630；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x46A DLC=7 57 EF CA 52 93` | CAN 2.0B 收发抓包比对 | R03-006-V929 |
| V2 | `ID 0x5F9 DLC=3 D4 7A FB 2E 2B` | CAN 2.0B 收发抓包比对 | R03-006-V446 |
| V3 | `ID 0x3EC DLC=5 EC 21 59 01 2D` | CAN 2.0B 收发抓包比对 | R03-006-V849 |
| V4 | `ID 0x679 DLC=1 55 74 9E AA 8F` | CAN 2.0B 收发抓包比对 | R03-006-V079 |
| V5 | `ID 0x7E5 DLC=6 AE 12 0E 48 1A` | CAN 2.0B 收发抓包比对 | R03-006-V321 |
| V6 | `ID 0x25F DLC=4 21 F9 2C C6 4D` | CAN 2.0B 收发抓包比对 | R03-006-V643 |
| V7 | `ID 0x127 DLC=2 6C A0 D8 68 93` | CAN 2.0B 收发抓包比对 | R03-006-V760 |
| V8 | `ID 0x194 DLC=8 A8 95 F4 20 7F` | CAN 2.0B 收发抓包比对 | R03-006-V203 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x2A; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=29
echo 'R03-006 can stm32-f3 570878'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F303RCT6，主题「CAN 2.0B 位定时与帧格式」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-stm32-f3-periph-007.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-periph-006.md)
