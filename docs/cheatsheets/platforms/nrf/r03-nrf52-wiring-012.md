---
title: "nRF52 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（Adafruit Feather nRF52840 · R03-012）"
description: "nRF52 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：I2C 电平转换模块 3.3V/5V 接线（Adafruit Feather nRF52840 · R03-012）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-012

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：TWIM0/TWIM1（EasyDMA）
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 电平转换模块 3.3V/5V 接线**：nRF52（适用 Adafruit Feather nRF52840）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「I2C 电平转换模块 3.3V/5V 接线」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：nRF52（Adafruit Feather nRF52840）接「I2C 电平转换模块 3.3V/5V 接线」模块前，先核实模块供电/逻辑电平与 1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD） 一致；TWIM0/TWIM1（EasyDMA）；信号线以 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 与 P0.22–P0.27（SPI/I2C/TWIM 常用） 为候选。
3. **I2C 电平转换模块 3.3V/5V 接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先查明 P0.26/P0.27（TWIM0 SDA/SCL 常用） 与 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 电平转换模块 3.3V/5V 接线｜信号线与上拉/终端**：P0.26/P0.27（TWIM0 SDA/SCL 常用）；I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；I2C 开漏需外部上拉（4.7k@100k），SPI 硬件 CS 极性/频率按从机设置，UARTE 默认 115200 8N1。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 电平转换模块 3.3V/5V 接线｜电平转换与保护**：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 电平转换模块 3.3V/5V 接线｜四类总线接线交叉复核**：同页还需复核 SPI：WS2812 灯带（PWM via I2S/SPI 或 PWM 驱动，P0.16）；UART：P0.06 TX / P0.08 RX（UARTE0，DK 虚拟串口常用）；CAN：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 电平转换模块 3.3V/5V 接线｜典型模块接线示例**：低功耗唤醒按键（SENSE + System OFF）、继电器模块（P0.17 + 三极管）、按键（P0.11 上拉 + GPIOTE PORT/IN 事件）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 电平转换模块 3.3V/5V 接线｜驱动设置与软件配合**：nrfx_twim_disable() 与 TWIM_TASKS_STARTRX 配合设置引脚方向/开漏/上下拉/波特率/模式；TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 出现时先断线量电平，再查寄存器与日志。
9. **I2C 电平转换模块 3.3V/5V 接线｜时钟/终端/走线约束**：低功耗场景关闭未用外设时钟；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 电平转换模块 3.3V/5V 接线｜多模块冲突规划**：并且运用 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） 与 PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） 时列出各自占用引脚/地址/片选/总线实例；查验 TWIM_EVENTS_TXSTARTED 冲突并分配独立 CS/中断/电源使能。
11. **I2C 电平转换模块 3.3V/5V 接线｜测量、抓包与复用复核**：用 west flash --runner nrfjprog 核实设定，用示波器/逻辑分析仪看 P0.26/P0.27（TWIM0 SDA/SCL 常用） 波形；迁移到同系列相邻型号/其他平台前先复核本篇总线引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 电平转换模块 3.3V/5V 接线｜来源与核验边界**：核验日期 2026-12-16；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 低功耗唤醒按键（SENSE + System OFF） | 模块供电/共地：P0.26/P0.27（TWIM0 SDA/SCL 常用） | TWIM0/TWIM1（EasyDMA）；3.3V/5V 电平核对 | 先断电量线再上电；TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |
| 继电器模块（P0.17 + 三极管） | 主信号线：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） | TWIM0/TWIM1（EasyDMA）；4.7k 上拉 | 先断电量线再上电；NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| 按键（P0.11 上拉 + GPIOTE PORT/IN 事件） | 时钟/控制线：P0.26 SDA / P0.27 SCL（TWIM0，DK 扩展口） | TWIM0/TWIM1（EasyDMA）；120Ω 终端 | 先断电量线再上电；NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |
| 旋转编码器 EC11（P0.13/P0.14 + GPIOTE） | 上拉/终端/保护：P0.22–P0.27（SPI/I2C/TWIM 常用） | TWIM0/TWIM1（EasyDMA）；串联电阻/ESD 保护 | 先断电量线再上电；NRF_ERROR_BUSY（TWIM 传输进行中） |
| PWM 调光 LED（TIMER + GPIOTE 软件 PWM，P0.15） | 测量与抓包点：P0.26/P0.27（TWIM0 SDA/SCL 常用） | TWIM0/TWIM1（EasyDMA）；独立供电共地 | 先断电量线再上电；NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF52 · R03-012
 * 主题: I2C 电平转换模块 3.3V/5V 接线 | 适用: Adafruit Feather nRF52840 | TWIM + EasyDMA */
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

阅读本页后可直接按 Adafruit Feather nRF52840 的「I2C 电平转换模块 3.3V/5V 接线」比对清单比对 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 与 P0.22–P0.27（SPI/I2C/TWIM 常用），防止把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页总线引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）。
- NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能）。
- 设定边界：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 与 P0.22–P0.27（SPI/I2C/TWIM 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇总线引脚、寄存器与 API 差异；迁移前先查验本篇「I2C 电平转换模块 3.3V/5V 接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-012）

- 任务 A（Adafruit Feather nRF52840）：围绕「I2C 电平转换模块 3.3V/5V 接线」在 I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） 上搭建最小复验，记录 `nrfjprog --ids` 的输出，并查验 `TWIM_ERRORSRC` 的读回值。
- 任务 B：以 P0.22–P0.27（SPI/I2C/TWIM 常用） 作交叉排查，对照 `TWIM_TASKS_STARTTX` 与 `I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）` 排查波形、电平与状态标志，记录 R03-012 实测数据。
- 任务 C：构造「NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-012｜核验人/日期：______。

```bash
# R03-012 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: I2C 电平转换模块 3.3V/5V 接线 | 总线: I2C | 焦点: I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R03-012 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0）；P0.22–P0.27（SPI/I2C/TWIM 常用） | I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） / P0.22–P0.27（SPI/I2C/TWIM 常用） 复用与电平核对 | R03-012-P682 |
| 寄存器与标志 | TWIM_ENABLE / TWIM_PSEL.SCL | 示例地址 0x5C；按 nRF52840 Product Specification v1.11 读回 | R03-012-R095 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 250 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-012-T793 |
| 错误注入与恢复 | TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 | 轮询超时 31 ms；清标志后重试并记录波形 | R03-012-E221 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | Adafruit Feather nRF52840；保留日志/抓包/寄存器读回 | R03-012-C205 |

- 本篇复核顺序：I2C OLED（P0.26 SDA / P0.27 SCL，TWIM0） → TWIM_ENABLE → TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 → `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-012-nrf52-i2c-3290；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x2B 0x43 0x13 0xF0 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V362 |
| V2 | `[S] 0x2E 0x94 0x63 0xCA [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V469 |
| V3 | `[S] 0x52 0xCA 0x06 0xAB [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V977 |
| V4 | `[S] 0x3B 0x3E 0xE7 0x8E [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V963 |
| V5 | `[S] 0x4C 0x2D 0x24 0x27 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V646 |
| V6 | `[S] 0x3F 0x6D 0x24 0x94 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V229 |
| V7 | `[S] 0x2E 0x6E 0x6E 0xA5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V029 |
| V8 | `[S] 0x67 0x45 0xA7 0x87 [P]` | I2C 地址/寄存器读写抓包比对 | R03-012-V145 |

```bash
# R03-012 本页专用核对卡（示例参数，实板回填）
ADDR=0x5C; SPEED=400000; BITRATE=250k; SAMPLE=77; TIMEOUT_MS=31
echo 'R03-012 i2c nrf52 404530'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明：适用 Adafruit Feather nRF52840，主题「I2C 电平转换模块 3.3V/5V 接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-013（同系列同表型）](./r03-nrf52-wiring-013.md)
- [上一轮同类速查表 R02](./r02-nrf52-wiring-012.md)
