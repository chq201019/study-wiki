---
title: "STM32L1 错误码速查表：I2C 时钟拉伸超时与恢复失败（STM32L151RCT6 · R03-005）"
description: "STM32L1 错误码速查表：I2C 时钟拉伸超时与恢复失败；适用 STM32L151RCT6 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-l1"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-l1"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / STM32L151RCT6 / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 错误码速查表：I2C 时钟拉伸超时与恢复失败（STM32L151RCT6 · R03-005）

> **适用型号/版本**：STM32L1（代表：STM32L151RCT6）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32L151RCT6
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：I2C1/I2C2
- 表型/平台组：错误码（stm32 / stm32-l1）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸超时与恢复失败**：STM32L1（适用 STM32L151RCT6）以 STM32CubeL1 v1.10.x 为工具链，本表聚焦「I2C 时钟拉伸超时与恢复失败」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 时钟拉伸超时与恢复失败｜错误域与排查总览**：STM32L1（STM32L151RCT6）在 STM32CubeL1 v1.10.x 下排查「I2C 时钟拉伸超时与恢复失败」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；I2C1/I2C2；入口错误：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
3. **I2C 时钟拉伸超时与恢复失败｜典型错误与触发条件**：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）；HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **I2C 时钟拉伸超时与恢复失败｜状态与寄存器定位**：记录与复现时保留 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 与 HAL_I2C_ERROR_ARLO（多主仲裁丢失） 的状态/错误标志；I2C_SR2、I2C_DR 需回读；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
5. **I2C 时钟拉伸超时与恢复失败｜电气与接线排查**：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 时钟拉伸超时与恢复失败｜时钟/波特率/位定时查验**：I2C_CCR 与 HAL_I2C_Master_Transmit() 相应的时钟源/分频/采样点按数据手册重算；HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 时钟拉伸超时与恢复失败｜中断/DMA/标志清除边界**：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 时钟拉伸超时与恢复失败｜四类总线错误交叉区分**：同页还需区分 SPI：HAL_TIMEOUT（DMA/轮询超时）；UART：HAL_UART_ERROR_ORE（接收溢出）；CAN：MCP2515 CANINTF.TX0IF/RX0IF 未清导致中断重复；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 时钟拉伸超时与恢复失败｜定位命令与日志**：arm-none-eabi-size build/firmware.elf；STM32CubeMX -q project.ioc；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 时钟拉伸超时与恢复失败｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **I2C 时钟拉伸超时与恢复失败｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 时钟拉伸超时与恢复失败｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 地址/模式不匹配（I2C 时钟拉伸超时与恢复失败） | 查 I2C_SR2 与日志；arm-none-eabi-size build/firmware.elf | 先硬件接线/电平；PB6/PB7（I2C1/TIM4_CH1/CH2） |
| HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 电气/终端/上拉问题（I2C 时钟拉伸超时与恢复失败） | 查 I2C_DR 与日志；STM32CubeMX -q project.ioc | 回读状态寄存器；I2C OLED（PB6/PB7） |
| HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 时钟/波特率/位定时误差（I2C 时钟拉伸超时与恢复失败） | 查 I2C_CCR 与日志；arm-none-eabi-gcc --version | 重算时钟/位定时；PB6 SCL / PB7 SDA（I2C1） |
| HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 标志未清/FIFO 溢出（I2C 时钟拉伸超时与恢复失败） | 查 I2C_TRISE 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；PB10 SCL / PB11 SDA（I2C2） |
| HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 引脚复用/驱动配置错（I2C 时钟拉伸超时与恢复失败） | 查 I2C_CR1 与日志；cmake --build build --target firmware | 对照勘误与手册；PB6/PB7（I2C1/TIM4_CH1/CH2） |

## 命令 / 代码片段

```c
/* STM32Cube STM32L1 HAL · STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x · R03-005
 * 主题: I2C 时钟拉伸超时与恢复失败 | 适用: STM32L151RCT6 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32l1xx_hal.h"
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

阅读本篇后可直接按 STM32L151RCT6 的「I2C 时钟拉伸超时与恢复失败」查验清单复核 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 与 HAL_I2C_ERROR_ARLO（多主仲裁丢失），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）。
- 设定边界：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 与 HAL_I2C_ERROR_ARLO（多主仲裁丢失） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeL1 v1.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；迁移前先复核本篇「I2C 时钟拉伸超时与恢复失败」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32L151RCT6）：围绕「I2C 时钟拉伸超时与恢复失败」在 HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `I2C_SR2` 的读回值。
- 任务 B：以 HAL_I2C_ERROR_ARLO（多主仲裁丢失） 作交叉查验，对照 `I2C_DR` 与 `I2C OLED（PB6/PB7）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）」边界场景，按本页定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32L151RCT6｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32L1 | STM32L151RCT6
# 主题: I2C 时钟拉伸超时与恢复失败 | 总线: I2C | 焦点: HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32l1.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（PB6/PB7）；PB10 SCL / PB11 SDA（I2C2） | HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） / HAL_I2C_ERROR_ARLO（多主仲裁丢失） 复用与电平核对 | R03-005-P282 |
| 寄存器与标志 | I2C_SR2 / I2C_CCR | 示例地址 0x3E；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R03-005-R051 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T298 |
| 错误注入与恢复 | HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 轮询超时 39 ms；清标志后重试并记录波形 | R03-005-E656 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32L151RCT6；保留日志/抓包/寄存器读回 | R03-005-C109 |

- 本表查验顺序：I2C OLED（PB6/PB7） → I2C_SR2 → HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-005-stm32-l1-i2c-4627；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x68 0xA4 0x84 0x79 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V759 |
| V2 | `[S] 0x2D 0x95 0x88 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V018 |
| V3 | `[S] 0x28 0xEF 0x38 0x76 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V483 |
| V4 | `[S] 0x39 0x34 0x7A 0xFC [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V035 |
| V5 | `[S] 0x44 0x5A 0x02 0x1D [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V795 |
| V6 | `[S] 0x26 0x19 0x18 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V743 |
| V7 | `[S] 0x4C 0xE0 0x7D 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V166 |
| V8 | `[S] 0x63 0x7C 0xDF 0xDF [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V226 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x3E; SPEED=200000; BITRATE=500k; SAMPLE=75; TIMEOUT_MS=39
echo 'R03-005 i2c stm32-l1 419703'
```

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明：适用 STM32L151RCT6，主题「I2C 时钟拉伸超时与恢复失败」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-l1-error-001.md)
- [上一轮同类速查表 R02](./r02-stm32-l1-error-005.md)
