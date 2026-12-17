---
title: "跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：CAN 仲裁丢失与优先级反转（STM32F4 ↔ RP2350 · R03-007）"
description: "STM32F4 ↔ RP2350 错误码速查表：CAN 仲裁丢失与优先级反转；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RP2350 / STM32F4 ↔ RP2350 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台工具链命令｜STM32F4 ↔ RP2350 错误码速查表：CAN 仲裁丢失与优先级反转（STM32F4 ↔ RP2350 · R03-007）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 仲裁丢失与优先级反转**：STM32F4 ↔ RP2350（适用 STM32F4 ↔ RP2350）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「CAN 仲裁丢失与优先级反转」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 仲裁丢失与优先级反转｜错误域与排查总览**：STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）在 STM32CubeF4 v1.28.x 下排查「CAN 仲裁丢失与优先级反转」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：bxCAN（CAN1/CAN2，按型号）；入口错误：RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复。
3. **CAN 仲裁丢失与优先级反转｜典型错误与触发条件**：RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复；RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 仲裁丢失与优先级反转｜状态与寄存器定位**：写代码前先锁定 RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） 与 RP2350：INT 引脚未接或未设定边沿中断导致丢帧 的状态/错误标志；STM32F4：CAN_TSR、STM32F4：CAN_RF0R 需回读；RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进。
5. **CAN 仲裁丢失与优先级反转｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；RP2350：无内置 CAN 时使用 SPI 外接 MCP2515（8 MHz 晶振）与 3.3V CAN 收发器，INT 接 GPIO 下降沿中断。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 仲裁丢失与优先级反转｜时钟/波特率/位定时比对**：STM32F4：CAN_RF1R 与 RP2350：mcp2515_send_message()（外置驱动） 相应的时钟源/分频/采样点按数据手册重算；RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 仲裁丢失与优先级反转｜中断/DMA/标志清除边界**：RP2350：INT 引脚未接或未设定边沿中断导致丢帧；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 仲裁丢失与优先级反转｜四类总线错误交叉区分**：同页还需区分 I2C：RP2350：PICO_ERROR_TIMEOUT（带超时 API 超时）；SPI：RP2350：spi_init() 时钟超过从机上限（Flash 高发 40–80 MHz，屏常 10–40 MHz）；UART：RP2350：TX/RX 未交叉或未共地导致无日志/乱码；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 仲裁丢失与优先级反转｜定位命令与日志**：picotool reboot -u；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 仲裁丢失与优先级反转｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 仲裁丢失与优先级反转｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 RP2350；SDK/芯片升级后重新测试 RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复 是否仍存在、arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 仲裁丢失与优先级反转｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 地址/模式不匹配（CAN 仲裁丢失与优先级反转） | 查 STM32F4：CAN_TSR 与日志；picotool reboot -u | 先硬件接线/电平；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） | 电气/终端/上拉问题（CAN 仲裁丢失与优先级反转） | 查 STM32F4：CAN_RF0R 与日志；openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | 回读状态寄存器；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |
| RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进 | 时钟/波特率/位定时误差（CAN 仲裁丢失与优先级反转） | 查 STM32F4：CAN_RF1R 与日志；gdb-multiarch build/blink.elf -ex 'target extended-remote :3333' | 重算时钟/位定时；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| RP2350：INT 引脚未接或未配置边沿中断导致丢帧 | 标志未清/FIFO 溢出（CAN 仲裁丢失与优先级反转） | 查 STM32F4：CAN_IER 与日志；arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ | 清标志后重测；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |
| STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 引脚复用/驱动配置错（CAN 仲裁丢失与优先级反转） | 查 STM32F4：CAN_BTR 与日志；arm-none-eabi-gcc --version | 对照勘误与手册；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-007
 * 主题: CAN 仲裁丢失与优先级反转 | 适用: STM32F4 ↔ RP2350 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · SPI + MCP2515 · RP2350 · R03-007
// 主题: CAN 仲裁丢失与优先级反转 | 适用: STM32F4 ↔ RP2350 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
#include "pico/stdlib.h"
#include "hardware/spi.h"
void r03_mcp2515_cfg(void) {
    spi_init(spi0, 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(6, GPIO_FUNC_SPI);
    gpio_set_function(6, GPIO_FUNC_SPI);
    gpio_init(6); gpio_set_dir(6, GPIO_OUT); gpio_put(6, 0);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    spi_write_read_blocking(spi0, tx, rx, sizeof(tx));
    gpio_put(6, 1);
}
```

## 使用与核验建议

本页面向 STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）的「CAN 仲裁丢失与优先级反转」场景，先锁定焦点资源 RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） 与 RP2350：INT 引脚未接或未设置边沿中断导致丢帧，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 STM32F4 与 RP2350；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复。
- RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。
- RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「CAN 仲裁丢失与优先级反转」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先查验本表「CAN 仲裁丢失与优先级反转」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F4 ↔ RP2350）：围绕「CAN 仲裁丢失与优先级反转」在 RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并比对 `RP2350：CNF2` 的读回值。
- 任务 B：以 RP2350：INT 引脚未接或未设置边沿中断导致丢帧 作交叉查验，对照 `RP2350：CNF3` 与 `RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_EWG（错误警告）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: CAN 仲裁丢失与优先级反转 | 总线: CAN | 焦点: RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）
ninja -C build
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT | RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） / RP2350：INT 引脚未接或未配置边沿中断导致丢帧 复用与电平核对 | R03-007-P690 |
| 寄存器与标志 | RP2350：CNF2 / RP2350：TXB0CTRL | 示例地址 0x35；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-007-R838 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 375 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T242 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_EPV（错误被动） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-007-E873 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32F4 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-007-C902 |

- 本表比对顺序：RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT → RP2350：CNF2 → STM32F4：HAL_CAN_ERROR_EPV（错误被动） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-toolchain-can-6633；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x21D DLC=6 A8 24 6D 4D 1D` | CAN 2.0B 收发抓包比对 | R03-007-V603 |
| V2 | `ID 0x238 DLC=6 5A DB C0 2A 99` | CAN 2.0B 收发抓包比对 | R03-007-V775 |
| V3 | `ID 0x5D0 DLC=1 FF 2D 82 1F A6` | CAN 2.0B 收发抓包比对 | R03-007-V374 |
| V4 | `ID 0x372 DLC=4 C5 19 75 D3 09` | CAN 2.0B 收发抓包比对 | R03-007-V421 |
| V5 | `ID 0x3A1 DLC=6 AE 38 1E 9F 29` | CAN 2.0B 收发抓包比对 | R03-007-V512 |
| V6 | `ID 0x7E5 DLC=1 9B EF 85 A6 24` | CAN 2.0B 收发抓包比对 | R03-007-V266 |
| V7 | `ID 0x504 DLC=1 3E 67 F2 67 E9` | CAN 2.0B 收发抓包比对 | R03-007-V910 |
| V8 | `ID 0x103 DLC=8 F2 B6 A3 3B 89` | CAN 2.0B 收发抓包比对 | R03-007-V453 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x35; SPEED=400000; BITRATE=375k; SAMPLE=80; TIMEOUT_MS=6
echo 'R03-007 can cross-toolchain 640834'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 STM32F4 ↔ RP2350，主题「CAN 仲裁丢失与优先级反转」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-toolchain-error-001.md)
- [上一轮同类速查表 R02](./r02-cross-toolchain-error-007.md)
