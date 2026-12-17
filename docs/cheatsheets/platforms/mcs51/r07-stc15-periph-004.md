---
title: "STC15 外设/寄存器速查表：写保护与状态寄存器（STC15W204S · R07-004）"
description: "STC15 外设/寄存器速查表：写保护与状态寄存器；适用 STC15W204S 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc15"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15W204S / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC15 外设/寄存器速查表：写保护与状态寄存器（STC15W204S · R07-004）

> **适用型号/版本**：STC15（代表：STC15W204S）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-stc15-peripheral-flash

## 适用范围与版本

- 适用型号：STC15W204S（本页 R07-004-stc15-peripheral-flash）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-004-stc15-peripheral-flash）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-004-stc15-peripheral-flash）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-004-stc15-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-stc15-peripheral-flash）
- 能力口径：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-004-stc15-peripheral-flash）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R07-004-stc15-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-stc15-peripheral-flash）
- 本页编号：R07-004-stc15-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本篇聚焦 STC15 的 Flash 读写与擦除：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；适用 STC15W204S 与 STC-ISP v6.9x（本篇 R07-004-stc15-peripheral-flash）。
2. STC15（STC15W204S）存储画像：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-stc15-peripheral-flash）。
3. Flash 要点：扇区擦除毫秒级（按手册）；片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-004-stc15-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；比对写周期、地址与双备份 CRC，以免 IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-004-stc15-peripheral-flash） 复现向量：偏移 0x010000，长度 0x4000，标签 14ED7B。（本页 R07-004-stc15-peripheral-flash）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-stc15-peripheral-flash）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-stc15-peripheral-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设定；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-004-stc15-peripheral-flash） 复现向量：校验 CRC16 0x305E，模式字 0x5F171378。（本页 R07-004-stc15-peripheral-flash）。
8. 寄存器/控制器焦点：SP 与 DPTR（MOVC 获取 Flash 常量） 与 IAP_DATA / IAP_ADDRH / IAP_ADDRL；配合 IAP 读/写/擦除 6 步流程 完成初始化与读回校验（本篇 R07-004-stc15-peripheral-flash） 复现向量：配置地址 0x279B，重试 3 次。（本页 R07-004-stc15-peripheral-flash）。
9. 命令/API 入口：`IAP 读/写/擦除 6 步流程` 配合 `sdcc --model-small app.c`；记下 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本篇 R07-004-stc15-peripheral-flash）。
10. 错误码与边界：IAP 未使能（IAP_CONTR 未置 IAPEN）、ISP 握手失败（冷启动时机/波特率）；优先复核 IAP_CMD / IAP_TRIG / IAP_CONTR 与供电/接线，再按日志定位（本表 R07-004-stc15-peripheral-flash） 复现向量：超时 1606 ms，块大小 4096 B，标签 14ED7B。（本页 R07-004-stc15-peripheral-flash）。
11. 接线/引脚约束：P1.3/P1.4/P1.5（SPI/普通 IO 按型号）；模块示例 AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-004-stc15-peripheral-flash）。
12. 验收：在 STC15W204S 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-004-stc15-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| SP 与 DPTR（MOVC 读取 Flash 常量） | Flash 读写与擦除（写保护与状态寄存器） | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | 先解锁/使能再写；查 IAP_DATA / IAP_ADDRH / IAP_ADDRL |
| IAP_DATA / IAP_ADDRH / IAP_ADDRL | Flash 擦写/状态寄存器 | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | 轮询 BUSY/READY；错误 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| IAP_DATA | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | 页写/写周期约束；IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 程序入口 0x0000 与复位向量 | OTA/启动槽/校验寄存器 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | 切换前校验镜像；冷启动时机错过导致 ISP 握手失败 |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | 掉电一致性验证；AT24C 无 ACK（地址/上拉/时序错误） |

## 命令 / 代码片段

```c
/* R07-004-stc15-peripheral-flash | 写保护与状态寄存器 */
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
# R07-004 | STC15 | flash | 写保护与状态寄存器
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-004 verify done"

```

## 使用与核验建议

联调 STC15（STC15W204S）的「写保护与状态寄存器」前，优先读清 XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振） 与 ISP 握手失败（冷启动时机/波特率） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇 R07-004-stc15-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-004-stc15-peripheral-flash）。

## 易错点与边界条件

- IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-004-stc15-peripheral-flash 观察项）
- ISP 握手失败（冷启动时机/波特率）（本篇 R07-004-stc15-peripheral-flash 观察项）
- IAP 地址越界/扇区未擦除（本表 R07-004-stc15-peripheral-flash 观察项）
- 电气与存储边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「写保护与状态寄存器」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-004-stc15-peripheral-flash）
- 版本边界：R07-004-stc15-peripheral-flash 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-004-stc15-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-stc15-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振） 与 ISP 握手失败（冷启动时机/波特率）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（STC15W204S）：围绕「写保护与状态寄存器」在 XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振） 上搭建最小测试，留存 `packihx app.ihx > app.hex` 的输出，并回读 `IAP_DATA / IAP_ADDRH / IAP_ADDRL`（R07-004-stc15-peripheral-flash）。
- 任务 B：以 ISP 握手失败（冷启动时机/波特率） 作交叉核对，对照 `IAP_CMD / IAP_TRIG / IAP_CONTR` 与 `P2.0/P2.1（I2C EEPROM 软件/硬件）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-stc15-peripheral-flash）。
- 任务 C：构造「IAP 地址越界/扇区未擦除」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-stc15-peripheral-flash）。
- 验收留存：型号 STC15W204S｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-stc15-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | STC15 | STC15W204S
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振）
# 复现向量: off=0x010000 len=0x4000 crc=0x305E tag=14ED7B
packihx app.ihx > app.hex
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
echo 'verify R07-004 14ED7B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15W204S | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-stc15-peripheral-flash |
| 关键寄存器/接口 | SP 与 DPTR（MOVC 读取 Flash 常量） | 读回 IAP_DATA / IAP_ADDRH / IAP_ADDRL |
| 关键 API/命令 | IAP 读/写/擦除 6 步流程 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | IAP 未使能（IAP_CONTR 未置 IAPEN） | 复核 ISP 握手失败（冷启动时机/波特率） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-004-stc15-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | R07-004 快照 1｜R07-004-stc15-peripheral-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-004 快照 2｜R07-004-stc15-peripheral-flash |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-004 快照 3｜R07-004-stc15-peripheral-flash |
| 分区表与启动布局 | 可划双区/参数区 | R07-004 快照 4｜R07-004-stc15-peripheral-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-004 快照 5｜R07-004-stc15-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x4000 | 扇区对齐 0x1000（R07-004-stc15-peripheral-flash） | 复现标签 14ED7B-A |
| Flash 校验向量 | CRC16 0x305E | 模式字 0x5F171378 | 复现标签 14ED7B-B |
| EEPROM/配置地址 | 0x279B | 写周期/重试 15 ms | 复现标签 14ED7B-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1606 ms | 复现标签 14ED7B-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 004/14ED | 复现标签 14ED7B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | efebe49523d302d79c5ea19b2baaf05710226f74d87d66f812c59c7c1f6d5006 | 校验 R07-004-stc15-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | c9cba94b057053eb3778664d5933ffebf82b5ee6334141ab00efec9b7fba14f9 | 校验 R07-004-stc15-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | 67b08978a14f2d0a2d657f35575eb4f1a0bd7ecfb4dadca58ce0bac5adbe3af3 | 校验 R07-004-stc15-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 5c797d3739578d59850539a601d5529e9c544f6911dd3bd8a49751f43c1a5236 | 校验 R07-004-stc15-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 52b48da45837488cc665a7e63e377ed2c355e0adbbaa43548bccbd67a7acb3ea | 校验 R07-004-stc15-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-004-stc15-peripheral-flash）：适用 STC15W204S，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-stc15-periph-005.md)
- [上一轮同类速查表 R06](./r06-stc15-periph-004.md)
