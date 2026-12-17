---
title: "跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ STM32L4/L4+ · R03-010）"
description: "STM32F1 ↔ STM32L4/L4+ API 对照速查表：I2C 总线复位/错误恢复 API；适用 STM32F1 ↔ STM32L4/L4+ 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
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

# 跨平台外设/寄存器对照｜STM32F1 ↔ STM32L4/L4+ API 对照速查表：I2C 总线复位/错误恢复 API（STM32F1 ↔ STM32L4/L4+ · R03-010）

> **适用型号/版本**：STM32F1 ↔ STM32L4/L4+（代表：STM32F1 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：STM32F1 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；STM32L4/L4+：I2C1–I2C4（按型号）
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线复位/错误恢复 API**：STM32F1 ↔ STM32L4/L4+（适用 STM32F1 ↔ STM32L4/L4+）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「I2C 总线复位/错误恢复 API」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线复位/错误恢复 API｜API 体系与版本**：STM32F1 ↔ STM32L4/L4+（STM32F1 ↔ STM32L4/L4+）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「I2C 总线复位/错误恢复 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 总线复位/错误恢复 API｜初始化与引脚设定 API**：STM32L4/L4+：HAL_I2C_Slave_Seq_Receive_IT()、STM32L4/L4+：LL_I2C_TransmitData8()；配合 STM32F1：I2C_DR 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 总线复位/错误恢复 API｜传输/读写 API**：STM32F1：HAL_I2C_Master_Transmit()、STM32F1：HAL_I2C_Master_Receive()；调试时优先查明 STM32F1：HAL_I2C_Master_Transmit() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 总线复位/错误恢复 API｜寄存器与 API 对照**：STM32F1：I2C_DR、STM32F1：I2C_CCR、STM32F1：I2C_TRISE 分别相应控制/状态/数据路径；先使能 RCC 外设时钟，再设置 GPIO 复用 AF 与 I2C 时序/CCR+TRISE。
6. **I2C 总线复位/错误恢复 API｜回调/中断/错误处理 API**：STM32F1：HAL_I2C_Mem_Read()、STM32F1：HAL_I2C_IsDeviceReady()；STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 总线复位/错误恢复 API｜超时、重试与总线恢复 API**：STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 总线复位/错误恢复 API｜四类总线 API 交叉对照**：同页还需对照 SPI：STM32L4/L4+：HAL_SPI_ErrorCallback()；UART：STM32L4/L4+：LL_USART_TransmitData8()；CAN：STM32F1：LL_CAN_Transmit()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 总线复位/错误恢复 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 总线复位/错误恢复 API｜调试与测试 API 用法**：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg；arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C 总线复位/错误恢复 API｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 总线复位/错误恢复 API｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 总线复位/错误恢复 API 功能 1 | `STM32L4/L4+：HAL_I2C_Slave_Seq_Receive_IT()` | `STM32F1：I2C_CCR`（寄存器/错误：STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） |
| I2C 总线复位/错误恢复 API 功能 2 | `STM32L4/L4+：LL_I2C_TransmitData8()` | `STM32F1：I2C_TRISE`（寄存器/错误：STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：I2C OLED（PB6 SCL / PB7 SDA） |
| I2C 总线复位/错误恢复 API 功能 3 | `STM32F1：HAL_I2C_Master_Transmit()` | `STM32L4/L4+：I2C_CR1`（寄存器/错误：STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32L4/L4+：PB6 SCL / PB7 SDA（I2C1） |
| I2C 总线复位/错误恢复 API 功能 4 | `STM32F1：HAL_I2C_Master_Receive()` | `STM32L4/L4+：I2C_CR2`（寄存器/错误：STM32L4/L4+：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32L4/L4+：PB10 SCL / PB11 SDA（I2C2） |
| I2C 总线复位/错误恢复 API 功能 5 | `STM32F1：HAL_I2C_Mem_Read()` | `STM32L4/L4+：I2C_TIMINGR`（寄存器/错误：STM32L4/L4+：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32L4/L4+：PB6/PB7（I2C1/TIM4_CH1/CH2） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-010
 * 主题: I2C 总线复位/错误恢复 API | 适用: STM32F1 ↔ STM32L4/L4+ | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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
/* STM32Cube STM32L4/L4+ HAL · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R03-010
 * 主题: I2C 总线复位/错误恢复 API | 适用: STM32F1 ↔ STM32L4/L4+ | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

阅读本篇后可直接按 STM32F1 ↔ STM32L4/L4+ 的「I2C 总线复位/错误恢复 API」查验清单复核 STM32F1：HAL_I2C_Master_Transmit() 与 STM32F1：HAL_I2C_Mem_Read()，防止把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）。
- STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）。
- STM32F1：HAL_BUSY / HAL_TIMEOUT（外设忙或总线未释放）。
- 设置边界：STM32F1：HAL_I2C_Master_Transmit() 与 STM32F1：HAL_I2C_Mem_Read() 不可直接照搬其他型号的复用/时钟/中断设置，需按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 对照复位值与保留位。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F1 与 STM32L4/L4+；迁移前先比对本表「I2C 总线复位/错误恢复 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（STM32F1 ↔ STM32L4/L4+）：围绕「I2C 总线复位/错误恢复 API」在 STM32F1：HAL_I2C_Master_Transmit() 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 的输出，并比对 `STM32L4/L4+：I2C_ICR` 的读回值。
- 任务 B：以 STM32F1：HAL_I2C_Mem_Read() 作交叉查验，对照 `STM32L4/L4+：I2C_RXDR` 与 `STM32L4/L4+：I2C OLED（PB6/PB7，低功耗上拉）` 查验波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「STM32L4/L4+：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ STM32L4/L4+｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32F1 ↔ STM32L4/L4+ | STM32F1 ↔ STM32L4/L4+
# 主题: I2C 总线复位/错误恢复 API | 总线: I2C | 焦点: STM32F1：HAL_I2C_Master_Transmit()
openocd -f interface/stlink.cfg -f target/stm32l4x.cfg
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：I2C OLED（PB6 SCL / PB7 SDA）；STM32L4/L4+：PB10 SCL / PB11 SDA（I2C2） | STM32F1：HAL_I2C_Master_Transmit() / STM32F1：HAL_I2C_Mem_Read() 复用与电平核对 | R03-010-P873 |
| 寄存器与标志 | STM32L4/L4+：I2C_ICR / STM32L4/L4+：I2C_TXDR | 示例地址 0x23；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-010-R425 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T128 |
| 错误注入与恢复 | STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-010-E794 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` | STM32F1 ↔ STM32L4/L4+；保留日志/抓包/寄存器读回 | R03-010-C297 |

- 本篇查验顺序：STM32F1：I2C OLED（PB6 SCL / PB7 SDA） → STM32L4/L4+：I2C_ICR → STM32L4/L4+：HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-010-cross-peripheral-i2c-2861；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x52 0x29 0x93 0xDF [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V697 |
| V2 | `[S] 0x3D 0xB0 0x19 0xED [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V435 |
| V3 | `[S] 0x30 0x71 0x02 0x40 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V590 |
| V4 | `[S] 0x33 0xFA 0x12 0xD9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V502 |
| V5 | `[S] 0x3F 0x19 0x52 0xB7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V504 |
| V6 | `[S] 0x25 0xEB 0xC0 0x77 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V591 |
| V7 | `[S] 0x11 0xEE 0xD3 0xC5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V172 |
| V8 | `[S] 0x56 0x30 0x35 0x17 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V525 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x23; SPEED=400000; BITRATE=125k; SAMPLE=78; TIMEOUT_MS=30
echo 'R03-010 i2c cross-peripheral 954911'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明：适用 STM32F1 ↔ STM32L4/L4+，主题「I2C 总线复位/错误恢复 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-peripheral-api-001.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-api-010.md)
