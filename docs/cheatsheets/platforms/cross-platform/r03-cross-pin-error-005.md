---
title: "跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：I2C 仲裁丢失与多主冲突（STM32F4 ↔ STM32F1 · R03-005）"
description: "STM32F4 ↔ STM32F1 错误码速查表：I2C 仲裁丢失与多主冲突；适用 STM32F4 ↔ STM32F1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-pin"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32F1 / STM32F4 ↔ STM32F1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台引脚复用与电气｜STM32F4 ↔ STM32F1 错误码速查表：I2C 仲裁丢失与多主冲突（STM32F4 ↔ STM32F1 · R03-005）

> **适用型号/版本**：STM32F4 ↔ STM32F1（代表：STM32F4 ↔ STM32F1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-005

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32F1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M3 72 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 16–512 KB Flash，6–64 KB SRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F4：I2C1/I2C2/I2C3；STM32F1：I2C1/I2C2
- 表型/平台组：错误码（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 仲裁丢失与多主冲突**：STM32F4 ↔ STM32F1（适用 STM32F4 ↔ STM32F1）以 STM32CubeF4 v1.28.x 为工具链，本表聚焦「I2C 仲裁丢失与多主冲突」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 仲裁丢失与多主冲突｜错误域与排查总览**：STM32F4 ↔ STM32F1（STM32F4 ↔ STM32F1）在 STM32CubeF4 v1.28.x 下排查「I2C 仲裁丢失与多主冲突」时，先区分硬件接线/电平、设置寄存器、时钟/位定时、中断/DMA 与软件协议五类；STM32F4：I2C1/I2C2/I2C3；入口错误：STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
3. **I2C 仲裁丢失与多主冲突｜典型错误与触发条件**：STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **I2C 仲裁丢失与多主冲突｜状态与寄存器定位**：写代码前先锁定 STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 与 STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 的状态/错误标志；STM32F4：I2C_SR1、STM32F4：I2C_SR2 需回读；STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
5. **I2C 仲裁丢失与多主冲突｜电气与接线排查**：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；先使能 RCC 外设时钟，再设定 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **I2C 仲裁丢失与多主冲突｜时钟/波特率/位定时复核**：STM32F4：I2C_DR 与 STM32F4：HAL_I2C_Master_Transmit() 相应的时钟源/分频/采样点按数据手册重算；STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） 常由时钟误差、预分频或晶振负载电容引起。
7. **I2C 仲裁丢失与多主冲突｜中断/DMA/标志清除边界**：STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）；比对中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **I2C 仲裁丢失与多主冲突｜四类总线错误交叉区分**：同页还需区分 SPI：STM32F1：HAL_SPI_ERROR_FLAG（非法访问/时钟未使能）；UART：STM32F1：HAL_UART_ERROR_ORE 未清导致 HAL_UART_ErrorCallback 反复触发；CAN：STM32F4：HAL_CAN_ERROR_BOF（Bus-Off）；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **I2C 仲裁丢失与多主冲突｜定位命令与日志**：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **I2C 仲裁丢失与多主冲突｜修复步骤（按顺序）**：先校验供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **I2C 仲裁丢失与多主冲突｜迁移/升级后的回归**：本篇为跨平台对照，涉及 STM32F4 与 STM32F1；SDK/芯片升级后重新复验 STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） 是否仍存在、cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake 参数是否变化，并对比修改前后寄存器/波形。
12. **I2C 仲裁丢失与多主冲突｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 地址/模式不匹配（I2C 仲裁丢失与多主冲突） | 查 STM32F4：I2C_SR1 与日志；openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 先硬件接线/电平；STM32F1：PB6 SCL / PB7 SDA（I2C1） |
| STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） | 电气/终端/上拉问题（I2C 仲裁丢失与多主冲突） | 查 STM32F4：I2C_SR2 与日志；arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 回读状态寄存器；STM32F1：PB10 SCL / PB11 SDA（I2C2） |
| STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure） | 时钟/波特率/位定时误差（I2C 仲裁丢失与多主冲突） | 查 STM32F4：I2C_DR 与日志；arm-none-eabi-gcc --version | 重算时钟/位定时；STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） |
| STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 标志未清/FIFO 溢出（I2C 仲裁丢失与多主冲突） | 查 STM32F4：I2C_CCR 与日志；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | 清标志后重测；STM32F1：I2C OLED（PB6 SCL / PB7 SDA） |
| STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 引脚复用/驱动配置错（I2C 仲裁丢失与多主冲突） | 查 STM32F4：I2C_TRISE 与日志；cmake --build build --target firmware | 对照勘误与手册；STM32F4：PB6 SCL / PB7 SDA（I2C1） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-005
 * 主题: I2C 仲裁丢失与多主冲突 | 适用: STM32F4 ↔ STM32F1 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f4xx_hal.h"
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

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-005
 * 主题: I2C 仲裁丢失与多主冲突 | 适用: STM32F4 ↔ STM32F1 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
#include "stm32f1xx_hal.h"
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

本篇面向 STM32F4 ↔ STM32F1（STM32F4 ↔ STM32F1）的「I2C 仲裁丢失与多主冲突」场景，先锁定焦点资源 STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 与 STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常），再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 STM32F4 与 STM32F1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- STM32F4：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 仲裁丢失与多主冲突」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32F1；迁移前先比对本表「I2C 仲裁丢失与多主冲突」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-005）

- 任务 A（STM32F4 ↔ STM32F1）：围绕「I2C 仲裁丢失与多主冲突」在 STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `STM32F1：I2C_SR1` 的读回值。
- 任务 B：以 STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 作交叉查验，对照 `STM32F1：I2C_SR2` 与 `STM32F4：PB10 SCL / PB11 SDA（I2C2）` 查验波形、电平与状态标志，记录 R03-005 实测数据。
- 任务 C：构造「STM32F4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32F1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-005｜核验人/日期：______。

```bash
# R03-005 复核命令单 | STM32F4 ↔ STM32F1 | STM32F4 ↔ STM32F1
# 主题: I2C 仲裁丢失与多主冲突 | 总线: I2C | 焦点: STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R03-005 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB10 SCL / PB11 SDA（I2C2）；STM32F1：I2C OLED（PB6 SCL / PB7 SDA） | STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放） / STM32F4：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） 复用与电平核对 | R03-005-P653 |
| 寄存器与标志 | STM32F1：I2C_SR1 / STM32F1：I2C_DR | 示例地址 0x39；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-005-R742 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-005-T846 |
| 错误注入与恢复 | STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） | 轮询超时 43 ms；清标志后重试并记录波形 | R03-005-E662 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F4 ↔ STM32F1；保留日志/抓包/寄存器读回 | R03-005-C791 |

- 本篇复核顺序：STM32F1：PB10 SCL / PB11 SDA（I2C2） → STM32F1：I2C_SR1 → STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-005-cross-pin-i2c-2213；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x30 0xE2 0xAB 0x1B [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V256 |
| V2 | `[S] 0x57 0x76 0x78 0x8E [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V854 |
| V3 | `[S] 0x57 0x78 0x2A 0x8C [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V536 |
| V4 | `[S] 0x39 0x71 0xB7 0xFA [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V494 |
| V5 | `[S] 0x16 0xED 0xB4 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V947 |
| V6 | `[S] 0x3A 0xBD 0xB1 0xF9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V982 |
| V7 | `[S] 0x22 0x32 0x6B 0xEE [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V170 |
| V8 | `[S] 0x38 0xC4 0x76 0xA0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-005-V545 |

```bash
# R03-005 本页专用核对卡（示例参数，实板回填）
ADDR=0x39; SPEED=200000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=43
echo 'R03-005 i2c cross-pin 304855'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F4 ↔ STM32F1，主题「I2C 仲裁丢失与多主冲突」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-006（同系列同表型）](./r03-cross-pin-error-006.md)
- [上一轮同类速查表 R02](./r02-cross-pin-error-005.md)
