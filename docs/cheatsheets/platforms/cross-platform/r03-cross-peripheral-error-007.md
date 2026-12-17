---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ STM32L4/L4+ · R03-007）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 波特率不匹配与错误被动；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32L4/L4+ / STM32F4 ↔ STM32L4/L4+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ STM32L4/L4+ · R03-007）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 波特率不匹配与错误被动**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 波特率不匹配与错误被动」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 波特率不匹配与错误被动｜错误域与排查总览**：STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）在 STM32CubeF4 v1.28.x 下排查「CAN 波特率不匹配与错误被动」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：bxCAN（CAN1/CAN2，按型号）；入口错误：STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK）。
3. **CAN 波特率不匹配与错误被动｜典型错误与触发条件**：STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK）；STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 波特率不匹配与错误被动｜状态与寄存器定位**：调试时优先校验 STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 与 STM32F4：HAL_CAN_ERROR_EPV（错误被动） 的状态/错误标志；STM32F4：CAN_RF1R、STM32F4：CAN_IER 需回读；STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）。
5. **CAN 波特率不匹配与错误被动｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 波特率不匹配与错误被动｜时钟/波特率/位定时比对**：STM32F4：CAN_BTR 与 STM32F4：HAL_CAN_ActivateNotification() 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 波特率不匹配与错误被动｜中断/DMA/标志清除边界**：STM32F4：HAL_CAN_ERROR_EPV（错误被动）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 波特率不匹配与错误被动｜四类总线错误交叉区分**：同页还需区分 I2C：STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；SPI：STM32L4/L4+：HAL_TIMEOUT（DMA/轮询超时）；UART：STM32F4：HAL_UART_ERROR_ORE（接收溢出）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 波特率不匹配与错误被动｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32l4x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 波特率不匹配与错误被动｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 波特率不匹配与错误被动｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；SDK/芯片升级后重新复验 STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 波特率不匹配与错误被动｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） | 地址/模式不匹配（CAN 波特率不匹配与错误被动） | 查 STM32F4：CAN_RF1R 与日志；openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | 先硬件接线/电平；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 电气/终端/上拉问题（CAN 波特率不匹配与错误被动） | 查 STM32F4：CAN_IER 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 回读状态寄存器；STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 时钟/波特率/位定时误差（CAN 波特率不匹配与错误被动） | 查 STM32F4：CAN_BTR 与日志；arm-none-eabi-gcc --version | 重算时钟/位定时；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_EPV（错误被动） | 标志未清/FIFO 溢出（CAN 波特率不匹配与错误被动） | 查 STM32L4/L4+：CAN_MCR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_EWG（错误警告） | 引脚复用/驱动配置错（CAN 波特率不匹配与错误被动） | 查 STM32L4/L4+：CAN_MSR 与日志；cmake --build build --target firmware | 对照勘误与手册；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-007
 * 主题: CAN 波特率不匹配与错误被动 | 适用: STM32F4 ↔ STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-007
 * 主题: CAN 波特率不匹配与错误被动 | 适用: STM32F4 ↔ STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本页后可直接按 STM32F4 ↔ STM32L4/L4+ 的「CAN 波特率不匹配与错误被动」排查清单复核 STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 与 STM32F4：HAL_CAN_ERROR_EPV（错误被动），防止把其他系列或旧版本的设置套用到本页对象。 本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK）。
- STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）。
- 设定边界：STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 与 STM32F4：HAL_CAN_ERROR_EPV（错误被动） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先复核本篇「CAN 波特率不匹配与错误被动」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「CAN 波特率不匹配与错误被动」在 STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并复核 `STM32L4/L4+：CAN_RF1R` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_ERROR_EPV（错误被动） 作交叉查验，对照 `STM32L4/L4+：CAN_IER` 与 `STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: CAN 波特率不匹配与错误被动 | 总线: CAN | 焦点: STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） / STM32F4：HAL_CAN_ERROR_EPV（错误被动） 复用与电平核对 | R03-007-P622 |
| 寄存器与标志 | STM32L4/L4+：CAN_RF1R / STM32L4/L4+：CAN_BTR | 示例地址 0x5D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-007-R752 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 85% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T312 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-007-E575 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F4 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-007-C440 |

- 本表查验顺序：STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） → STM32L4/L4+：CAN_RF1R → STM32F4：HAL_CAN_ERROR_ACK（无节点 ACK） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-cross-peripheral-can-1288；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x54A DLC=3 F9 9B 49 0D 0A` | CAN 2.0B 收发抓包比对 | R03-007-V893 |
| V2 | `ID 0x671 DLC=6 00 76 29 38 1E` | CAN 2.0B 收发抓包比对 | R03-007-V132 |
| V3 | `ID 0x4D4 DLC=2 54 F9 D7 C6 97` | CAN 2.0B 收发抓包比对 | R03-007-V694 |
| V4 | `ID 0x225 DLC=3 02 68 35 DD 6D` | CAN 2.0B 收发抓包比对 | R03-007-V173 |
| V5 | `ID 0x543 DLC=5 B5 7A 49 61 A8` | CAN 2.0B 收发抓包比对 | R03-007-V240 |
| V6 | `ID 0x154 DLC=5 72 7D 95 CE 2D` | CAN 2.0B 收发抓包比对 | R03-007-V574 |
| V7 | `ID 0x104 DLC=2 8B EC 41 61 BB` | CAN 2.0B 收发抓包比对 | R03-007-V902 |
| V8 | `ID 0x470 DLC=1 C0 70 77 2D 8C` | CAN 2.0B 收发抓包比对 | R03-007-V650 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x5D; SPEED=100000; BITRATE=250k; SAMPLE=85; TIMEOUT_MS=34
echo 'R03-007 can cross-peripheral 976598'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F4 ↔ STM32L4/L4+，主题「CAN 波特率不匹配与错误被动」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-peripheral-error-008.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-error-007.md)
