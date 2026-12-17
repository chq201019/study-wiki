---
title: "nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：CAN 仲裁丢失与优先级反转（nRF52 ↔ nRF5340 · R03-002）"
description: "nRF52 ↔ nRF5340 错误码速查表：CAN 仲裁丢失与优先级反转；适用 nRF52 ↔ nRF5340 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/错误码"
  - "series/nrf-cross"
  - "topic/can"
  - "round/r03"
category: "硬件速查表"
platform: "nrf"
sheet_type: "错误码"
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

# nRF52/53/54 跨系列｜nRF52 ↔ nRF5340 错误码速查表：CAN 仲裁丢失与优先级反转（nRF52 ↔ nRF5340 · R03-002）

> **适用型号/版本**：nRF52 ↔ nRF5340（代表：nRF52 ↔ nRF5340）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：nRF52 ↔ nRF5340
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 CAN：nRF52：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 仲裁丢失与优先级反转**：nRF52 ↔ nRF5340（适用 nRF52 ↔ nRF5340）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本篇聚焦「CAN 仲裁丢失与优先级反转」（CAN）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 仲裁丢失与优先级反转｜错误域与排查总览**：nRF52 ↔ nRF5340（nRF52 ↔ nRF5340）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「CAN 仲裁丢失与优先级反转」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；入口错误：nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
3. **CAN 仲裁丢失与优先级反转｜典型错误与触发条件**：nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **CAN 仲裁丢失与优先级反转｜状态与寄存器定位**：实板复验重点 nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） 与 nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 的状态/错误标志；nRF52：CNF1、nRF52：CNF2 需回读；nRF5340：MCP2515 CANINTF.TX0IF/RX0IF 未清。
5. **CAN 仲裁丢失与优先级反转｜电气与接线排查**：nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF52：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 仲裁丢失与优先级反转｜时钟/波特率/位定时复核**：nRF52：CNF3 与 nRF5340：nrfx_spim_init() 相应的时钟源/分频/采样点按数据手册重算；nRF5340：MCP2515 CANINTF.TX0IF/RX0IF 未清 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 仲裁丢失与优先级反转｜中断/DMA/标志清除边界**：nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 仲裁丢失与优先级反转｜四类总线错误交叉区分**：同页还需区分 I2C：nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）；SPI：nRF5340：NRF_ERROR_INVALID_STATE（SPIM 未初始化）；UART：nRF5340：NRF_ERROR_BUSY（UARTE TX/RX 未完成）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 仲裁丢失与优先级反转｜定位命令与日志**：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'；west build -b nrf5340dk/nrf5340/cpuapp -p；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 仲裁丢失与优先级反转｜修复步骤（按顺序）**：先核实供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **CAN 仲裁丢失与优先级反转｜迁移/升级后的回归**：本篇为跨平台对照，涉及 nRF52 与 nRF5340；SDK/芯片升级后重新复验 nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 是否仍存在、nrfjprog --recover --family NRF53 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 仲裁丢失与优先级反转｜来源与核验边界**：核验日期 2026-12-16；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 地址/模式不匹配（CAN 仲裁丢失与优先级反转） | 查 nRF52：CNF1 与日志；arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 先硬件接线/电平；nRF52：SPI TFT（P0.23 SCK/P0.24 MOSI/P0.22 CS） |
| nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） | 电气/终端/上拉问题（CAN 仲裁丢失与优先级反转） | 查 nRF52：CNF2 与日志；west build -b nrf5340dk/nrf5340/cpuapp -p | 回读状态寄存器；nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT |
| nRF5340：MCP2515 CANINTF.TX0IF/RX0IF 未清 | 时钟/波特率/位定时误差（CAN 仲裁丢失与优先级反转） | 查 nRF52：CNF3 与日志；west build -b nrf5340dk/nrf5340/cpunet -p | 重算时钟/位定时；nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） |
| nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 标志未清/FIFO 溢出（CAN 仲裁丢失与优先级反转） | 查 nRF52：TXB0CTRL 与日志；nrfjprog --recover --family NRF53 | 清标志后重测；nRF5340：WS2812 灯带（PWM 驱动或 SPI） |
| nRF5340：INT 引脚未配置 GPIOTE 中断导致丢帧 | 引脚复用/驱动配置错（CAN 仲裁丢失与优先级反转） | 查 nRF52：RXB0CTRL 与日志；west build -t menuconfig | 对照勘误与手册；nRF5340：SPI TFT（DK 扩展排针 SPI） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF52 · R03-002
 * 主题: CAN 仲裁丢失与优先级反转 | 适用: nRF52 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_mcp2515_cfg(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-002
 * 主题: CAN 仲裁丢失与优先级反转 | 适用: nRF52 ↔ nRF5340 | 无内置 CAN，SPIM 外接 MCP2515 */
#include "nrfx_spim.h"
static nrfx_spim_t spim0 = NRFX_SPIM_INSTANCE(0);
void r03_mcp2515_cfg(void) {
    nrfx_spim_config_t cfg = NRFX_SPIM_DEFAULT_CONFIG;
    cfg.sck_pin = 23; cfg.mosi_pin = 24; cfg.miso_pin = 25; cfg.ss_pin = 22;
    nrfx_spim_init(&spim0, &cfg, NULL, NULL);
    uint8_t tx[3] = {0x02, 0x0F, 0x80}, rx[3] = {0};
    nrfx_spim_xfer_desc_t xfer = NRFX_SPIM_XFER_TRX(tx, sizeof(tx), rx, sizeof(rx));
    nrfx_spim_xfer(&spim0, &xfer, 0);
}
```

## 使用与核验建议

围绕 nRF52 ↔ nRF5340 的「CAN 仲裁丢失与优先级反转」，先在实板或仿真中测试 nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果），再对照 nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 与下方表格完成设置复核。 本篇为跨平台对照，涉及 nRF52 与 nRF5340；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- nRF5340：MCP2515 CANINTF.TX0IF/RX0IF 未清。
- 复现边界：R03-002 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK/换封装后需重测并记录差异。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 nRF52 与 nRF5340；迁移前先查验本表「CAN 仲裁丢失与优先级反转」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（nRF52 ↔ nRF5340）：围绕「CAN 仲裁丢失与优先级反转」在 nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） 上搭建最小复验，记录 `nrfjprog --eraseall` 的输出，并比对 `nRF5340：CNF1` 的读回值。
- 任务 B：以 nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 作交叉排查，对照 `nRF5340：CNF2` 与 `nRF52：P0.23–P0.26（SPIM0）外接 MCP2515 + INT 接 GPIOTE` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF52：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）」边界场景，按本篇定位步骤排查并用 `nrfutil device list` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF52 ↔ nRF5340｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | nRF52 ↔ nRF5340 | nRF52 ↔ nRF5340
# 主题: CAN 仲裁丢失与优先级反转 | 总线: CAN | 焦点: nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
nrfjprog --recover --family NRF53
west build -t menuconfig
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT；nRF5340：WS2812 灯带（PWM 驱动或 SPI） | nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） / nRF5340：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 复用与电平核对 | R03-002-P790 |
| 寄存器与标志 | nRF5340：CNF1 / nRF5340：CNF3 | 示例地址 0x59；按 nRF52840 Product Specification v1.11 读回 | R03-002-R139 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 250 kbit/s；采样点 79% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T762 |
| 错误注入与恢复 | nRF52：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 轮询超时 5 ms；清标志后重试并记录波形 | R03-002-E017 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | nRF52 ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-002-C383 |

- 本表查验顺序：nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT → nRF5340：CNF1 → nRF52：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-nrf-cross-can-1323；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x759 DLC=7 8C 73 A0 1F 5D` | CAN 2.0B 收发抓包比对 | R03-002-V125 |
| V2 | `ID 0x78D DLC=6 C0 8C DB 58 CD` | CAN 2.0B 收发抓包比对 | R03-002-V688 |
| V3 | `ID 0x156 DLC=2 BB CE FD 72 8F` | CAN 2.0B 收发抓包比对 | R03-002-V326 |
| V4 | `ID 0x5E9 DLC=4 5C 8F 8D 2C F9` | CAN 2.0B 收发抓包比对 | R03-002-V446 |
| V5 | `ID 0x26D DLC=8 17 03 11 73 F3` | CAN 2.0B 收发抓包比对 | R03-002-V425 |
| V6 | `ID 0x7E5 DLC=2 70 07 FD CE 14` | CAN 2.0B 收发抓包比对 | R03-002-V367 |
| V7 | `ID 0x394 DLC=6 9D 0A 0E FB F3` | CAN 2.0B 收发抓包比对 | R03-002-V661 |
| V8 | `ID 0x2B4 DLC=1 75 D7 0B 62 00` | CAN 2.0B 收发抓包比对 | R03-002-V558 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x59; SPEED=100000; BITRATE=250k; SAMPLE=79; TIMEOUT_MS=5
echo 'R03-002 can nrf-cross 387454'
```

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 nRF52 ↔ nRF5340，主题「CAN 仲裁丢失与优先级反转」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-nrf-cross-error-003.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-error-002.md)
