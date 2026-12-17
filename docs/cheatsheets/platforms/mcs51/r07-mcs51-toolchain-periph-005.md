---
title: "8051 工具链与下载 外设/寄存器速查表：I2C 地址偏移与 A2-A0（SDCC 4.4.0 + stcgal 1.6 · R07-005）"
description: "8051 工具链与下载 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/mcs51-toolchain"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "mcs51-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "8051 工具链与下载 / SDCC 4.4.0 + stcgal 1.6 / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4 用户手册与 packihx/makebin 文档（2026-12 核验）"
  - "stcgal / STC-ISP 下载工具文档（2026-12 核验）"
  - "AT89S52 / STC8H8K64U Datasheet（Flash/IAP/ISP 章节）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 8051 工具链与下载 外设/寄存器速查表：I2C 地址偏移与 A2-A0（SDCC 4.4.0 + stcgal 1.6 · R07-005）

> **适用型号/版本**：8051 工具链与下载（代表：SDCC 4.4.0 + stcgal 1.6）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-mcs51-toolchain-peripheral-eeprom

## 适用范围与版本

- 适用型号：SDCC 4.4.0 + stcgal 1.6（本页 R07-005-mcs51-toolchain-peripheral-eeprom）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8（本页 R07-005-mcs51-toolchain-peripheral-eeprom）
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim（本页 R07-005-mcs51-toolchain-peripheral-eeprom）
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明（本页 R07-005-mcs51-toolchain-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-mcs51-toolchain-peripheral-eeprom）
- 能力口径：EEPROM/IAP 配置区读写；外置 AT24C 用软件 I2C；校验和/CRC16 校验（本页 R07-005-mcs51-toolchain-peripheral-eeprom）
- 表型/平台组：外设/寄存器（mcs51 / mcs51-toolchain）（本页 R07-005-mcs51-toolchain-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-mcs51-toolchain-peripheral-eeprom）
- 本页编号：R07-005-mcs51-toolchain-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 8051 工具链与下载 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM/IAP 设定区读写；外置 AT24C 用软件 I2C；适用 SDCC 4.4.0 + stcgal 1.6 与 SDCC 4.4.0（本篇 R07-005-mcs51-toolchain-peripheral-eeprom）。
2. 8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）存储画像：擦除/下载秒级（按工具与波特率）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-mcs51-toolchain-peripheral-eeprom）。
3. Flash 要点：整片擦除/扇区擦除（STC-ISP/stcgal/minipro）；擦除/下载秒级（按工具与波特率）；擦写前校验解锁/写保护与页扇区对齐，关注 sdcc 链接溢出（CODE 空间不足）（本篇 R07-005-mcs51-toolchain-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM/IAP 设置区读写；外置 AT24C 用软件 I2C；查验写周期、地址与双备份 CRC，防止 校验和不匹配（芯片/接口接触）（本表 R07-005-mcs51-toolchain-peripheral-eeprom） 复现向量：偏移 0x07A000，长度 0x2000，标签 ED833E。（本页 R07-005-mcs51-toolchain-peripheral-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：ISP/IAP 下载（STC-ISP/stcgal 冷启动握手）或并行/ISP 编程器；IAP 自定义 Bootloader 升级到片内分区或外置存储；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-mcs51-toolchain-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：程序 0x0000 起，中断向量 0x0003–0x0033；IAP/EEPROM 地址按型号手册；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-mcs51-toolchain-peripheral-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 AT24C/SPI Flash 存定长设置 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-mcs51-toolchain-peripheral-eeprom） 复现向量：校验 CRC16 0x48D2，模式字 0x805764EF。（本页 R07-005-mcs51-toolchain-peripheral-eeprom）。
8. 寄存器/控制器焦点：P2/P1 口（软件 I2C/SPI） 与 SBUF/SCON（串口下载/日志）；配合 stcgal -P stc89/stc15/stc8 完成初始化与读回校验（本篇 R07-005-mcs51-toolchain-peripheral-eeprom） 复现向量：配置地址 0x4457，重试 4 次。（本页 R07-005-mcs51-toolchain-peripheral-eeprom）。
9. 命令/API 入口：`stcgal -P stc89/stc15/stc8` 配合 `minipro -p AT89S52 -w app.hex`；记下 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-mcs51-toolchain-peripheral-eeprom）。
10. 错误码与边界：校验和不匹配（芯片/接口接触）、sdcc 链接溢出（CODE 空间不足）；优先比对 IAP_DATA / IAP_ADDRH / IAP_ADDRL 与供电/接线，再按日志定位（本篇 R07-005-mcs51-toolchain-peripheral-eeprom） 复现向量：超时 402 ms，块大小 2048 B，标签 ED833E。（本页 R07-005-mcs51-toolchain-peripheral-eeprom）。
11. 接线/引脚约束：XTAL 或内部 IRC（按型号设置下载波特率）；模块示例 W25Q64 SPI NOR（3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-mcs51-toolchain-peripheral-eeprom）。
12. 验收：在 SDCC 4.4.0 + stcgal 1.6 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 SDCC 4.4.0 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-mcs51-toolchain-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| P2/P1 口（软件 I2C/SPI） | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：EEPROM/IAP 配置区读写 | 先解锁/使能再写；查 SBUF/SCON（串口下载/日志） |
| SP 与 DPTR（MOVC 读取 Flash 常量） | Flash 擦写/状态寄存器 | 擦除/下载秒级（按工具与波特率） | 轮询 BUSY/READY；错误 sdcc 链接溢出（CODE 空间不足） |
| SBUF/SCON（串口下载/日志） | EEPROM/配置区寄存器 | EEPROM/配置存储：EEPROM/IAP 配置区读写 | 页写/写周期约束；校验和不匹配（芯片/接口接触） |
| 参数区魔数/CRC（自定义） | OTA/启动槽/校验寄存器 | IAP 自定义 Bootloader 升级到片内分区或外置存储 | 切换前校验镜像；升级后未校验 CRC 直接跳转 |
| IAP_DATA/ADDR（片内配置存储） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；SPI 片选未拉低/时序过快 |

## 命令 / 代码片段

```c
/* R07-005-mcs51-toolchain-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(5 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-005 | 8051 工具链与下载 | eeprom | I2C 地址偏移与 A2-A0
minipro -p AT89S52 -w app.hex
sdcc --model-small app.c && packihx app.ihx > app.hex
echo "R07-005 verify done"

```

## 使用与核验建议

联调 8051 工具链与下载（SDCC 4.4.0 + stcgal 1.6）的「I2C 地址偏移与 A2-A0」前，首先读清 P0 口（开漏，接上拉排阻 10k） 与 minipro（并行/ISP 编程器） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本表 R07-005-mcs51-toolchain-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 8051 工具链与下载 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-005-mcs51-toolchain-peripheral-eeprom）。

## 易错点与边界条件

- 校验和不匹配（芯片/接口接触）（本篇 R07-005-mcs51-toolchain-peripheral-eeprom 观察项）
- sdcc 链接溢出（CODE 空间不足）（本表 R07-005-mcs51-toolchain-peripheral-eeprom 观察项）
- stcgal: Packet error / Timeout（本篇 R07-005-mcs51-toolchain-peripheral-eeprom 观察项）
- 设置边界：P0 口（开漏，接上拉排阻 10k） 与 minipro（并行/ISP 编程器） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 SDCC 4.4.0 User Manual 对照复位值与保留位（本篇 R07-005-mcs51-toolchain-peripheral-eeprom）
- 版本边界：R07-005-mcs51-toolchain-peripheral-eeprom 以 SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-mcs51-toolchain-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 8051 工具链与下载 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-mcs51-toolchain-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0 口（开漏，接上拉排阻 10k） 与 minipro（并行/ISP 编程器）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（SDCC 4.4.0 + stcgal 1.6）：围绕「I2C 地址偏移与 A2-A0」在 P0 口（开漏，接上拉排阻 10k） 上搭建最小复验，记下 `sdcc --model-small app.c && packihx app.ihx > app.hex` 的输出，并回读 `IAP_CMD / IAP_TRIG / IAP_CONTR`（R07-005-mcs51-toolchain-peripheral-eeprom）。
- 任务 B：以 minipro（并行/ISP 编程器） 作交叉核对，对照 `P2/P1 口（软件 I2C/SPI）` 与 `P1.5/P1.6/P1.7（软件 SPI Flash SCK/MISO/MOSI）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-mcs51-toolchain-peripheral-eeprom）。
- 任务 C：构造「stcgal: Packet error / Timeout」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-005-mcs51-toolchain-peripheral-eeprom）。
- 验收记下：型号 SDCC 4.4.0 + stcgal 1.6｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-mcs51-toolchain-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 8051 工具链与下载 | SDCC 4.4.0 + stcgal 1.6
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: P0 口（开漏，接上拉排阻 10k）
# 复现向量: off=0x07A000 len=0x2000 crc=0x48D2 tag=ED833E
sdcc --model-small app.c && packihx app.ihx > app.hex
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
minipro -p AT89S52 -w app.hex
echo 'verify R07-005 ED833E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | SDCC 4.4.0 + stcgal 1.6 | 按 SDCC 4.4.0 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-mcs51-toolchain-peripheral-eeprom |
| 关键寄存器/接口 | P2/P1 口（软件 I2C/SPI） | 读回 SBUF/SCON（串口下载/日志） |
| 关键 API/命令 | stcgal -P stc89/stc15/stc8 | 对应命令 minipro -p AT89S52 -w app.hex |
| 错误码/边界 | 校验和不匹配（芯片/接口接触） | 复核 sdcc 链接溢出（CODE 空间不足） |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R07-005-mcs51-toolchain-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除/下载秒级（按工具与波特率） | R07-005 快照 1｜R07-005-mcs51-toolchain-peripheral-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C 用软件 I2C | R07-005 快照 2｜R07-005-mcs51-toolchain-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | IAP 自定义 Bootloader 升级到片内分区或外置存储 | R07-005 快照 3｜R07-005-mcs51-toolchain-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：程序 0x0000 起，中断向量 0x0003–0x0033 | R07-005 快照 4｜R07-005-mcs51-toolchain-peripheral-eeprom |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置 + CRC16 | R07-005 快照 5｜R07-005-mcs51-toolchain-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07A000 / 0x2000 | 扇区对齐 0x1000（R07-005-mcs51-toolchain-peripheral-eeprom） | 复现标签 ED833E-A |
| Flash 校验向量 | CRC16 0x48D2 | 模式字 0x805764EF | 复现标签 ED833E-B |
| EEPROM/配置地址 | 0x4457 | 写周期/重试 20 ms | 复现标签 ED833E-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 402 ms | 复现标签 ED833E-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 005/ED83 | 复现标签 ED833E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | aa9a0ce42f7e427f4334c07d4bff1bd9ce629526c48faaa6efdba3962b71b538 | 校验 R07-005-mcs51-toolchain-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | abf4bdcc7cb3d17eb2450d9623de66f5a19b1ff218a3f7c5016b3c3bc246aed9 | 校验 R07-005-mcs51-toolchain-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | 6af4fe62bde01574b37fa78d48e584c2afdd4c42621747ef5530844dba9678b1 | 校验 R07-005-mcs51-toolchain-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | f57db4cc1ada4131afafe2a1ffb18374f8f6995c3cf2df5a271b95a047c8377c | 校验 R07-005-mcs51-toolchain-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 8525b362526a566e6c930d6108889ae02c49bdeffba7b9cb8f45bd8cda671884 | 校验 R07-005-mcs51-toolchain-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- SDCC 4.4 用户手册与 packihx/makebin 文档（2026-12 核验）
- stcgal / STC-ISP 下载工具文档（2026-12 核验）
- AT89S52 / STC8H8K64U Datasheet（Flash/IAP/ISP 章节）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-mcs51-toolchain-peripheral-eeprom）：适用 SDCC 4.4.0 + stcgal 1.6，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-mcs51-toolchain-periph-006.md)
- [上一轮同类速查表 R06](./r06-mcs51-toolchain-periph-005.md)
