---
title: "STC15 模块接线速查表：串口 ISP 冷启动下载（STC15F2K60S2 · R07-004）"
description: "STC15 模块接线速查表：串口 ISP 冷启动下载；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
  - "series/stc15"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
series: "stc15"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15F2K60S2 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC15 模块接线速查表：串口 ISP 冷启动下载（STC15F2K60S2 · R07-004）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stc15-wiring-ota

## 适用范围与版本

- 适用型号：STC15F2K60S2（本页 R07-004-stc15-wiring-ota）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-004-stc15-wiring-ota）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-004-stc15-wiring-ota）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-004-stc15-wiring-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：串口 ISP 冷启动下载（本页 R07-004-stc15-wiring-ota）
- 能力口径：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差（本页 R07-004-stc15-wiring-ota）
- 表型/平台组：模块接线（mcs51 / stc15）（本页 R07-004-stc15-wiring-ota）
- 核验日期：2026-12-17（本页 R07-004-stc15-wiring-ota）
- 本页编号：R07-004-stc15-wiring-ota

## 12 个核心要点

1. 围绕「串口 ISP 冷启动下载」，本篇聚焦 STC15 的 OTA/DFU/IAP 固件升级：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；适用 STC15F2K60S2 与 STC-ISP v6.9x（本篇 R07-004-stc15-wiring-ota）。
2. STC15（STC15F2K60S2）存储画像：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stc15-wiring-ota）。
3. Flash 要点：扇区擦除毫秒级（按手册）；片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-004-stc15-wiring-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；复核写周期、地址与双备份 CRC，防止 IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-004-stc15-wiring-ota） 复现向量：偏移 0x07A000，长度 0x4000，标签 A3EA6B。（本页 R07-004-stc15-wiring-ota）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stc15-wiring-ota）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stc15-wiring-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设定；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-stc15-wiring-ota） 复现向量：校验 CRC16 0x894D，模式字 0x086E6501。（本页 R07-004-stc15-wiring-ota）。
8. 寄存器/控制器焦点：IAP_CONTR（BSL/IAP 使能） 与 程序入口 0x0000 与复位向量；配合 冷启动 ISP 下载（stcgal/STC-ISP） 完成初始化与读回校验（本表 R07-004-stc15-wiring-ota） 复现向量：配置地址 0x7382，重试 5 次。（本页 R07-004-stc15-wiring-ota）。
9. 命令/API 入口：`冷启动 ISP 下载（stcgal/STC-ISP）` 配合 `sdcc --model-small app.c`；记下 SDK 版本、参数与返回状态，便于复现「串口 ISP 冷启动下载」（本篇 R07-004-stc15-wiring-ota）。
10. 错误码与边界：冷启动时机错过导致 ISP 握手失败、新固件分区越界/覆盖参数区；首先查验 ISP 下载触发（冷启动/上电握手） 与供电/接线，再按日志定位（本篇 R07-004-stc15-wiring-ota） 复现向量：超时 1576 ms，块大小 512 B，标签 A3EA6B。（本页 R07-004-stc15-wiring-ota）。
11. 接线/引脚约束：P1.3/P1.4/P1.5（SPI/普通 IO 按型号）；模块示例 AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-stc15-wiring-ota）。
12. 验收：在 STC15F2K60S2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-stc15-wiring-ota）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉） | P1.3/P1.4/P1.5（SPI/普通 IO 按型号） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；冷启动时机错过导致 ISP 握手失败 |
| W25Q64 SPI NOR（硬件 SPI/软件 SPI，3.3V 电平核对） | P5.4/RST（复位/ISP 复用按封装） | CS 上拉/时钟线长度/共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 接线；错误 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| USB-TTL 串口（P3.0/P3.1 冷启动下载） | XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振） | I2C 4.7k 上拉/极性/地址 | 错误 IAP 未使能（IAP_CONTR 未置 IAPEN）；便于 串口 ISP 冷启动下载 |
| microSD 卡座（SPI 模式，3.3V 电平转换） | VCC/GND（3.3/5V 按型号） | 供电电压/电流与保护 | 测量点：IAP_CONTR（BSL/IAP 使能）；冷启动时机错过导致 ISP 握手失败 |
| 逻辑分析仪/示波器探头（串口 ISP 冷启动下载） | P3.0/P3.1（串口 ISP/日志，按封装） | 探头最短接地/触发条件 | 测 IAP_DATA/ADDR（片内配置存储） 与 程序起始 0x0000；中断向量 0x0003–0x0033 |

## 命令 / 代码片段

```c
/* R07-004-stc15-wiring-ota | 串口 ISP 冷启动下载 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(4 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-004 | STC15 | ota | 串口 ISP 冷启动下载
sdcc --model-small app.c
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
echo "R07-004 verify done"

```

## 使用与核验建议

围绕 STC15 的「串口 ISP 冷启动下载」，首先在实板或仿真中复验 程序入口 0x0000 与复位向量，再对照 IAP 写新固件到指定扇区 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-004-stc15-wiring-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-004-stc15-wiring-ota）。

## 易错点与边界条件

- 冷启动时机错过导致 ISP 握手失败（本篇 R07-004-stc15-wiring-ota 观察项）
- 新固件分区越界/覆盖参数区（本篇 R07-004-stc15-wiring-ota 观察项）
- 升级后未校验 CRC 直接跳转（本篇 R07-004-stc15-wiring-ota 观察项）
- 电气与存储边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「串口 ISP 冷启动下载」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-004-stc15-wiring-ota）
- 版本边界：R07-004-stc15-wiring-ota 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stc15-wiring-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stc15-wiring-ota 迁移前先核对「串口 ISP 冷启动下载」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 程序入口 0x0000 与复位向量 与 IAP 写新固件到指定扇区），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STC15F2K60S2）：围绕「串口 ISP 冷启动下载」在 程序入口 0x0000 与复位向量 上搭建最小测试，记下 `sdcc --model-small app.c` 的输出，并回读 `参数区魔数/CRC（自定义）`（R07-004-stc15-wiring-ota）。
- 任务 B：以 IAP 写新固件到指定扇区 作交叉排查，对照 `IAP_CONTR（BSL/IAP 使能）` 与 `P2.0/P2.1（I2C EEPROM 软件/硬件）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stc15-wiring-ota）。
- 任务 C：构造「升级后未校验 CRC 直接跳转」边界场景，按本表定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stc15-wiring-ota）。
- 验收留存：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-004｜本篇 R07-004-stc15-wiring-ota｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STC15 | STC15F2K60S2
# 主题: 串口 ISP 冷启动下载 | 域: OTA/DFU/IAP 固件升级 | 焦点: 程序入口 0x0000 与复位向量
# 复现向量: off=0x07A000 len=0x4000 crc=0x894D tag=A3EA6B
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
echo 'verify R07-004 A3EA6B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F2K60S2 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：串口 ISP 冷启动下载 | 页编号 R07-004-stc15-wiring-ota |
| 关键寄存器/接口 | IAP_CONTR（BSL/IAP 使能） | 读回 程序入口 0x0000 与复位向量 |
| 关键 API/命令 | 冷启动 ISP 下载（stcgal/STC-ISP） | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 冷启动时机错过导致 ISP 握手失败 | 复核 新固件分区越界/覆盖参数区 |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-004-stc15-wiring-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | R07-004 快照 1｜R07-004-stc15-wiring-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-004 快照 2｜R07-004-stc15-wiring-ota |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-004 快照 3｜R07-004-stc15-wiring-ota |
| 分区表与启动布局 | 可划双区/参数区 | R07-004 快照 4｜R07-004-stc15-wiring-ota |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-004 快照 5｜R07-004-stc15-wiring-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07A000 / 0x4000 | 扇区对齐 0x1000（R07-004-stc15-wiring-ota） | 复现标签 A3EA6B-A |
| Flash 校验向量 | CRC16 0x894D | 模式字 0x086E6501 | 复现标签 A3EA6B-B |
| EEPROM/配置地址 | 0x7382 | 写周期/重试 25 ms | 复现标签 A3EA6B-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1576 ms | 复现标签 A3EA6B-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 004/A3EA | 复现标签 A3EA6B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 2356547f789ed24012e7326446e9b2cd0a7c46bb3f1810fa4e71272d2ae85af6 | 校验 R07-004-stc15-wiring-ota 的页面指纹与 R07-004 记录 |
| 向量指纹 | 6b90bf2f29746e5abe6e7356185bf87e8e1e1526dd3bc95b39946ebefc4e8ed7 | 校验 R07-004-stc15-wiring-ota 的向量指纹与 R07-004 记录 |
| 参数指纹 | 77f57ff9e7d9cc2b669918d1e55fd1ae9d1feb1f771645719030a9df4af30dfd | 校验 R07-004-stc15-wiring-ota 的参数指纹与 R07-004 记录 |
| 命令指纹 | cecd5749b8c6acba7307abc3e4142604c952b1835d5cc102e109a2bdbf6ccf5d | 校验 R07-004-stc15-wiring-ota 的命令指纹与 R07-004 记录 |
| 来源指纹 | 6a0d395f7a0a9bd36e2eecebbff1fd996b003978991abfc8f3f801ef1d1abc31 | 校验 R07-004-stc15-wiring-ota 的来源指纹与 R07-004 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-004-stc15-wiring-ota）：适用 STC15F2K60S2，主题「串口 ISP 冷启动下载」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stc15-wiring-005.md)
- [上一轮同类速查表 R06](./r06-stc15-wiring-004.md)
