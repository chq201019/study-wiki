---
title: "STM32L1 错误码速查表：CAN 隔离器/共模干扰错误（STM32L151C8T6 · R03-001）"
description: "STM32L1 错误码速查表：CAN 隔离器/共模干扰错误；适用 STM32L151C8T6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l1"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151C8T6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 错误码速查表：CAN 隔离器/共模干扰错误（STM32L151C8T6 · R03-001）

> **适用型号/版本**：STM32L1（代表：STM32L151C8T6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：STM32L151C8T6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）
- 表型/平台组：错误码（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离器/共模干扰错误**：STM32L1（适用 STM32L151C8T6）以 STM32CubeL1 v1.10.x 为工具链，本表聚焦「CAN 隔离器/共模干扰错误」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 隔离器/共模干扰错误｜错误域与排查总览**：STM32L1（STM32L151C8T6）在 STM32CubeL1 v1.10.x 下排查「CAN 隔离器/共模干扰错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；无内置 CAN 控制器（SPI 外接 MCP2515 + CAN 收发器）；入口错误：外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）。
3. **CAN 隔离器/共模干扰错误｜典型错误与触发条件**：外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）；MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 隔离器/共模干扰错误｜状态与寄存器定位**：先复核 MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复 与 SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败 的状态/错误标志；CNF2、CNF3 需回读；EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）。
5. **CAN 隔离器/共模干扰错误｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；仍需 120Ω 终端与共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 隔离器/共模干扰错误｜时钟/波特率/位定时查验**：TXB0CTRL 与 HAL_SPI_Transmit_DMA() 相应的时钟源/分频/采样点按数据手册重算；EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 隔离器/共模干扰错误｜中断/DMA/标志清除边界**：SPI 片选/CPOL/CPHA 不匹配导致寄存器设定失败；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 隔离器/共模干扰错误｜四类总线错误交叉区分**：同页还需区分 I2C：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；SPI：HAL_SPI_ERROR_MODF（SS 被拉低导致模式错误）；UART：HAL_UART_ERROR_NE（噪声错误）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 隔离器/共模干扰错误｜定位命令与日志**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 隔离器/共模干扰错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 隔离器/共模干扰错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振） 是否仍存在、STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 隔离器/共模干扰错误｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振） | 地址/模式不匹配（CAN 隔离器/共模干扰错误） | 查 CNF2 与日志；arm-none-eabi-gcc --version | 先硬件接线/电平；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO |
| MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复 | 电气/终端/上拉问题（CAN 隔离器/共模干扰错误） | 查 CNF3 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 回读状态寄存器；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO |
| EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失） | 时钟/波特率/位定时误差（CAN 隔离器/共模干扰错误） | 查 TXB0CTRL 与日志；cmake --build build --target firmware | 重算时钟/位定时；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO |
| SPI 片选/CPOL/CPHA 不匹配导致寄存器配置失败 | 标志未清/FIFO 溢出（CAN 隔离器/共模干扰错误） | 查 RXB0CTRL 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 清标志后重测；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO |
| MCP2515 中断引脚未接或未配置 GPIO EXTI | 引脚复用/驱动配置错（CAN 隔离器/共模干扰错误） | 查 CANINTF 与日志；openocd -f interface/stlink.cfg -f target/stm32l1.cfg | 对照勘误与手册；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 + MCP2515 · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R03-001
 * 主题: CAN 隔离器/共模干扰错误 | 适用: STM32L151C8T6 | 无内置 CAN，SPI 外接 MCP2515 + 收发器 */
#include "stm32l1xx_hal.h"
extern SPI_HandleTypeDef hspi1;
void r03_mcp2515_cfg(void) {
    uint8_t cmd[3] = {0x02, 0x0F, 0x80}; // 写 CANCTRL 示例，按 MCP2515 手册
    HAL_SPI_Transmit(&hspi1, cmd, sizeof(cmd), 100);
    // 再用另一帧读 CANCTRL 确认配置生效
}
```

## 使用与核验建议

本篇面向 STM32L1（STM32L151C8T6）的「CAN 隔离器/共模干扰错误」场景，先锁定焦点资源 MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复 与 SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败，再用对照表规划引脚/电平/寄存器/命令。 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振）。
- MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复。
- EFLG.TXBO/TXEP/RXEP 标志置位（总线无 ACK/终端缺失）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 隔离器/共模干扰错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「CAN 隔离器/共模干扰错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（STM32L151C8T6）：围绕「CAN 隔离器/共模干扰错误」在 MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `CNF2` 的读回值。
- 任务 B：以 SPI 片选/CPOL/CPHA 不匹配导致寄存器设置失败 作交叉比对，对照 `CNF3` 与 `无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO` 比对波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L151C8T6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | STM32L1 | STM32L151C8T6
# 主题: CAN 隔离器/共模干扰错误 | 总线: CAN | 焦点: MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO；无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO | MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复 / SPI 片选/CPOL/CPHA 不匹配导致寄存器配置失败 复用与电平核对 | R03-001-P912 |
| 寄存器与标志 | CNF2 / TXB0CTRL | 示例地址 0x2C；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R03-001-R877 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T743 |
| 错误注入与恢复 | 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振） | 轮询超时 19 ms；清标志后重试并记录波形 | R03-001-E130 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32L151C8T6；保留日志/抓包/寄存器读回 | R03-001-C841 |

- 本篇复核顺序：无内置 CAN 引脚：SPI 外接 MCP2515，中断接 GPIO → CNF2 → 外置 MCP2515 SPI 读回 0xFF/0x00（SPI 时钟、CS、供电或 8 MHz 晶振） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-stm32-l1-can-0242；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x490 DLC=4 94 6A 03 89 62` | CAN 2.0B 收发抓包比对 | R03-001-V868 |
| V2 | `ID 0x501 DLC=7 62 00 EA 39 49` | CAN 2.0B 收发抓包比对 | R03-001-V545 |
| V3 | `ID 0x483 DLC=3 72 07 EF C2 87` | CAN 2.0B 收发抓包比对 | R03-001-V309 |
| V4 | `ID 0x5DE DLC=7 31 E0 E7 C2 C3` | CAN 2.0B 收发抓包比对 | R03-001-V519 |
| V5 | `ID 0x1C8 DLC=7 2C 81 65 84 EA` | CAN 2.0B 收发抓包比对 | R03-001-V067 |
| V6 | `ID 0x4D1 DLC=4 04 FA EE AB D0` | CAN 2.0B 收发抓包比对 | R03-001-V154 |
| V7 | `ID 0x26A DLC=4 34 FC B1 48 49` | CAN 2.0B 收发抓包比对 | R03-001-V642 |
| V8 | `ID 0x362 DLC=6 D3 A8 EB 96 26` | CAN 2.0B 收发抓包比对 | R03-001-V547 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x2C; SPEED=400000; BITRATE=125k; SAMPLE=79; TIMEOUT_MS=19
echo 'R03-001 can stm32-l1 055089'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L151C8T6，主题「CAN 隔离器/共模干扰错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-stm32-l1-error-002.md)
- [上一轮同类速查表 R02](./r02-stm32-l1-error-001.md)
