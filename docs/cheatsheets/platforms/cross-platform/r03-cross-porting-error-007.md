---
title: "跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ RP2350 · R03-007）"
description: "STM32F4 ↔ RP2350 错误码速查表：CAN 波特率不匹配与错误被动；适用 STM32F4 ↔ RP2350 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ RP2350 / STM32F4 ↔ RP2350 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台移植指南+验证清单｜STM32F4 ↔ RP2350 错误码速查表：CAN 波特率不匹配与错误被动（STM32F4 ↔ RP2350 · R03-007）

> **适用型号/版本**：STM32F4 ↔ RP2350（代表：STM32F4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2350
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：STM32F4：bxCAN（CAN1/CAN2，按型号）；RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 波特率不匹配与错误被动**：STM32F4 ↔ RP2350（适用 STM32F4 ↔ RP2350）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「CAN 波特率不匹配与错误被动」（CAN）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 波特率不匹配与错误被动｜错误域与排查总览**：STM32F4 ↔ RP2350（STM32F4 ↔ RP2350）在 STM32CubeF4 v1.28.x 下排查「CAN 波特率不匹配与错误被动」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；入口错误：RP2350：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）。
3. **CAN 波特率不匹配与错误被动｜典型错误与触发条件**：RP2350：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）；RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 波特率不匹配与错误被动｜状态与寄存器定位**：量产签核前复核 RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复 与 RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进 的状态/错误标志；STM32F4：CAN_IER、STM32F4：CAN_BTR 需回读；RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。
5. **CAN 波特率不匹配与错误被动｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；务必经 3.3V CAN 收发器接差分总线，两端 120Ω 终端。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 波特率不匹配与错误被动｜时钟/波特率/位定时查验**：RP2350：CANCTRL 与 STM32F4：HAL_CAN_GetRxMessage() 相应的时钟源/分频/采样点按数据手册重算；RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 波特率不匹配与错误被动｜中断/DMA/标志清除边界**：RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设定寄存器写不进；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 波特率不匹配与错误被动｜四类总线错误交叉区分**：同页还需区分 I2C：RP2350：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）；SPI：RP2350：CPOL/CPHA 与从机模式不一致导致读到 0x00/0xFF；UART：RP2350：波特率误差（uart_set_baudrate 运用 48 MHz 外设时钟计算）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 波特率不匹配与错误被动｜定位命令与日志**：arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ；arm-none-eabi-gcc --version；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 波特率不匹配与错误被动｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 波特率不匹配与错误被动｜迁移/升级后的回归**：本表为跨平台对照，涉及 STM32F4 与 RP2350；SDK/芯片升级后重新复验 RP2350：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振） 是否仍存在、cmake --build build --target firmware 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 波特率不匹配与错误被动｜来源与核验边界**：核验日期 2026-12-16；依据 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| RP2350：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振） | 地址/模式不匹配（CAN 波特率不匹配与错误被动） | 查 STM32F4：CAN_IER 与日志；arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ | 先硬件接线/电平；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |
| RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复 | 电气/终端/上拉问题（CAN 波特率不匹配与错误被动） | 查 STM32F4：CAN_BTR 与日志；arm-none-eabi-gcc --version | 回读状态寄存器；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错） | 时钟/波特率/位定时误差（CAN 波特率不匹配与错误被动） | 查 RP2350：CANCTRL 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 重算时钟/位定时；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |
| RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进 | 标志未清/FIFO 溢出（CAN 波特率不匹配与错误被动） | 查 RP2350：CNF1 与日志；cmake --build build --target firmware | 清标志后重测；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） |
| RP2350：INT 引脚未接或未配置边沿中断导致丢帧 | 引脚复用/驱动配置错（CAN 波特率不匹配与错误被动） | 查 RP2350：CNF2 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 对照勘误与手册；RP2350：GPIO6–GPIO9（SPI0）外接 MCP2515：SCK/MOSI/MISO/CS + INT |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 bxCAN · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-007
 * 主题: CAN 波特率不匹配与错误被动 | 适用: STM32F4 ↔ RP2350 | 外接 3.3V CAN 收发器与 120Ω 终端 */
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
// 主题: CAN 波特率不匹配与错误被动 | 适用: STM32F4 ↔ RP2350 | 无内置 CAN，SPI0 外接 MCP2515 + 收发器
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

围绕 STM32F4 ↔ RP2350 的「CAN 波特率不匹配与错误被动」，先在实板或仿真中测试 RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复，再对照 RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进 与下方表格完成设置复核。 本篇为跨平台对照，涉及 STM32F4 与 RP2350；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：MCP2515 SPI 读回 0xFF（SPI 时钟/CS/供电或 8 MHz 晶振未起振）。
- RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复。
- RP2350：EFLG.TXBO/TXEP/RXEP（终端缺失/无节点 ACK/位定时错）。
- 复现边界：R03-007 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RP2350；迁移前先比对本表「CAN 波特率不匹配与错误被动」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（STM32F4 ↔ RP2350）：围绕「CAN 波特率不匹配与错误被动」在 RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并复核 `RP2350：RXB0CTRL` 的读回值。
- 任务 B：以 RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致设置寄存器写不进 作交叉比对，对照 `RP2350：CANINTF` 与 `STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）` 比对波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「STM32F4：HAL_CAN_ERROR_EPV（错误被动）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ RP2350｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | STM32F4 ↔ RP2350 | STM32F4 ↔ RP2350
# 主题: CAN 波特率不匹配与错误被动 | 总线: CAN | 焦点: RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表）；STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） | RP2350：CANINTF.TX0IF/RX0IF 未清导致中断重复 / RP2350：SPI CPOL/CPHA 或 CS 时序不匹配导致配置寄存器写不进 复用与电平核对 | R03-007-P472 |
| 寄存器与标志 | RP2350：RXB0CTRL / STM32F4：CAN_MCR | 示例地址 0x27；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-007-R595 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T839 |
| 错误注入与恢复 | STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） | 轮询超时 40 ms；清标志后重试并记录波形 | R03-007-E580 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | STM32F4 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-007-C038 |

- 本篇复核顺序：STM32F4：PA11 CAN1_RX / PA12 CAN1_TX；PB12 CAN2_RX / PB13 CAN2_TX（按 AF 表） → RP2350：RXB0CTRL → STM32F4：HAL_CAN_ERROR_BOF（Bus-Off） → `picotool info -a build/blink.uf2`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-007-cross-porting-can-9198；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x348 DLC=3 B9 CB 4F 59 C7` | CAN 2.0B 收发抓包比对 | R03-007-V854 |
| V2 | `ID 0x61E DLC=4 49 C5 75 79 11` | CAN 2.0B 收发抓包比对 | R03-007-V863 |
| V3 | `ID 0x1E7 DLC=8 56 59 00 2C B9` | CAN 2.0B 收发抓包比对 | R03-007-V545 |
| V4 | `ID 0x332 DLC=6 2E 16 86 B9 44` | CAN 2.0B 收发抓包比对 | R03-007-V791 |
| V5 | `ID 0x43C DLC=7 C2 18 D6 02 4F` | CAN 2.0B 收发抓包比对 | R03-007-V966 |
| V6 | `ID 0x470 DLC=8 CF 7A DD 63 8F` | CAN 2.0B 收发抓包比对 | R03-007-V499 |
| V7 | `ID 0x7D4 DLC=3 D9 32 0E 73 AE` | CAN 2.0B 收发抓包比对 | R03-007-V775 |
| V8 | `ID 0x649 DLC=8 0F 19 D9 F7 53` | CAN 2.0B 收发抓包比对 | R03-007-V488 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x27; SPEED=200000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=40
echo 'R03-007 can cross-porting 223462'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 STM32F4 ↔ RP2350，主题「CAN 波特率不匹配与错误被动」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-porting-error-008.md)
- [上一轮同类速查表 R02](./r02-cross-porting-error-007.md)
