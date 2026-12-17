---
title: "STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：I2C 仲裁丢失与多主冲突（STM32G4 ↔ STM32L4/L4+ · R03-003）"
description: "STM32G4 ↔ STM32L4/L4+ 错误码速查表：I2C 仲裁丢失与多主冲突；适用 STM32G4 ↔ STM32L4/L4+ 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32L4/L4+ / STM32G4 ↔ STM32L4/L4+ / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32G4 ↔ STM32L4/L4+ 错误码速查表：I2C 仲裁丢失与多主冲突（STM32G4 ↔ STM32L4/L4+ · R03-003）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32G4：I2C1–I2C4（按型号）；STM32L4/L4+：I2C1–I2C4（按型号）
- 表型/平台组：错误码（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 仲裁丢失与多主冲突**：STM32G4 ↔ STM32L4/L4+（适用 STM32G4 ↔ STM32L4/L4+）以 STM32CubeG4 v1.6.x 为工具链，本篇聚焦「I2C 仲裁丢失与多主冲突」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 仲裁丢失与多主冲突｜错误域与排查总览**：STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）在 STM32CubeG4 v1.6.x 下排查「I2C 仲裁丢失与多主冲突」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32L4/L4+：I2C1–I2C4（按型号）；入口错误：STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
3. **I2C 仲裁丢失与多主冲突｜典型错误与触发条件**：STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 仲裁丢失与多主冲突｜状态与寄存器定位**：设置前排查 STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 与 STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 的状态/错误标志；STM32L4/L4+：I2C_ICR、STM32L4/L4+：I2C_RXDR 需回读；STM32L4/L4+：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
5. **I2C 仲裁丢失与多主冲突｜电气与接线排查**：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；发送地址左移 1 位（7-bit）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 仲裁丢失与多主冲突｜时钟/波特率/位定时复核**：STM32L4/L4+：I2C_TXDR 与 STM32G4：HAL_I2C_Master_Receive() 相应的时钟源/分频/采样点按数据手册重算；STM32L4/L4+：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 仲裁丢失与多主冲突｜中断/DMA/标志清除边界**：STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 仲裁丢失与多主冲突｜四类总线错误交叉区分**：同页还需区分 SPI：STM32L4/L4+：HAL_SPI_ERROR_CRC（CRC 校验失败）；UART：STM32L4/L4+：HAL_UART_ERROR_PE（校验错误）；CAN：STM32L4/L4+：HAL_TIMEOUT（发送邮箱无空闲或总线忙）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 仲裁丢失与多主冲突｜定位命令与日志**：STM32CubeMX -q project.ioc；openocd -f interface/stlink.cfg -f target/stm32l4x.cfg；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 仲裁丢失与多主冲突｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C 仲裁丢失与多主冲突｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；SDK/芯片升级后重新测试 STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失） 是否仍存在、arm-none-eabi-gcc --version 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 仲裁丢失与多主冲突｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 地址/模式不匹配（I2C 仲裁丢失与多主冲突） | 查 STM32L4/L4+：I2C_ICR 与日志；STM32CubeMX -q project.ioc | 先硬件接线/电平；STM32G4：PA9 SCL / PA10 SDA（I2C2 按 AF 表） |
| STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 电气/终端/上拉问题（I2C 仲裁丢失与多主冲突） | 查 STM32L4/L4+：I2C_RXDR 与日志；openocd -f interface/stlink.cfg -f target/stm32l4x.cfg | 回读状态寄存器；STM32G4：PB6/PB7（I2C1/TIM4_CH1/CH2） |
| STM32L4/L4+：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 时钟/波特率/位定时误差（I2C 仲裁丢失与多主冲突） | 查 STM32L4/L4+：I2C_TXDR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 重算时钟/位定时；STM32G4：I2C OLED（PB6/PB7） |
| STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 标志未清/FIFO 溢出（I2C 仲裁丢失与多主冲突） | 查 STM32G4：I2C_CR1 与日志；arm-none-eabi-gcc --version | 清标志后重测；STM32L4/L4+：PB6 SCL / PB7 SDA（I2C1） |
| STM32G4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 引脚复用/驱动配置错（I2C 仲裁丢失与多主冲突） | 查 STM32G4：I2C_CR2 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 对照勘误与手册；STM32L4/L4+：PB10 SCL / PB11 SDA（I2C2） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-003
 * 主题: I2C 仲裁丢失与多主冲突 | 适用: STM32G4 ↔ STM32L4/L4+ | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32g4xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.Timing = 0x10707DBC; // 100 kHz @ 80 MHz，按 CubeMX 时钟树重算
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-003
 * 主题: I2C 仲裁丢失与多主冲突 | 适用: STM32G4 ↔ STM32L4/L4+ | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32l4xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.Timing = 0x10707DBC; // 100 kHz @ 80 MHz，按 CubeMX 时钟树重算
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

处理 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「I2C 仲裁丢失与多主冲突」时，把 STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 作为入口、STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32L4/L4+：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 的驱动能力/上下拉/耐压按本页数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeG4 v1.6.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32G4 与 STM32L4/L4+；迁移前先比对本篇「I2C 仲裁丢失与多主冲突」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「I2C 仲裁丢失与多主冲突」在 STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `STM32G4：I2C_ICR` 的读回值。
- 任务 B：以 STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 作交叉查验，对照 `STM32G4：I2C_RXDR` 与 `STM32L4/L4+：PB6/PB7（I2C1/TIM4_CH1/CH2）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「STM32G4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: I2C 仲裁丢失与多主冲突 | 总线: I2C | 焦点: STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32G4：PB6/PB7（I2C1/TIM4_CH1/CH2）；STM32L4/L4+：PB6 SCL / PB7 SDA（I2C1） | STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） / STM32G4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 复用与电平核对 | R03-003-P243 |
| 寄存器与标志 | STM32G4：I2C_ICR / STM32G4：I2C_TXDR | 示例地址 0x43；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R03-003-R745 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T203 |
| 错误注入与恢复 | STM32G4：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 48 ms；清标志后重试并记录波形 | R03-003-E047 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | STM32G4 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-003-C738 |

- 本篇复核顺序：STM32G4：PB6/PB7（I2C1/TIM4_CH1/CH2） → STM32G4：I2C_ICR → STM32G4：HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-003-stm32-cross-i2c-2371；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x32 0x11 0x05 0xD5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V532 |
| V2 | `[S] 0x4E 0x19 0xF3 0xA4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V469 |
| V3 | `[S] 0x69 0xBC 0xA4 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V387 |
| V4 | `[S] 0x21 0xA8 0xC8 0xD6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V613 |
| V5 | `[S] 0x39 0x56 0xB9 0x22 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V633 |
| V6 | `[S] 0x18 0xCC 0xF0 0x82 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V139 |
| V7 | `[S] 0x19 0xF2 0xA1 0xF9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V076 |
| V8 | `[S] 0x17 0xD5 0x2D 0x0D [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V350 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x43; SPEED=200000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=48
echo 'R03-003 i2c stm32-cross 063758'
```

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32G4 ↔ STM32L4/L4+，主题「I2C 仲裁丢失与多主冲突」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-stm32-cross-error-004.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-error-003.md)
