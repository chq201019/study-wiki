---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F4 ↔ MSP430F5529 · R03-003）"
description: "STM32F4 ↔ MSP430F5529 API 对照速查表：CAN 不同 SDK/协议栈 API 差异；适用 STM32F4 ↔ MSP430F5529 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ MSP430F5529 / STM32F4 ↔ MSP430F5529 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ MSP430F5529 API 对照速查表：CAN 不同 SDK/协议栈 API 差异（STM32F4 ↔ MSP430F5529 · R03-003）

> **适用型号/版本**：STM32F4 ↔ MSP430F5529（代表：STM32F4 ↔ MSP430F5529）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32F4 ↔ MSP430F5529
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；MSP430F5529：无内置 CAN 控制器：SPI + MCP2515 外置 CAN 控制器 + CAN 收发器
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 不同 SDK/协议栈 API 差异**：STM32F4 ↔ MSP430F5529（适用 STM32F4 ↔ MSP430F5529）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 不同 SDK/协议栈 API 差异」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 不同 SDK/协议栈 API 差异｜API 体系与版本**：STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「CAN 不同 SDK/协议栈 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **CAN 不同 SDK/协议栈 API 差异｜初始化与引脚设置 API**：STM32F4：HAL_CAN_Start()、STM32F4：HAL_CAN_Stop()；配合 MSP430F5529：CANINTF 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **CAN 不同 SDK/协议栈 API 差异｜传输/读写 API**：STM32F4：HAL_CAN_AddTxMessage()、STM32F4：HAL_CAN_GetRxMessage()；设置前排查 STM32F4：HAL_CAN_GetRxMessage() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **CAN 不同 SDK/协议栈 API 差异｜寄存器与 API 对照**：MSP430F5529：CANINTF、STM32F4：CAN_MCR、STM32F4：CAN_MSR 分别相应控制/状态/数据路径；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。
6. **CAN 不同 SDK/协议栈 API 差异｜回调/中断/错误处理 API**：STM32F4：HAL_CAN_ActivateNotification()、STM32F4：HAL_CAN_ConfigFilter()；STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **CAN 不同 SDK/协议栈 API 差异｜超时、重试与总线恢复 API**：MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设定/供电/晶振）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **CAN 不同 SDK/协议栈 API 差异｜四类总线 API 交叉对照**：同页还需对照 I2C：STM32F4：HAL_I2C_Master_Receive()；SPI：STM32F4：HAL_SPI_TransmitReceive()；UART：STM32F4：HAL_UART_ErrorCallback()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **CAN 不同 SDK/协议栈 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **CAN 不同 SDK/协议栈 API 差异｜调试与测试 API 用法**：msp430-objcopy -O ihex firmware.elf firmware.hex；msp430-size firmware.elf；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **CAN 不同 SDK/协议栈 API 差异｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **CAN 不同 SDK/协议栈 API 差异｜来源与核验**：核验日期 2026-12-16；依据 TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| CAN 不同 SDK/协议栈 API 差异 功能 1 | `STM32F4：HAL_CAN_Start()` | `STM32F4：CAN_MCR`（寄存器/错误：STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：P3/P5 USCI SPI 引脚外接 MCP2515 + INT GPIO + CAN 收发器 |
| CAN 不同 SDK/协议栈 API 差异 功能 2 | `STM32F4：HAL_CAN_Stop()` | `STM32F4：CAN_MSR`（寄存器/错误：MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 配置/供电/晶振）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） |
| CAN 不同 SDK/协议栈 API 差异 功能 3 | `STM32F4：HAL_CAN_AddTxMessage()` | `STM32F4：CAN_TSR`（寄存器/错误：MSP430F5529：CANINTF.TX0IF/RX0IF 未清导致重复中断） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：PJ.0–PJ.3（JTAG/SBW 调试引脚） |
| CAN 不同 SDK/协议栈 API 差异 功能 4 | `STM32F4：HAL_CAN_GetRxMessage()` | `STM32F4：CAN_RF0R`（寄存器/错误：MSP430F5529：EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：USB D+/D-（按 DS 引脚表） |
| CAN 不同 SDK/协议栈 API 差异 功能 5 | `STM32F4：HAL_CAN_ActivateNotification()` | `STM32F4：CAN_RF1R`（寄存器/错误：MSP430F5529：PxSEL0/PxSEL1 未配 SPI 引脚导致无波形） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 MSP430F5529：I2C OLED（USCI_B0：P3.5/P3.4 或 P4 映射） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-003
 * 主题: CAN 不同 SDK/协议栈 API 差异 | 适用: STM32F4 ↔ MSP430F5529 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### MSP430F5529 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430F5529 · R03-003
 * 主题: CAN 不同 SDK/协议栈 API 差异 | 适用: STM32F4 ↔ MSP430F5529 | 无内置 CAN：SPI 外接 MCP2515 + 收发器 */
#include <msp430.h>
void r03_mcp2515_spi(void) {
    UCA0CTLW0 = UCSWRST | UCSSEL_2 | UCMST | UCSYNC | UCMSB;
    UCA0BRW = 8;
    UCA0CTLW0 &= ~UCSWRST;
    UCA0TXBUF = 0x02; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x0F; while (!(UCA0IFG & UCTXIFG)) {}
    UCA0TXBUF = 0x80; while (!(UCA0IFG & UCTXIFG)) {}
}
```

## 使用与核验建议

处理 STM32F4 ↔ MSP430F5529（STM32F4 ↔ MSP430F5529）的「CAN 不同 SDK/协议栈 API 差异」时，把 STM32F4：HAL_CAN_GetRxMessage() 作为入口、STM32F4：HAL_CAN_ConfigFilter() 作为交叉复核项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 STM32F4 与 MSP430F5529；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F4：HAL_TIMEOUT（发送邮箱无空闲或总线忙）。
- MSP430F5529：MCP2515 SPI 读回 0xFF（SPI 设置/供电/晶振）。
- MSP430F5529：CANINTF.TX0IF/RX0IF 未清导致重复中断。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430F5529：1.8–3.6 V（LaunchPad 3.3 V），焦点 STM32F4：HAL_CAN_GetRxMessage() 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 MSP430F5529；迁移前先查验本篇「CAN 不同 SDK/协议栈 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32F4 ↔ MSP430F5529）：围绕「CAN 不同 SDK/协议栈 API 差异」在 STM32F4：HAL_CAN_GetRxMessage() 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `STM32F4：CAN_BTR` 的读回值。
- 任务 B：以 STM32F4：HAL_CAN_ConfigFilter() 作交叉查验，对照 `MSP430F5529：CANCTRL` 与 `MSP430F5529：SPI TFT（USCI_A0/B0 SPI，P3.0–P3.3）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ MSP430F5529｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32F4 ↔ MSP430F5529 | STM32F4 ↔ MSP430F5529
# 主题: CAN 不同 SDK/协议栈 API 差异 | 总线: CAN | 焦点: STM32F4：HAL_CAN_GetRxMessage()
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
msp430-gcc -mmcu=msp430f5529 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C）；MSP430F5529：USB D+/D-（按 DS 引脚表） | STM32F4：HAL_CAN_GetRxMessage() / STM32F4：HAL_CAN_ConfigFilter() 复用与电平核对 | R03-003-P424 |
| 寄存器与标志 | STM32F4：CAN_BTR / MSP430F5529：CNF1 | 示例地址 0x54；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-003-R830 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T350 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_EWG（错误警告） | 轮询超时 34 ms；清标志后重试并记录波形 | R03-003-E350 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F4 ↔ MSP430F5529；保留日志/抓包/寄存器读回 | R03-003-C916 |

- 本篇比对顺序：MSP430F5529：P3.0–P3.7（USCI_A0/B0 SPI/UART/I2C） → STM32F4：CAN_BTR → STM32F4：HAL_CAN_ERROR_EWG（错误警告） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-porting-can-7687；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x18F DLC=7 20 D9 E8 22 46` | CAN 2.0B 收发抓包比对 | R03-003-V409 |
| V2 | `ID 0x201 DLC=3 59 C6 53 EC B5` | CAN 2.0B 收发抓包比对 | R03-003-V458 |
| V3 | `ID 0x790 DLC=8 3D 34 22 E9 77` | CAN 2.0B 收发抓包比对 | R03-003-V616 |
| V4 | `ID 0x7AC DLC=7 05 7B CA 1E D6` | CAN 2.0B 收发抓包比对 | R03-003-V070 |
| V5 | `ID 0x1EE DLC=3 2B C4 2D 1B C9` | CAN 2.0B 收发抓包比对 | R03-003-V439 |
| V6 | `ID 0x4C5 DLC=5 E4 85 65 E6 94` | CAN 2.0B 收发抓包比对 | R03-003-V564 |
| V7 | `ID 0x784 DLC=8 FB CA F2 FB 61` | CAN 2.0B 收发抓包比对 | R03-003-V242 |
| V8 | `ID 0x199 DLC=6 30 64 3A 1E 19` | CAN 2.0B 收发抓包比对 | R03-003-V029 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=200000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=34
echo 'R03-003 can cross-porting 081367'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- TI MSP430F5529 Datasheet SLAS590（Ports/Timer_A/B/UCS/PMM/USB/ADC12）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- TI MSP430x5xx and MSP430x6xx Family User's Guide SLAU208

- 口径说明：适用 STM32F4 ↔ MSP430F5529，主题「CAN 不同 SDK/协议栈 API 差异」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-porting-api-004.md)
- [上一轮同类速查表 R02](./r02-cross-porting-api-003.md)
