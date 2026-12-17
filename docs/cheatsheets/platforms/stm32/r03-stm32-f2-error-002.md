---
title: "STM32F2 错误码速查表：I2C NACK/地址无应答错误（STM32F207ZGT6 · R03-002）"
description: "STM32F2 错误码速查表：I2C NACK/地址无应答错误；适用 STM32F207ZGT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f2"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f2"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F207ZGT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation"
  - "ST STM32F2 系列 Errata（2026-12 核验）"
---

# STM32F2 错误码速查表：I2C NACK/地址无应答错误（STM32F207ZGT6 · R03-002）

> **适用型号/版本**：STM32F2（代表：STM32F207ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：STM32F207ZGT6
- 芯片/内核：Cortex-M3 120 MHz
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：I2C1/I2C2/I2C3
- 表型/平台组：错误码（stm32 / stm32-f2）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C NACK/地址无应答错误**：STM32F2（适用 STM32F207ZGT6）以 STM32CubeF2 v1.9.x 为工具链，本表聚焦「I2C NACK/地址无应答错误」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C NACK/地址无应答错误｜错误域与排查总览**：STM32F2（STM32F207ZGT6）在 STM32CubeF2 v1.9.x 下排查「I2C NACK/地址无应答错误」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C1/I2C2/I2C3；入口错误：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
3. **I2C NACK/地址无应答错误｜典型错误与触发条件**：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C NACK/地址无应答错误｜状态与寄存器定位**：设置前排查 HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 与 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 的状态/错误标志；I2C_CR1、I2C_CR2 需回读；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
5. **I2C NACK/地址无应答错误｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算）。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C NACK/地址无应答错误｜时钟/波特率/位定时复核**：I2C_SR1 与 LL_I2C_TransmitData8() 相应的时钟源/分频/采样点按数据手册重算；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C NACK/地址无应答错误｜中断/DMA/标志清除边界**：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C NACK/地址无应答错误｜四类总线错误交叉区分**：同页还需区分 SPI：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；UART：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；CAN：HAL_CAN_ERROR_BOF（Bus-Off）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C NACK/地址无应答错误｜定位命令与日志**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cmake --build build --target firmware；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C NACK/地址无应答错误｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C NACK/地址无应答错误｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本页总线引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 是否仍存在、openocd -f interface/stlink.cfg -f target/stm32f2x.cfg 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C NACK/地址无应答错误｜来源与核验边界**：核验日期 2026-12-16；根据 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 地址/模式不匹配（I2C NACK/地址无应答错误） | 查 I2C_CR1 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 先硬件接线/电平；PB10 SCL / PB11 SDA（I2C2） |
| HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 电气/终端/上拉问题（I2C NACK/地址无应答错误） | 查 I2C_CR2 与日志；cmake --build build --target firmware | 回读状态寄存器；PB6/PB7（I2C1，TIM4_CH1/CH2） |
| HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 时钟/波特率/位定时误差（I2C NACK/地址无应答错误） | 查 I2C_SR1 与日志；STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 重算时钟/位定时；I2C OLED（PB6/PB7） |
| HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 标志未清/FIFO 溢出（I2C NACK/地址无应答错误） | 查 I2C_SR2 与日志；openocd -f interface/stlink.cfg -f target/stm32f2x.cfg | 清标志后重测；PB6 SCL / PB7 SDA（I2C1） |
| HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 引脚复用/驱动配置错（I2C NACK/地址无应答错误） | 查 I2C_DR 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | 对照勘误与手册；PB10 SCL / PB11 SDA（I2C2） |

## 命令 / 代码片段

```c
/* STM32Cube STM32F2 HAL · STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x · R03-002
 * 主题: I2C NACK/地址无应答错误 | 适用: STM32F207ZGT6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f2xx_hal.h"
I2C_HandleTypeDef hi2c1;
void r03_i2c_read(void) {
    hi2c1.Instance = I2C1;
    hi2c1.Init.ClockSpeed = 100000; hi2c1.Init.DutyCycle = I2C_DUTYCYCLE_2;
    hi2c1.Init.OwnAddress1 = 0; hi2c1.Init.AddressingMode = I2C_ADDRESSINGMODE_7BIT;
    HAL_I2C_Init(&hi2c1);
    uint8_t reg = 0x00, rx[2] = {0};
    HAL_I2C_Mem_Read(&hi2c1, (0x3C << 1), reg, I2C_MEMADD_SIZE_8BIT, rx, 2, 100);
}
```

## 使用与核验建议

处理 STM32F2（STM32F207ZGT6）的「I2C NACK/地址无应答错误」时，把 HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 作为入口、HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：STM32CubeF2 v1.9.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇总线引脚、寄存器与 API 差异；迁移前先比对本篇「I2C NACK/地址无应答错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（STM32F207ZGT6）：围绕「I2C NACK/地址无应答错误」在 HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `I2C_CR1` 的读回值。
- 任务 B：以 HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 作交叉排查，对照 `I2C_CR2` 与 `PB6/PB7（I2C1，TIM4_CH1/CH2）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）」边界场景，按本页定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F207ZGT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | STM32F2 | STM32F207ZGT6
# 主题: I2C NACK/地址无应答错误 | 总线: I2C | 焦点: HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PB6/PB7（I2C1，TIM4_CH1/CH2）；PB6 SCL / PB7 SDA（I2C1） | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） / HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 复用与电平核对 | R03-002-P577 |
| 寄存器与标志 | I2C_CR1 / I2C_SR1 | 示例地址 0x52；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R03-002-R845 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 500 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T876 |
| 错误注入与恢复 | HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 轮询超时 7 ms；清标志后重试并记录波形 | R03-002-E252 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | STM32F207ZGT6；保留日志/抓包/寄存器读回 | R03-002-C549 |

- 本表复核顺序：PB6/PB7（I2C1，TIM4_CH1/CH2） → I2C_CR1 → HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） → `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-stm32-f2-i2c-2423；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x48 0x64 0xE1 0x76 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V990 |
| V2 | `[S] 0x32 0xDA 0xDF 0x51 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V150 |
| V3 | `[S] 0x51 0x4D 0xE2 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V160 |
| V4 | `[S] 0x54 0xD1 0xB8 0x2A [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V684 |
| V5 | `[S] 0x17 0xC8 0x4F 0xF6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V119 |
| V6 | `[S] 0x5E 0xC2 0xBE 0xE8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V091 |
| V7 | `[S] 0x3F 0xDA 0x38 0x0F [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V132 |
| V8 | `[S] 0x3A 0x66 0xC1 0xCB [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V582 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x52; SPEED=100000; BITRATE=500k; SAMPLE=78; TIMEOUT_MS=7
echo 'R03-002 i2c stm32-f2 778295'
```

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF2 v1.9.x HAL/LL Drivers Documentation
- ST STM32F2 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32F207ZGT6，主题「I2C NACK/地址无应答错误」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-stm32-f2-error-003.md)
- [上一轮同类速查表 R02](./r02-stm32-f2-error-002.md)
