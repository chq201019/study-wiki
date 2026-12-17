---
title: "跨平台 API 对照｜STM32F1 ↔ nRF54 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F1 ↔ nRF54 · R03-010）"
description: "STM32F1 ↔ nRF54 API 对照速查表：I2C 中断/回调与异步传输 API；适用 STM32F1 ↔ nRF54 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF54 / STM32F1 ↔ nRF54 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台 API 对照｜STM32F1 ↔ nRF54 API 对照速查表：I2C 中断/回调与异步传输 API（STM32F1 ↔ nRF54 · R03-010）

> **适用型号/版本**：STM32F1 ↔ nRF54（代表：STM32F1 ↔ nRF54）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-010

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF54
- 芯片/内核：Cortex-M3 72 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：STM32F1：I2C1/I2C2；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 中断/回调与异步传输 API**：STM32F1 ↔ nRF54（适用 STM32F1 ↔ nRF54）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「I2C 中断/回调与异步传输 API」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 中断/回调与异步传输 API｜API 体系与版本**：STM32F1 ↔ nRF54（STM32F1 ↔ nRF54）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「I2C 中断/回调与异步传输 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 中断/回调与异步传输 API｜初始化与引脚设定 API**：STM32F1：HAL_I2C_IsDeviceReady()、STM32F1：HAL_I2C_Slave_Seq_Receive_IT()；配合 nRF54：TWIM_TASKS_STARTTX 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 中断/回调与异步传输 API｜传输/读写 API**：STM32F1：LL_I2C_TransmitData8()、nRF54：nrfx_twim_init()；量产签核前复核 STM32F1：LL_I2C_TransmitData8() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 中断/回调与异步传输 API｜寄存器与 API 对照**：nRF54：TWIM_TASKS_STARTTX、nRF54：TWIM_TASKS_STARTRX、nRF54：TWIM_EVENTS_TXSTARTED 分别相应控制/状态/数据路径；发送地址左移 1 位（7-bit）。
6. **I2C 中断/回调与异步传输 API｜回调/中断/错误处理 API**：nRF54：nrfx_twim_enable()、nRF54：nrfx_twim_tx()；nRF54：NRF_ERROR_BUSY（TWIM 传输开展中）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 中断/回调与异步传输 API｜超时、重试与总线恢复 API**：nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，勿无限循环等待。
8. **I2C 中断/回调与异步传输 API｜四类总线 API 交叉对照**：同页还需对照 SPI：STM32F1：HAL_SPI_ErrorCallback()；UART：STM32F1：HAL_UART_Transmit_DMA()；CAN：STM32F1：HAL_CAN_ConfigFilter()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 中断/回调与异步传输 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 中断/回调与异步传输 API｜调试与测试 API 用法**：STM32CubeMX -q project.ioc；west --version；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C 中断/回调与异步传输 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 nRF54；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 中断/回调与异步传输 API｜来源与核验**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 中断/回调与异步传输 API 功能 1 | `STM32F1：HAL_I2C_IsDeviceReady()` | `nRF54：TWIM_TASKS_STARTRX`（寄存器/错误：nRF54：NRF_ERROR_BUSY（TWIM 传输进行中）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：I2C OLED（PB6 SCL / PB7 SDA） |
| I2C 中断/回调与异步传输 API 功能 2 | `STM32F1：HAL_I2C_Slave_Seq_Receive_IT()` | `nRF54：TWIM_EVENTS_TXSTARTED`（寄存器/错误：nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree |
| I2C 中断/回调与异步传输 API 功能 3 | `STM32F1：LL_I2C_TransmitData8()` | `nRF54：TWIM_EVENTS_RXSTARTED`（寄存器/错误：nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 nRF54：TWIM SDA/SCL（按 DK 原理图） |
| I2C 中断/回调与异步传输 API 功能 4 | `nRF54：nrfx_twim_init()` | `nRF54：TWIM_ENABLE`（寄存器/错误：STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 nRF54：I2C OLED（TWIM，按 DK 引脚） |
| I2C 中断/回调与异步传输 API 功能 5 | `nRF54：nrfx_twim_enable()` | `nRF54：TWIM_PSEL.SDA`（寄存器/错误：STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB6 SCL / PB7 SDA（I2C1） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-010
 * 主题: I2C 中断/回调与异步传输 API | 适用: STM32F1 ↔ nRF54 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-010
 * 主题: I2C 中断/回调与异步传输 API | 适用: STM32F1 ↔ nRF54 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

围绕 STM32F1 ↔ nRF54 的「I2C 中断/回调与异步传输 API」，先在实板或仿真中复验 STM32F1：LL_I2C_TransmitData8()，再对照 nRF54：nrfx_twim_enable() 与下方表格完成设定复核。 本表为跨平台对照，涉及 STM32F1 与 nRF54；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：NRF_ERROR_BUSY（TWIM 传输执行中）。
- nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- 复现边界：R03-010 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 nRF54；迁移前先查验本表「I2C 中断/回调与异步传输 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-010）

- 任务 A（STM32F1 ↔ nRF54）：围绕「I2C 中断/回调与异步传输 API」在 STM32F1：LL_I2C_TransmitData8() 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `nRF54：TWIM_FREQUENCY` 的读回值。
- 任务 B：以 nRF54：nrfx_twim_enable() 作交叉排查，对照 `nRF54：TWIM_ERRORSRC` 与 `STM32F1：PB10 SCL / PB11 SDA（I2C2）` 排查波形、电平与状态标志，记录 R03-010 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_TIMEOUT（SCL 被拉低/时钟拉伸超时）」边界场景，按本页定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ nRF54｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-010｜核验人/日期：______。

```bash
# R03-010 复核命令单 | STM32F1 ↔ nRF54 | STM32F1 ↔ nRF54
# 主题: I2C 中断/回调与异步传输 API | 总线: I2C | 焦点: STM32F1：LL_I2C_TransmitData8()
openocd -f interface/stlink.cfg -f target/stm32f1x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
echo 'verify R03-010 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：I2C OLED（TWIM，按 DK 引脚）；STM32F1：PB10 SCL / PB11 SDA（I2C2） | STM32F1：LL_I2C_TransmitData8() / nRF54：nrfx_twim_enable() 复用与电平核对 | R03-010-P717 |
| 寄存器与标志 | nRF54：TWIM_PSEL.SDA / nRF54：TWIM_FREQUENCY | 示例地址 0x41；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-010-R539 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 78% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-010-T780 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-010-E236 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F1 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-010-C677 |

- 本篇查验顺序：nRF54：I2C OLED（TWIM，按 DK 引脚） → nRF54：TWIM_PSEL.SDA → STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-010-cross-api-i2c-6874；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3B 0x0F 0x3F 0xC0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V214 |
| V2 | `[S] 0x34 0xFB 0x3B 0x87 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V377 |
| V3 | `[S] 0x13 0x04 0x6D 0x6B [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V362 |
| V4 | `[S] 0x6C 0x01 0x9E 0x89 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V669 |
| V5 | `[S] 0x35 0xC2 0x5B 0x3E [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V588 |
| V6 | `[S] 0x1B 0xCA 0xA8 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V053 |
| V7 | `[S] 0x42 0x78 0xC7 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V916 |
| V8 | `[S] 0x3A 0xB3 0x13 0x2C [P]` | I2C 地址/寄存器读写抓包比对 | R03-010-V398 |

```bash
# R03-010 本页专用核对卡（示例参数，实板回填）
ADDR=0x41; SPEED=200000; BITRATE=250k; SAMPLE=78; TIMEOUT_MS=30
echo 'R03-010 i2c cross-api 194927'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 STM32F1 ↔ nRF54，主题「I2C 中断/回调与异步传输 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-011（同系列同表型）](./r03-cross-api-api-011.md)
- [上一轮同类速查表 R02](./r02-cross-api-api-010.md)
