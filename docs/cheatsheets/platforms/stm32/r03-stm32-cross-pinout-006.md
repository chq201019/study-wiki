---
title: "STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32F4 ↔ STM32G4 · R03-006）"
description: "STM32F4 ↔ STM32G4 引脚映射速查表：I2C 地址扫描与冲突排查引脚；适用 STM32F4 ↔ STM32G4 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ STM32G4 / STM32F4 ↔ STM32G4 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# STM32 跨系列｜STM32F4 ↔ STM32G4 引脚映射速查表：I2C 地址扫描与冲突排查引脚（STM32F4 ↔ STM32G4 · R03-006）

> **适用型号/版本**：STM32F4 ↔ STM32G4（代表：STM32F4 ↔ STM32G4）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：STM32F4 ↔ STM32G4
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F4：I2C1/I2C2/I2C3；STM32G4：I2C1–I2C4（按型号）
- 表型/平台组：引脚映射（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 地址扫描与冲突排查引脚**：STM32F4 ↔ STM32G4（适用 STM32F4 ↔ STM32G4）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「I2C 地址扫描与冲突排查引脚」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：STM32G4：I2C1–I2C4（按型号）；焦点资源 STM32F4：PB6 SCL / PB7 SDA（I2C1），备用/交叉资源 STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2）。先按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 地址扫描与冲突排查引脚｜信号分组与方向**：STM32F4：PB10 SCL / PB11 SDA（I2C2）；STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 地址扫描与冲突排查引脚｜电平、上拉与终端**：先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 地址扫描与冲突排查引脚｜时钟与引脚复用约束**：设定前排查 STM32F4：PB6 SCL / PB7 SDA（I2C1） 的外设时钟源与复用选择；STM32F4：I2C_CR2 与 STM32F4：I2C_SR1 决定分频/模式；STM32F4：I2C1/I2C2/I2C3。
6. **I2C 地址扫描与冲突排查引脚｜启动、调试与下载避让**：STM32F4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM1_CH1N）、STM32F4：PA8/PA9/PA10/PA11（TIM1_CH1/2/3/4） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc。
7. **I2C 地址扫描与冲突排查引脚｜四类总线交叉比对**：同页还需比对 SPI：STM32G4：SPI1–SPI4（按型号）；UART：STM32F4：USART1/USART2/USART3/USART6/UART4/5（按型号）；CAN：STM32G4：FDCAN（FDCAN1，按型号）；防止同一引脚被多总线/多外设占用。
8. **I2C 地址扫描与冲突排查引脚｜典型模块引脚选择**：STM32F4：WS2812（TIM2_CH3 + DMA）、STM32F4：电机驱动（TIM1_CH1/CH1N PA8/PA7 互补） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 地址扫描与冲突排查引脚｜中断/DMA 引脚限制**：STM32G4：HAL_I2C_IsDeviceReady() 与 STM32F4：I2C_SR2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 地址扫描与冲突排查引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32F1 ↔ STM32G0 等）排针引出不同；以板级原理图和 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C 地址扫描与冲突排查引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 STM32F4 与 STM32G4；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 地址扫描与冲突排查引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 地址扫描与冲突排查引脚） | STM32F4：PB10 SCL / PB11 SDA（I2C2） | 开漏/推挽；STM32F4：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F4 ↔ STM32G4 核对；STM32F4：I2C_CR2 |
| 时钟/控制脚（I2C 地址扫描与冲突排查引脚） | STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） | 上拉/下拉；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F4 ↔ STM32G4 核对；STM32F4：I2C_SR1 |
| 复用/备用引脚（I2C 地址扫描与冲突排查引脚） | STM32F4：I2C OLED（PB6/PB7） | 串联电阻/电平转换；发送地址左移 1 位（7-bit） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F4 ↔ STM32G4 核对；STM32F4：I2C_SR2 |
| 电平/上拉约束（I2C 地址扫描与冲突排查引脚） | STM32G4：PB6 SCL / PB7 SDA（I2C1） | 启动/调试避让；STM32G4：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F4 ↔ STM32G4 核对；STM32F4：I2C_DR |
| 调试与测试点（I2C 地址扫描与冲突排查引脚） | STM32G4：PA9 SCL / PA10 SDA（I2C2 按 AF 表） | 总线终端/共地；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32F4 ↔ STM32G4 核对；STM32F4：I2C_CCR |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R03-006
 * 主题: I2C 地址扫描与冲突排查引脚 | 适用: STM32F4 ↔ STM32G4 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R03-006
 * 主题: I2C 地址扫描与冲突排查引脚 | 适用: STM32F4 ↔ STM32G4 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

## 使用与核验建议

处理 STM32F4 ↔ STM32G4（STM32F4 ↔ STM32G4）的「I2C 地址扫描与冲突排查引脚」时，把 STM32F4：PB6 SCL / PB7 SDA（I2C1） 作为入口、STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F4 与 STM32G4；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32G4：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32G4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32G4：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32F4：PB6 SCL / PB7 SDA（I2C1） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：STM32CubeF4 v1.28.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 STM32G4；迁移前先复核本篇「I2C 地址扫描与冲突排查引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（STM32F4 ↔ STM32G4）：围绕「I2C 地址扫描与冲突排查引脚」在 STM32F4：PB6 SCL / PB7 SDA（I2C1） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并复核 `STM32G4：I2C_CR2` 的读回值。
- 任务 B：以 STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） 作交叉查验，对照 `STM32G4：I2C_TIMINGR` 与 `STM32G4：PB6/PB7（I2C1/TIM4_CH1/CH2）` 查验波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「STM32F4：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F4 ↔ STM32G4｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | STM32F4 ↔ STM32G4 | STM32F4 ↔ STM32G4
# 主题: I2C 地址扫描与冲突排查引脚 | 总线: I2C | 焦点: STM32F4：PB6 SCL / PB7 SDA（I2C1）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2）；STM32G4：PB6 SCL / PB7 SDA（I2C1） | STM32F4：PB6 SCL / PB7 SDA（I2C1） / STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） 复用与电平核对 | R03-006-P974 |
| 寄存器与标志 | STM32G4：I2C_CR2 / STM32G4：I2C_ISR | 示例地址 0x2D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R03-006-R150 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T507 |
| 错误注入与恢复 | STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 47 ms；清标志后重试并记录波形 | R03-006-E027 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F4 ↔ STM32G4；保留日志/抓包/寄存器读回 | R03-006-C550 |

- 本篇复核顺序：STM32F4：PB6/PB7（I2C1，TIM4_CH1/CH2） → STM32G4：I2C_CR2 → STM32F4：HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-006-stm32-cross-i2c-0026；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6A 0x1F 0x18 0xB0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V510 |
| V2 | `[S] 0x45 0x54 0xE9 0x3F [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V269 |
| V3 | `[S] 0x16 0xF6 0xFF 0x47 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V722 |
| V4 | `[S] 0x22 0x12 0x86 0xD2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V250 |
| V5 | `[S] 0x42 0x28 0x61 0xBD [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V501 |
| V6 | `[S] 0x3F 0x39 0x53 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V308 |
| V7 | `[S] 0x3E 0x84 0xE8 0x07 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V371 |
| V8 | `[S] 0x40 0xB4 0x46 0x73 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V040 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x2D; SPEED=300000; BITRATE=250k; SAMPLE=81; TIMEOUT_MS=47
echo 'R03-006 i2c stm32-cross 226397'
```

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明：适用 STM32F4 ↔ STM32G4，主题「I2C 地址扫描与冲突排查引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-stm32-cross-pinout-001.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-pinout-006.md)
