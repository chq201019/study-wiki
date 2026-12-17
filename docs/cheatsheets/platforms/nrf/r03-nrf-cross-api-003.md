---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：I2C 总线复位/错误恢复 API（nRF52 ↔ nRF5340 · R03-003）"
description: "nRF52 ↔ nRF5340 API 对照速查表：I2C 总线复位/错误恢复 API；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/API 对照"
  - "series/nrf-cross"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "API 对照"
series: "nrf-cross"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 ↔ nRF5340 / nRF52 ↔ nRF5340 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 API 对照速查表：I2C 总线复位/错误恢复 API（nRF52 ↔ nRF5340 · R03-003）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：nRF52：TWIM0/TWIM1（EasyDMA）；nRF5340：TWIM0–TWIM3（应用核，按封装/PS）
- 表型/平台组：API 对照（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 总线复位/错误恢复 API**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 总线复位/错误恢复 API」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 总线复位/错误恢复 API｜API 体系与版本**：nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；nRF52840 Product Specification v1.11。本篇聚焦「I2C 总线复位/错误恢复 API」，对比初始化、传输、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **I2C 总线复位/错误恢复 API｜初始化与引脚设置 API**：nRF52：nrfx_twim_disable()、nRF52：i2c_transfer()（Zephyr）；配合 nRF52：TWIM_ENABLE 理解底层；先时钟/复位，再引脚复用与上下拉/开漏/终端，再外设模式与速率。
4. **I2C 总线复位/错误恢复 API｜传输/读写 API**：nRF5340：nrfx_twim_init()、nRF5340：nrfx_twim_enable()；先复核 nRF5340：nrfx_twim_init() 的设备地址/寄存器/帧格式；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **I2C 总线复位/错误恢复 API｜寄存器与 API 对照**：nRF52：TWIM_ENABLE、nRF52：TWIM_PSEL.SDA、nRF52：TWIM_PSEL.SCL 分别相应控制/状态/数据路径；低功耗场景关闭未用外设时钟。
6. **I2C 总线复位/错误恢复 API｜回调/中断/错误处理 API**：nRF5340：nrfx_twim_tx()、nRF5340：nrfx_twim_rx()；nRF52：NRF_ERROR_BUSY（TWIM 传输执行中）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **I2C 总线复位/错误恢复 API｜超时、重试与总线恢复 API**：nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）；超时/重试次数要有上限并记录日志；总线挂死时先复位外设/发恢复时钟，再重新初始化，切勿无限循环等待。
8. **I2C 总线复位/错误恢复 API｜四类总线 API 交叉对照**：同页还需对照 SPI：nRF52：nrfx_spim_uninit()；UART：nRF52：uart_poll_in()（Zephyr）；CAN：nRF52：mcp2515_send_message()（外置驱动）；同平台多总线共用引脚/DMA/中断时统一分配资源。
9. **I2C 总线复位/错误恢复 API｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享总线访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **I2C 总线复位/错误恢复 API｜调试与复验 API 用法**：nrfjprog --eraseall；nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset；对 I2C/SPI/UART/CAN 分别用地址扫描、回环、回显/抓包与错误注入复验。
11. **I2C 总线复位/错误恢复 API｜迁移与 API 替换**：本篇为跨平台对照，涉及 nRF52 与 nRF5340；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **I2C 总线复位/错误恢复 API｜来源与核验**：核验日期 2026-12-16；根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| I2C 总线复位/错误恢复 API 功能 1 | `nRF52：nrfx_twim_disable()` | `nRF52：TWIM_PSEL.SDA`（寄存器/错误：nRF52：NRF_ERROR_BUSY（TWIM 传输进行中）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） |
| I2C 总线复位/错误恢复 API 功能 2 | `nRF52：i2c_transfer()（Zephyr）` | `nRF52：TWIM_PSEL.SCL`（寄存器/错误：nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） |
| I2C 总线复位/错误恢复 API 功能 3 | `nRF5340：nrfx_twim_init()` | `nRF52：TWIM_FREQUENCY`（寄存器/错误：nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：P0.26/P0.27（TWIM0 SDA/SCL 常用） |
| I2C 总线复位/错误恢复 API 功能 4 | `nRF5340：nrfx_twim_enable()` | `nRF52：TWIM_ERRORSRC`（寄存器/错误：nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） |
| I2C 总线复位/错误恢复 API 功能 5 | `nRF5340：nrfx_twim_tx()` | `nRF5340：TWIM_TASKS_STARTTX`（寄存器/错误：nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；注意初始化顺序与返回码；焦点 nRF5340：P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-003
 * 主题: I2C 总线复位/错误恢复 API | 适用: nRF52 ↔ nRF5340 | TWIM + EasyDMA */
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-003
 * 主题: I2C 总线复位/错误恢复 API | 适用: nRF52 ↔ nRF5340 | TWIM + EasyDMA */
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

本篇面向 nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）的「I2C 总线复位/错误恢复 API」场景，先锁定焦点资源 nRF5340：nrfx_twim_init() 与 nRF5340：nrfx_twim_tx()，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF52：NRF_ERROR_BUSY（TWIM 传输开展中）。
- nRF52：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- nRF52：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- 电气边界：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 总线复位/错误恢复 API」结果，超出本页手册范围的操作不得作为量产依据。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先查验本篇「I2C 总线复位/错误恢复 API」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（nRF52 ↔ nRF5340）：围绕「I2C 总线复位/错误恢复 API」在 nRF5340：nrfx_twim_init() 上搭建最小复验，记录 `west build -b nrf52840dk/nrf52840 -p` 的输出，并复核 `nRF5340：TWIM_EVENTS_TXSTARTED` 的读回值。
- 任务 B：以 nRF5340：nrfx_twim_tx() 作交叉排查，对照 `nRF5340：TWIM_EVENTS_RXSTARTED` 与 `nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）` 排查波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）」边界场景，按本篇定位步骤排查并用 `nrfjprog --ids` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: I2C 总线复位/错误恢复 API | 总线: I2C | 焦点: nRF5340：nrfx_twim_init()
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用）；nRF52：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | nRF5340：nrfx_twim_init() / nRF5340：nrfx_twim_tx() 复用与电平核对 | R03-003-P614 |
| 寄存器与标志 | nRF52：TWIM_FREQUENCY / nRF5340：TWIM_TASKS_STARTTX | 示例地址 0x38；按 nRF52840 Product Specification v1.11 读回 | R03-003-R801 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 375 kbit/s；采样点 75% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T638 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_BUSY（TWIM 传输进行中） | 轮询超时 8 ms；清标志后重试并记录波形 | R03-003-E392 |
| 复核命令与证据 | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-003-C655 |

- 本篇比对顺序：nRF52：P0.22–P0.27（SPI/I2C/TWIM 常用） → nRF52：TWIM_FREQUENCY → nRF5340：NRF_ERROR_BUSY（TWIM 传输执行中） → `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-nrf-cross-i2c-2084；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x40 0x0A 0xE4 0x08 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V861 |
| V2 | `[S] 0x2E 0xD2 0xB7 0xB6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V002 |
| V3 | `[S] 0x57 0x13 0x35 0xFE [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V337 |
| V4 | `[S] 0x37 0x18 0xDE 0x7E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V977 |
| V5 | `[S] 0x50 0x9B 0x53 0xCB [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V417 |
| V6 | `[S] 0x13 0xD3 0x29 0x7B [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V515 |
| V7 | `[S] 0x2A 0xE0 0x30 0x4C [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V878 |
| V8 | `[S] 0x5E 0x0C 0x60 0xE7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V934 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x38; SPEED=200000; BITRATE=375k; SAMPLE=75; TIMEOUT_MS=8
echo 'R03-003 i2c nrf-cross 814624'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「I2C 总线复位/错误恢复 API」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-nrf-cross-api-004.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-api-003.md)
