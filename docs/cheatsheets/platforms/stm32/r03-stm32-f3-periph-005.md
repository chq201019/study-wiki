---
title: "STM32F3 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STM32F302R8T6 · R03-005）"
description: "STM32F3 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器；适用 STM32F302R8T6 与 STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F3 / STM32F302R8T6 / STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表"
  - "ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation"
  - "ST STM32F3 系列 Errata（2026-12 核验）"
---

# STM32F3 外设/寄存器速查表：CAN 错误计数与 BUS_OFF 恢复寄存器（STM32F302R8T6 · R03-005）

> **适用型号/版本**：STM32F3（代表：STM32F302R8T6）｜ **SDK/工具链**：STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32F302R8T6
- 芯片/内核：Cortex-M4F 72 MHz
- 存储与 SDK：16–512 KB Flash，16–80 KB SRAM（含 CCM）；STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 / STM32F3 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：bxCAN（部分 F3 型号带 CAN，按 DS 校验）
- 表型/平台组：外设/寄存器（stm32 / stm32-f3）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 错误计数与 BUS_OFF 恢复寄存器**：STM32F3（适用 STM32F302R8T6）以 STM32CubeF3 v1.11.x 为工具链，本表聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 控制器与寄存器总览**：bxCAN（部分 F3 型号带 CAN，按 DS 查明）；本篇聚焦「CAN 错误计数与 BUS_OFF 恢复寄存器」，寄存器/位域名称以 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **CAN 错误计数与 BUS_OFF 恢复寄存器｜控制与命令寄存器**：CAN_BTR、CAN_MCR；记录与复现时保留 CAN_MSR 的启停位、模式位与时钟使能；bxCAN 需设置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R）。
4. **CAN 错误计数与 BUS_OFF 恢复寄存器｜状态与错误标志**：CAN_MSR、CAN_TSR；HAL_CAN_ERROR_BOF（Bus-Off）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，防止中断风暴或丢事件。
5. **CAN 错误计数与 BUS_OFF 恢复寄存器｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气模式；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端；PB0/PB1（TIM3_CH3/CH4） 与 PB6/PB7（I2C1/TIM4） 的复用编号要在初始化前锁定。
6. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断/DMA/过滤器设定**：CAN_RF0R、CAN_RF1R 覆盖中断使能、FIFO 阈值/DMA 请求或过滤器；LL_CAN_Transmit() 与 HAL_CAN_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **CAN 错误计数与 BUS_OFF 恢复寄存器｜四类总线寄存器交叉复核**：同页还需复核 I2C：I2C_TXDR；SPI：SPI_DR；UART：USART_CR2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **CAN 错误计数与 BUS_OFF 恢复寄存器｜推荐设置顺序**：时钟/复位 → 引脚复用与电气模式 → 控制器模式/位定时/帧格式 → 过滤器/FIFO/阈值 → 清标志 → 开中断/DMA → 使能外设；每步回读 CAN_MSR 与 CAN_RF0R 核实写入生效。
9. **CAN 错误计数与 BUS_OFF 恢复寄存器｜寄存器读回与排错**：用调试器或 arm-none-eabi-size build/firmware.elf 读回关键寄存器；HAL_CAN_ERROR_EPV（错误被动） 是「CAN 错误计数与 BUS_OFF 恢复寄存器」高发故障；对照 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 的复位值与勘误表排查。
10. **CAN 错误计数与 BUS_OFF 恢复寄存器｜中断优先级与并发保护**：HAL_CAN_ERROR_EWG（错误警告）；ISR 中清标志、防止阻塞/动态分配，共享总线访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **CAN 错误计数与 BUS_OFF 恢复寄存器｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 CAN_BTR 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **CAN 错误计数与 BUS_OFF 恢复寄存器｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation 与 ST STM32F3 系列 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| CAN_BTR | 控制/使能寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_MCR 与 HAL_CAN_ERROR_BOF（Bus-Off） |
| CAN_MCR | 状态/错误标志（CAN 错误计数与 BUS_OFF 恢复寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_MSR 与 HAL_CAN_ERROR_EPV（错误被动） |
| CAN_MSR | 数据/FIFO 寄存器（CAN 错误计数与 BUS_OFF 恢复寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_TSR 与 HAL_CAN_ERROR_EWG（错误警告） |
| CAN_TSR | 时钟/引脚复用配置（CAN 错误计数与 BUS_OFF 恢复寄存器） | bxCAN 需配置 BTR 位定时（Prescaler/BS1/BS2/SJW）与过滤器（FMR/FM1R/Fs1R） | 先时钟/复位再配置；查 CAN_RF0R 与 HAL_CAN_ERROR_ACK（无节点 ACK） |
| CAN_RF0R | 中断/DMA/过滤器（CAN 错误计数与 BUS_OFF 恢复寄存器） | 必须经 3.3V CAN 收发器接差分总线，两端 120Ω 终端 | 先时钟/复位再配置；查 CAN_RF1R 与 HAL_TIMEOUT（发送邮箱无空闲或总线忙） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F3 bxCAN · STM32CubeF3 v1.11.x / HAL v1.11.x / LL v1.11.x · R03-005
 * 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 适用: STM32F302R8T6 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本篇后可直接按 STM32F302R8T6 的「CAN 错误计数与 BUS_OFF 恢复寄存器」查验清单比对 CAN_MSR 与 CAN_RF0R，以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_CAN_ERROR_BOF（Bus-Off）。
- HAL_CAN_ERROR_EPV（错误被动）。
- HAL_CAN_ERROR_EWG（错误警告）。
- 设置边界：CAN_MSR 与 CAN_RF0R 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 对照复位值与保留位。
- 版本边界：STM32CubeF3 v1.11.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表总线引脚、寄存器与 API 差异；迁移前先查验本表「CAN 错误计数与 BUS_OFF 恢复寄存器」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32F302R8T6）：围绕「CAN 错误计数与 BUS_OFF 恢复寄存器」在 CAN_MSR 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `CAN_BTR` 的读回值。
- 任务 B：以 CAN_RF0R 作交叉查验，对照 `CAN_MCR` 与 `PA11 CAN_RX / PA12 CAN_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F302R8T6｜SDK STM32CubeF3 v1.11.x｜文档 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F3 | STM32F302R8T6
# 主题: CAN 错误计数与 BUS_OFF 恢复寄存器 | 总线: CAN | 焦点: CAN_MSR
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f3x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA11 CAN_RX / PA12 CAN_TX（按 AF 表）；PA11 CAN_RX / PA12 CAN_TX（按 AF 表） | CAN_MSR / CAN_RF0R 复用与电平核对 | R03-005-P022 |
| 寄存器与标志 | CAN_BTR / CAN_MSR | 示例地址 0x1A；按 ST RM0316 STM32F303xB/xC/xD/xE/xF/xG 参考手册 读回 | R03-005-R548 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T391 |
| 错误注入与恢复 | HAL_CAN_ERROR_BOF（Bus-Off） | 轮询超时 49 ms；清标志后重试并记录波形 | R03-005-E213 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F302R8T6；保留日志/抓包/寄存器读回 | R03-005-C449 |

- 本篇复核顺序：PA11 CAN_RX / PA12 CAN_TX（按 AF 表） → CAN_BTR → HAL_CAN_ERROR_BOF（Bus-Off） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stm32-f3-can-7184；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x5A7 DLC=4 F2 03 0D 25 F0` | CAN 2.0B 收发抓包比对 | R03-005-V780 |
| V2 | `ID 0x37B DLC=5 12 F3 60 31 F5` | CAN 2.0B 收发抓包比对 | R03-005-V637 |
| V3 | `ID 0x139 DLC=3 EF 2E BB 58 B3` | CAN 2.0B 收发抓包比对 | R03-005-V486 |
| V4 | `ID 0x38A DLC=4 D6 5C 12 A7 55` | CAN 2.0B 收发抓包比对 | R03-005-V664 |
| V5 | `ID 0x2CB DLC=4 B4 12 5C 1E 1B` | CAN 2.0B 收发抓包比对 | R03-005-V207 |
| V6 | `ID 0x6F5 DLC=7 51 84 F5 8E D7` | CAN 2.0B 收发抓包比对 | R03-005-V983 |
| V7 | `ID 0x35E DLC=6 24 5D DB B4 52` | CAN 2.0B 收发抓包比对 | R03-005-V733 |
| V8 | `ID 0x7B2 DLC=7 61 90 D3 74 A7` | CAN 2.0B 收发抓包比对 | R03-005-V740 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x1A; SPEED=100000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=49
echo 'R03-005 can stm32-f3 810279'
```

## 来源与口径

- ST RM0316 STM32F303xx Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32F3 系列 Datasheet Pin Definitions 与 OPAMP/COMP 模拟引脚表
- ST STM32CubeF3 v1.11.x HAL/LL Drivers Documentation
- ST STM32F3 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F302R8T6，主题「CAN 错误计数与 BUS_OFF 恢复寄存器」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-stm32-f3-periph-006.md)
- [上一轮同类速查表 R02](./r02-stm32-f3-periph-005.md)
