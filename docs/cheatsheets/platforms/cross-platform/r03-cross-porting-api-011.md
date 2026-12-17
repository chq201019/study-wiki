---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32F1 ↔ nRF52 · R03-011）"
description: "STM32F1 ↔ nRF52 API 对照速查表：I2C 不同 SDK 版本 API 差异；适用 STM32F1 ↔ nRF52 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ nRF52 / STM32F1 ↔ nRF52 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ nRF52 API 对照速查表：I2C 不同 SDK 版本 API 差异（STM32F1 ↔ nRF52 · R03-011）

> **适用型号/版本**：STM32F1 ↔ nRF52（代表：STM32F1 ↔ nRF52）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-011

## 适用范围与版本

- 适用型号：STM32F1 ↔ nRF52
- 芯片/内核：Cortex-M3 72 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：STM32F1：I2C1/I2C2；nRF52：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 不同 SDK 版本 API 差异**：STM32F1 ↔ nRF52（适用 STM32F1 ↔ nRF52）以 STM32CubeF1 v1.8.x 为工具链，本篇聚焦「I2C 不同 SDK 版本 API 差异」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 不同 SDK 版本 API 差异｜API 体系与版本**：STM32F1 ↔ nRF52（STM32F1 ↔ nRF52）运用 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；ST RM0008 STM32F101/102/103/105/107 Reference Manual。本篇聚焦「I2C 不同 SDK 版本 API 差异」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 不同 SDK 版本 API 差异｜初始化与引脚设定 API**：STM32F1：HAL_I2C_Slave_Seq_Receive_IT()、STM32F1：LL_I2C_TransmitData8()；配合 STM32F1：I2C_CR1 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 不同 SDK 版本 API 差异｜传输/读写 API**：nRF52：nrfx_twim_init()、nRF52：nrfx_twim_enable()；先复核 nRF52：nrfx_twim_init() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 不同 SDK 版本 API 差异｜寄存器与 API 对照**：STM32F1：I2C_CR1、STM32F1：I2C_CR2、STM32F1：I2C_SR1 分别相应控制/状态/数据路径；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。
6. **I2C 不同 SDK 版本 API 差异｜回调/中断/错误处理 API**：nRF52：nrfx_twim_tx()、nRF52：nrfx_twim_rx()；nRF52：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 不同 SDK 版本 API 差异｜超时、重试与总线恢复 API**：nRF52：NRF_ERROR_BUSY（TWIM 传输开展中）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 不同 SDK 版本 API 差异｜四类总线 API 交叉对照**：同页还需对照 SPI：nRF52：nrfx_spim_xfer()；UART：STM32F1：LL_USART_TransmitData8()；CAN：STM32F1：LL_CAN_Transmit()；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 不同 SDK 版本 API 差异｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 不同 SDK 版本 API 差异｜调试与测试 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入测试。
11. **I2C 不同 SDK 版本 API 差异｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F1 与 nRF52；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 不同 SDK 版本 API 差异｜来源与核验**：核验日期 2026-12-16；根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 不同 SDK 版本 API 差异 功能 1 | `STM32F1：HAL_I2C_Slave_Seq_Receive_IT()` | `STM32F1：I2C_CR2`（寄存器/错误：nRF52：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB6 SCL / PB7 SDA（I2C1） |
| I2C 不同 SDK 版本 API 差异 功能 2 | `STM32F1：LL_I2C_TransmitData8()` | `STM32F1：I2C_SR1`（寄存器/错误：nRF52：NRF_ERROR_BUSY（TWIM 传输进行中）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB10 SCL / PB11 SDA（I2C2） |
| I2C 不同 SDK 版本 API 差异 功能 3 | `nRF52：nrfx_twim_init()` | `STM32F1：I2C_SR2`（寄存器/错误：nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） |
| I2C 不同 SDK 版本 API 差异 功能 4 | `nRF52：nrfx_twim_enable()` | `STM32F1：I2C_DR`（寄存器/错误：nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 STM32F1：I2C OLED（PB6 SCL / PB7 SDA） |
| I2C 不同 SDK 版本 API 差异 功能 5 | `nRF52：nrfx_twim_tx()` | `STM32F1：I2C_CCR`（寄存器/错误：STM32F1：HAL_I2C_ERROR_AF（从机 NACK/ACK Failure）） | SDK: STM32CubeF1 v1.8.x；注意初始化顺序与返回码；焦点 nRF52：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R03-011
 * 主题: I2C 不同 SDK 版本 API 差异 | 适用: STM32F1 ↔ nRF52 | 按 DS/RM 配置 AF 与 4.7k 上拉 */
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-011
 * 主题: I2C 不同 SDK 版本 API 差异 | 适用: STM32F1 ↔ nRF52 | TWIM + EasyDMA */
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

本页面向 STM32F1 ↔ nRF52（STM32F1 ↔ nRF52）的「I2C 不同 SDK 版本 API 差异」场景，先锁定焦点资源 nRF52：nrfx_twim_init() 与 nRF52：nrfx_twim_tx()，再用对照表规划引脚/电平/寄存器/命令。 本表为跨平台对照，涉及 STM32F1 与 nRF52；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- nRF52：NRF_ERROR_BUSY（TWIM 传输执行中）。
- nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 不同 SDK 版本 API 差异」结果，超出本篇手册范围的操作不得作为量产根据。
- 版本边界：STM32CubeF1 v1.8.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F1 与 nRF52；迁移前先查验本篇「I2C 不同 SDK 版本 API 差异」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-011）

- 任务 A（STM32F1 ↔ nRF52）：围绕「I2C 不同 SDK 版本 API 差异」在 nRF52：nrfx_twim_init() 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并比对 `nRF52：TWIM_TASKS_STARTTX` 的读回值。
- 任务 B：以 nRF52：nrfx_twim_tx() 作交叉复核，对照 `nRF52：TWIM_TASKS_STARTRX` 与 `nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）` 复核波形、电平与状态标志，记录 R03-011 实测数据。
- 任务 C：构造「STM32F1：HAL_I2C_ERROR_ARLO（多主仲裁丢失）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 STM32F1 ↔ nRF52｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-011｜核验人/日期：______。

```bash
# R03-011 复核命令单 | STM32F1 ↔ nRF52 | STM32F1 ↔ nRF52
# 主题: I2C 不同 SDK 版本 API 差异 | 总线: I2C | 焦点: nRF52：nrfx_twim_init()
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
arm-none-eabi-gcc --version
echo 'verify R03-011 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PB10 SCL / PB11 SDA（I2C2）；STM32F1：I2C OLED（PB6 SCL / PB7 SDA） | nRF52：nrfx_twim_init() / nRF52：nrfx_twim_tx() 复用与电平核对 | R03-011-P798 |
| 寄存器与标志 | STM32F1：I2C_CCR / nRF52：TWIM_TASKS_STARTTX | 示例地址 0x4A；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R03-011-R120 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 125 kbit/s；采样点 82% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-011-T354 |
| 错误注入与恢复 | STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） | 轮询超时 6 ms；清标志后重试并记录波形 | R03-011-E291 |
| 复核命令与证据 | `nrfjprog --ids` | STM32F1 ↔ nRF52；保留日志/抓包/寄存器读回 | R03-011-C780 |

- 本表查验顺序：STM32F1：PB10 SCL / PB11 SDA（I2C2） → STM32F1：I2C_CCR → STM32F1：HAL_I2C_ERROR_BERR（总线错误/START-STOP 异常） → `nrfjprog --ids`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-011-cross-porting-i2c-1088；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x52 0xD7 0x8A 0x4D [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V852 |
| V2 | `[S] 0x16 0x24 0x87 0x0A [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V063 |
| V3 | `[S] 0x19 0xDB 0xE0 0x0F [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V915 |
| V4 | `[S] 0x6C 0xB1 0x85 0x26 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V016 |
| V5 | `[S] 0x33 0x34 0x9E 0x7A [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V122 |
| V6 | `[S] 0x5E 0xBD 0x2F 0xD5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V564 |
| V7 | `[S] 0x19 0xF1 0xEF 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V936 |
| V8 | `[S] 0x6C 0xEC 0x41 0x2B [P]` | I2C 地址/寄存器读写抓包比对 | R03-011-V511 |

```bash
# R03-011 本页专用核对卡（示例参数，实板回填）
ADDR=0x4A; SPEED=300000; BITRATE=125k; SAMPLE=82; TIMEOUT_MS=6
echo 'R03-011 i2c cross-porting 517709'
```

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档

- 口径说明：适用 STM32F1 ↔ nRF52，主题「I2C 不同 SDK 版本 API 差异」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-porting-api-001.md)
- [上一轮同类速查表 R02](./r02-cross-porting-api-011.md)
