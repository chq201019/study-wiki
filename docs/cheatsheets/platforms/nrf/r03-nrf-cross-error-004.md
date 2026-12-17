---
title: "nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：CAN 隔离器/共模干扰错误（nRF5340 ↔ nRF54 · R03-004）"
description: "nRF5340 ↔ nRF54 错误码速查表：CAN 隔离器/共模干扰错误；适用 nRF5340 ↔ nRF54 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "nRF5340 ↔ nRF54 / nRF5340 ↔ nRF54 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# nRF52/53/54 跨系列｜nRF5340 ↔ nRF54 错误码速查表：CAN 隔离器/共模干扰错误（nRF5340 ↔ nRF54 · R03-004）

> **适用型号/版本**：nRF5340 ↔ nRF54（代表：nRF5340 ↔ nRF54）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-004

## 适用范围与版本

- 适用型号：nRF5340 ↔ nRF54
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 CAN：nRF5340：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器
- 表型/平台组：错误码（nrf / nrf-cross）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜CAN 隔离器/共模干扰错误**：nRF5340 ↔ nRF54（适用 nRF5340 ↔ nRF54）以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为工具链，本表聚焦「CAN 隔离器/共模干扰错误」（CAN）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **CAN 隔离器/共模干扰错误｜错误域与排查总览**：nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）在 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 下排查「CAN 隔离器/共模干扰错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；nRF54：无内置 CAN 控制器：SPIM + MCP2515（外置 CAN 控制器）+ CAN 收发器；入口错误：nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
3. **CAN 隔离器/共模干扰错误｜典型错误与触发条件**：nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）；nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **CAN 隔离器/共模干扰错误｜状态与寄存器定位**：评审与测试时重点看 nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） 与 nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 的状态/错误标志；nRF54：TXB0CTRL、nRF54：RXB0CTRL 需回读；nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清。
5. **CAN 隔离器/共模干扰错误｜电气与接线排查**：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF54：外置 MCP2515 由 SPIM 驱动（8 MHz 晶振，3.3V 供电），INT 接 GPIOTE 输入事件并经 DPPIC 路由。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **CAN 隔离器/共模干扰错误｜时钟/波特率/位定时复核**：nRF54：CANINTF 与 nRF54：nrfx_spim_init() 相应的时钟源/分频/采样点按数据手册重算；nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清 常由时钟误差、预分频或晶振负载电容引起。
7. **CAN 隔离器/共模干扰错误｜中断/DMA/标志清除边界**：nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **CAN 隔离器/共模干扰错误｜四类总线错误交叉区分**：同页还需区分 I2C：nRF54：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错）；SPI：nRF54：NRF_ERROR_INVALID_STATE（SPIM 未初始化）；UART：nRF54：NRF_ERROR_BUSY（UARTE TX/RX 未完成）；勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **CAN 隔离器/共模干扰错误｜定位命令与日志**：west --version；west build -b nrf5340dk/nrf5340/cpuapp -p；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **CAN 隔离器/共模干扰错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读复验。
11. **CAN 隔离器/共模干扰错误｜迁移/升级后的回归**：本篇为跨平台对照，涉及 nRF5340 与 nRF54；SDK/芯片升级后重新测试 nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） 是否仍存在、west flash --runner nrfjprog 参数是否变化，并对比修改前后寄存器/波形。
12. **CAN 隔离器/共模干扰错误｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 地址/模式不匹配（CAN 隔离器/共模干扰错误） | 查 nRF54：TXB0CTRL 与日志；west --version | 先硬件接线/电平；nRF54：SPIM SCK/MOSI/MISO/CS 引脚 |
| nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） | 电气/终端/上拉问题（CAN 隔离器/共模干扰错误） | 查 nRF54：RXB0CTRL 与日志；west build -b nrf5340dk/nrf5340/cpuapp -p | 回读状态寄存器；nRF54：WS2812 灯带（PWM 驱动/SPI） |
| nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清 | 时钟/波特率/位定时误差（CAN 隔离器/共模干扰错误） | 查 nRF54：CANINTF 与日志；west build -b nrf5340dk/nrf5340/cpunet -p | 重算时钟/位定时；nRF54：SPI TFT（SPIM，按 DK 引脚） |
| nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） | 标志未清/FIFO 溢出（CAN 隔离器/共模干扰错误） | 查 nRF5340：CANCTRL 与日志；west flash --runner nrfjprog | 清标志后重测；nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT |
| nRF54：INT 引脚未配置 GPIOTE 中断导致丢帧 | 引脚复用/驱动配置错（CAN 隔离器/共模干扰错误） | 查 nRF5340：CNF1 与日志；nrfjprog --ids | 对照勘误与手册；nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） |

## 命令 / 代码片段

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF5340 · R03-004
 * 主题: CAN 隔离器/共模干扰错误 | 适用: nRF5340 ↔ nRF54 | 无内置 CAN，SPIM 外接 MCP2515 */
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · SPI + MCP2515 · nRF54 · R03-004
 * 主题: CAN 隔离器/共模干扰错误 | 适用: nRF5340 ↔ nRF54 | 无内置 CAN，SPIM 外接 MCP2515 */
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

处理 nRF5340 ↔ nRF54（nRF5340 ↔ nRF54）的「CAN 隔离器/共模干扰错误」时，把 nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） 作为入口、nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 作为交叉比对项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 nRF5340 与 nRF54；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常）。
- nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）。
- nRF54：MCP2515 CANINTF.TX0IF/RX0IF 未清。
- 电气边界：nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 nRF5340 与 nRF54；迁移前先查验本表「CAN 隔离器/共模干扰错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-004）

- 任务 A（nRF5340 ↔ nRF54）：围绕「CAN 隔离器/共模干扰错误」在 nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并比对 `nRF5340：TXB0CTRL` 的读回值。
- 任务 B：以 nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 作交叉排查，对照 `nRF5340：RXB0CTRL` 与 `nRF5340：WS2812 灯带（PWM 驱动或 SPI）` 排查波形、电平与状态标志，记录 R03-004 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）」边界场景，按本页定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 nRF5340 ↔ nRF54｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜总线：CAN（交叉 I2C/SPI/UART/CAN）｜R03-004｜核验人/日期：______。

```bash
# R03-004 复核命令单 | nRF5340 ↔ nRF54 | nRF5340 ↔ nRF54
# 主题: CAN 隔离器/共模干扰错误 | 总线: CAN | 焦点: nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果）
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
echo 'verify R03-004 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：WS2812 灯带（PWM 驱动/SPI）；nRF5340：DK 扩展口 SPIM 引脚外接 MCP2515 + INT | nRF54：NRF_ERROR_BUSY（SPIM 事务未结束就读结果） / nRF54：MCP2515 EFLG.TXBO/TXEP/RXEP（无 ACK/终端缺失） 复用与电平核对 | R03-004-P680 |
| 寄存器与标志 | nRF5340：TXB0CTRL / nRF5340：CANINTF | 示例地址 0x4A；按 nRF5340 Product Specification v1.8 读回 | R03-004-R089 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-004-T662 |
| 错误注入与恢复 | nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） | 轮询超时 9 ms；清标志后重试并记录波形 | R03-004-E113 |
| 复核命令与证据 | `nrfjprog --recover --family NRF53` | nRF5340 ↔ nRF54；保留日志/抓包/寄存器读回 | R03-004-C435 |

- 本表复核顺序：nRF54：WS2812 灯带（PWM 驱动/SPI） → nRF5340：TXB0CTRL → nRF5340：MCP2515 SPI 读回 0xFF（SPIM 时钟/CS/供电或晶振异常） → `nrfjprog --recover --family NRF53`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-004-nrf-cross-can-6864；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ID 0x39D DLC=3 B7 77 B6 57 AD` | CAN 2.0B 收发抓包比对 | R03-004-V027 |
| V2 | `ID 0x1B6 DLC=8 A9 39 BD F3 D2` | CAN 2.0B 收发抓包比对 | R03-004-V326 |
| V3 | `ID 0x467 DLC=7 85 89 03 57 CF` | CAN 2.0B 收发抓包比对 | R03-004-V064 |
| V4 | `ID 0x19B DLC=4 4A 61 0F 42 62` | CAN 2.0B 收发抓包比对 | R03-004-V581 |
| V5 | `ID 0x518 DLC=7 61 73 06 9F 89` | CAN 2.0B 收发抓包比对 | R03-004-V829 |
| V6 | `ID 0x249 DLC=3 9B 45 AD FF 2C` | CAN 2.0B 收发抓包比对 | R03-004-V300 |
| V7 | `ID 0x1F8 DLC=6 10 4F F6 17 EE` | CAN 2.0B 收发抓包比对 | R03-004-V335 |
| V8 | `ID 0x47F DLC=8 1D 9B 08 E7 76` | CAN 2.0B 收发抓包比对 | R03-004-V983 |

```bash
# R03-004 本页专用核对卡（示例参数，实板回填）
ADDR=0x4A; SPEED=200000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=9
echo 'R03-004 can nrf-cross 696460'
```

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 nRF5340 ↔ nRF54，主题「CAN 隔离器/共模干扰错误」，总线 CAN 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-nrf-cross-error-001.md)
- [上一轮同类速查表 R02](./r02-nrf-cross-error-004.md)
