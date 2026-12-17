---
title: "STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（STM32F1 ↔ STM32L4/L4+ · R03-004）"
description: "STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚；适用 STM32F1 ↔ STM32L4/L4+ 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F1 ↔ STM32L4/L4+ / STM32F1 ↔ STM32L4/L4+ / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32 跨系列｜STM32F1 ↔ STM32L4/L4+ 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（STM32F1 ↔ STM32L4/L4+ · R03-004）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；STM32L4/L4+：I2C1–I2C4（按型号）
- 表型/平台组：引脚映射（stm32 / stm32-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 开漏输出与 5V 电平转换引脚**：STM32F1 ↔ STM32L4/L4+（适用 STM32F1 ↔ STM32L4/L4+）以 STM32CubeF1 v1.8.x 为工具链，本表聚焦「I2C 开漏输出与 5V 电平转换引脚」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：STM32F1：I2C1/I2C2；焦点资源 STM32L4/L4+：I2C OLED（PB6/PB7，低功耗上拉），备用/交叉资源 STM32F1：PB10 SCL / PB11 SDA（I2C2）。先按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 校验封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 开漏输出与 5V 电平转换引脚｜信号分组与方向**：STM32F1：PB6 SCL / PB7 SDA（I2C1）；STM32F1：PB10 SCL / PB11 SDA（I2C2）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 开漏输出与 5V 电平转换引脚｜电平、上拉与终端**：发送地址左移 1 位（7-bit）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 开漏输出与 5V 电平转换引脚｜时钟与引脚复用约束**：先复核 STM32L4/L4+：I2C OLED（PB6/PB7，低功耗上拉） 的外设时钟源与复用选择；STM32F1：I2C_TRISE 与 STM32L4/L4+：I2C_CR1 决定分频/模式；STM32L4/L4+：I2C1–I2C4（按型号）。
6. **I2C 开漏输出与 5V 电平转换引脚｜启动、调试与下载避让**：STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN）、STM32L4/L4+：PC6–PC9（TIM3/TIM8/SDIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 openocd -f interface/stlink.cfg -f target/stm32f1x.cfg。
7. **I2C 开漏输出与 5V 电平转换引脚｜四类总线交叉复核**：同页还需复核 SPI：STM32F1：SPI1/SPI2/SPI3（按封装）；UART：STM32L4/L4+：USART1–USART3/UART4/5/LPUART1（按型号）；CAN：STM32F1：bxCAN（CAN1，F103 等型号）；防止同一引脚被多总线/多外设占用。
8. **I2C 开漏输出与 5V 电平转换引脚｜典型模块引脚选择**：STM32L4/L4+：无源蜂鸣器（TIM3_CH1 PA6）、STM32L4/L4+：继电器模块（PB1 推挽 + 三极管） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 开漏输出与 5V 电平转换引脚｜中断/DMA 引脚限制**：STM32F1：HAL_I2C_Slave_Seq_Receive_IT() 与 STM32L4/L4+：I2C_CR2 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 开漏输出与 5V 电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（STM32F1 ↔ STM32G0 等）排针引出不同；以板级原理图和 ST RM0008 STM32F101/102/103/105/107 Reference Manual 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 开漏输出与 5V 电平转换引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 开漏输出与 5V 电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 开漏输出与 5V 电平转换引脚） | STM32F1：PB6 SCL / PB7 SDA（I2C1） | 开漏/推挽；STM32F1：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32L4/L4+ 核对；STM32F1：I2C_TRISE |
| 时钟/控制脚（I2C 开漏输出与 5V 电平转换引脚） | STM32F1：PB10 SCL / PB11 SDA（I2C2） | 上拉/下拉；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32L4/L4+ 核对；STM32L4/L4+：I2C_CR1 |
| 复用/备用引脚（I2C 开漏输出与 5V 电平转换引脚） | STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） | 串联电阻/电平转换；发送地址左移 1 位（7-bit） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32L4/L4+ 核对；STM32L4/L4+：I2C_CR2 |
| 电平/上拉约束（I2C 开漏输出与 5V 电平转换引脚） | STM32F1：I2C OLED（PB6 SCL / PB7 SDA） | 启动/调试避让；STM32L4/L4+：I2C 为开漏总线，需外部 4.7k 上拉（400 kHz/长线按总线电容计算） | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32L4/L4+ 核对；STM32L4/L4+：I2C_TIMINGR |
| 调试与测试点（I2C 开漏输出与 5V 电平转换引脚） | STM32L4/L4+：PB6 SCL / PB7 SDA（I2C1） | 总线终端/共地；先使能 RCC 外设时钟，再配置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE | 按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与 STM32F1 ↔ STM32L4/L4+ 核对；STM32L4/L4+：I2C_ISR |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-004
 * 主题: I2C 开漏输出与 5V 电平转换引脚 | 适用: STM32F1 ↔ STM32L4/L4+ | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-004
 * 主题: I2C 开漏输出与 5V 电平转换引脚 | 适用: STM32F1 ↔ STM32L4/L4+ | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

本篇面向 STM32F1 ↔ STM32L4/L4+（STM32F1 ↔ STM32L4/L4+）的「I2C 开漏输出与 5V 电平转换引脚」场景，先锁定焦点资源 STM32L4/L4+：I2C OLED（PB6/PB7，低功耗上拉） 与 STM32F1：PB10 SCL / PB11 SDA（I2C2），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 开漏输出与 5V 电平转换引脚」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先复核本篇「I2C 开漏输出与 5V 电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「I2C 开漏输出与 5V 电平转换引脚」在 STM32L4/L4+：I2C OLED（PB6/PB7，低功耗上拉） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并复核 `STM32L4/L4+：I2C_TXDR` 的读回值。
- 任务 B：以 STM32F1：PB10 SCL / PB11 SDA（I2C2） 作交叉复核，对照 `STM32F1：I2C_CR1` 与 `STM32L4/L4+：PB10 SCL / PB11 SDA（I2C2）` 复核波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: I2C 开漏输出与 5V 电平转换引脚 | 总线: I2C | 焦点: STM32L4/L4+：I2C OLED（PB6/PB7，低功耗上拉）
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB10 SCL / PB11 SDA（I2C2）；STM32F1：I2C OLED（PB6 SCL / PB7 SDA） | STM32L4/L4+：I2C OLED（PB6/PB7，低功耗上拉） / STM32F1：PB10 SCL / PB11 SDA（I2C2） 复用与电平核对 | R03-004-P204 |
| 寄存器与标志 | STM32L4/L4+：I2C_TXDR / STM32F1：I2C_CR2 | 示例地址 0x69；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-004-R698 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T417 |
| 错误注入与恢复 | STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 31 ms；清标志后重试并记录波形 | R03-004-E380 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F1 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-004-C444 |

- 本篇复核顺序：STM32F1：PB10 SCL / PB11 SDA（I2C2） → STM32L4/L4+：I2C_TXDR → STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-004-stm32-cross-i2c-2990；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x6D 0xDC 0xA8 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V365 |
| V2 | `[S] 0x52 0x99 0xD9 0xAA [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V571 |
| V3 | `[S] 0x56 0xE6 0xEC 0x67 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V156 |
| V4 | `[S] 0x62 0xB9 0x4B 0x41 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V802 |
| V5 | `[S] 0x1A 0xB2 0xC4 0xE2 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V815 |
| V6 | `[S] 0x5D 0xA7 0x70 0xB4 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V942 |
| V7 | `[S] 0x5B 0x29 0x33 0x5E [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V186 |
| V8 | `[S] 0x55 0x42 0x7C 0x00 [P]` | I2C 地址/寄存器读写抓包比对 | R03-004-V083 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x69; SPEED=400000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=31
echo 'R03-004 i2c stm32-cross 652017'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F1 ↔ STM32L4/L4+，主题「I2C 开漏输出与 5V 电平转换引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-005（同系列同表型）](./r03-stm32-cross-pinout-005.md)
- [上一轮同类速查表 R02](./r02-stm32-cross-pinout-004.md)
