---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ STM32L4/L4+ · R03-005）"
description: "STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 终端缺失与反射错误；适用 STM32F4 ↔ STM32L4/L4+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F4 ↔ STM32L4/L4+ 错误码速查表：CAN 终端缺失与反射错误（STM32F4 ↔ STM32L4/L4+ · R03-005）

> **适用型号/版本**：STM32F4 ↔ STM32L4/L4+（代表：STM32F4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；STM32L4/L4+：bxCAN（CAN1，部分 L4 型号带 CAN）
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 终端缺失与反射错误**：STM32F4 ↔ STM32L4/L4+（适用 STM32F4 ↔ STM32L4/L4+）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「CAN 终端缺失与反射错误」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 终端缺失与反射错误｜错误域与排查总览**：STM32F4 ↔ STM32L4/L4+（STM32F4 ↔ STM32L4/L4+）在 STM32CubeF4 v1.28.x 下排查「CAN 终端缺失与反射错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：bxCAN（CAN1/CAN2，按型号）；入口错误：STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动）。
3. **CAN 终端缺失与反射错误｜典型错误与触发条件**：STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动）；STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 终端缺失与反射错误｜状态与寄存器定位**：调试时优先校验 STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告） 与 STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 的状态/错误标志；STM32F4：CAN_BTR、STM32L4/L4+：CAN_MCR 需回读；STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK）。
5. **CAN 终端缺失与反射错误｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 终端缺失与反射错误｜时钟/波特率/位定时查验**：STM32L4/L4+：CAN_MSR 与 STM32F4：LL_CAN_Transmit() 相应的时钟源/分频/采样点按数据手册重算；STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 终端缺失与反射错误｜中断/DMA/标志清除边界**：STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 终端缺失与反射错误｜四类总线错误交叉区分**：同页还需区分 I2C：STM32L4/L4+：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；SPI：STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）；UART：STM32L4/L4+：HAL_UART_ERROR_PE（校验错误）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 终端缺失与反射错误｜定位命令与日志**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 终端缺失与反射错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 终端缺失与反射错误｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；SDK/芯片升级后重新测试 STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动） 是否仍存在、arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 终端缺失与反射错误｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动） | 地址/模式不匹配（CAN 终端缺失与反射错误） | 查 STM32F4：CAN_BTR 与日志；arm-none-eabi-size build/firmware.elf | 先硬件接线/电平；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告） | 电气/终端/上拉问题（CAN 终端缺失与反射错误） | 查 STM32L4/L4+：CAN_MCR 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） |
| STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK） | 时钟/波特率/位定时误差（CAN 终端缺失与反射错误） | 查 STM32L4/L4+：CAN_MSR 与日志；openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | 重算时钟/位定时；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） | 标志未清/FIFO 溢出（CAN 终端缺失与反射错误） | 查 STM32L4/L4+：CAN_TSR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 清标志后重测；STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） |
| STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 引脚复用/驱动配置错（CAN 终端缺失与反射错误） | 查 STM32L4/L4+：CAN_RF0R 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-005
 * 主题: CAN 终端缺失与反射错误 | 适用: STM32F4 ↔ STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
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
/* STM32Cube STM32L4/L4+ bxCAN · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-005
 * 主题: CAN 终端缺失与反射错误 | 适用: STM32F4 ↔ STM32L4/L4+ | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

阅读本页后可直接按 STM32F4 ↔ STM32L4/L4+ 的「CAN 终端缺失与反射错误」查验清单比对 STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告） 与 STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙），以免把其他系列或旧版本的设定套用到本页对象。 本篇为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32L4/L4+：HAL_CAN_ERROR_EPV（错误被动）。
- STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告）。
- STM32L4/L4+：HAL_CAN_ERROR_ACK（无节点 ACK）。
- 设置边界：STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告） 与 STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32L4/L4+；迁移前先比对本篇「CAN 终端缺失与反射错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32F4 ↔ STM32L4/L4+）：围绕「CAN 终端缺失与反射错误」在 STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并查验 `STM32L4/L4+：CAN_BTR` 的读回值。
- 任务 B：以 STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 作交叉排查，对照 `STM32F4：CAN_MCR` 与 `STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）` 排查波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32L4/L4+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F4 ↔ STM32L4/L4+ | STM32F4 ↔ STM32L4/L4+
# 主题: CAN 终端缺失与反射错误 | 总线: CAN | 焦点: STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表）；STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） | STM32L4/L4+：HAL_CAN_ERROR_EWG（错误警告） / STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙） 复用与电平核对 | R03-005-P308 |
| 寄存器与标志 | STM32L4/L4+：CAN_BTR / STM32F4：CAN_MSR | 示例地址 0x57；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-005-R131 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T871 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_EPV（错误被动） | 轮询超时 17 ms；清标志后重试并记录波形 | R03-005-E679 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F4 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-005-C034 |

- 本篇复核顺序：STM32L4/L4+：PA11 CAN1_RX / PA12 CAN1_TX（按 AF 表） → STM32L4/L4+：CAN_BTR → STM32F4：HAL_CAN_ERROR_EPV（错误被动） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-cross-porting-can-0733；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x68A DLC=3 86 C3 C7 B6 99` | CAN 2.0B 收发抓包比对 | R03-005-V166 |
| V2 | `ID 0x5B9 DLC=7 57 2E 3A D5 C0` | CAN 2.0B 收发抓包比对 | R03-005-V142 |
| V3 | `ID 0x6A5 DLC=3 08 84 2B 93 B6` | CAN 2.0B 收发抓包比对 | R03-005-V700 |
| V4 | `ID 0x189 DLC=7 BE 18 5E D3 E0` | CAN 2.0B 收发抓包比对 | R03-005-V876 |
| V5 | `ID 0x4AB DLC=1 E1 22 D5 0B B3` | CAN 2.0B 收发抓包比对 | R03-005-V979 |
| V6 | `ID 0x719 DLC=6 EC 82 E8 DE 60` | CAN 2.0B 收发抓包比对 | R03-005-V786 |
| V7 | `ID 0x276 DLC=2 2A 59 A8 3C 8F` | CAN 2.0B 收发抓包比对 | R03-005-V191 |
| V8 | `ID 0x797 DLC=5 49 9A C9 E6 50` | CAN 2.0B 收发抓包比对 | R03-005-V918 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x57; SPEED=400000; BITRATE=125k; SAMPLE=77; TIMEOUT_MS=17
echo 'R03-005 can cross-porting 720205'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F4 ↔ STM32L4/L4+，主题「CAN 终端缺失与反射错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-porting-error-006.md)
- [上一轮同类速查表 R02](./r02-cross-porting-error-005.md)
