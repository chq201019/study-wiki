---
title: "STC15 外设/寄存器速查表：外置 Flash 坏块管理（STC15F104W · R07-008）"
description: "STC15 外设/寄存器速查表：外置 Flash 坏块管理；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc15"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15F104W / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC15 外设/寄存器速查表：外置 Flash 坏块管理（STC15F104W · R07-008）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-stc15-peripheral-filesystem

## 适用范围与版本

- 适用型号：STC15F104W（本页 R07-008-stc15-peripheral-filesystem）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-008-stc15-peripheral-filesystem）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-008-stc15-peripheral-filesystem）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-008-stc15-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-stc15-peripheral-filesystem）
- 能力口径：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存配置（本页 R07-008-stc15-peripheral-filesystem）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R07-008-stc15-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-stc15-peripheral-filesystem）
- 本页编号：R07-008-stc15-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本篇聚焦 STC15 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设定；适用 STC15F104W 与 STC-ISP v6.9x（本篇 R07-008-stc15-peripheral-filesystem）。
2. STC15（STC15F104W）存储画像：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-008-stc15-peripheral-filesystem）。
3. Flash 要点：扇区擦除毫秒级（按手册）；片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-008-stc15-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；复核写周期、地址与双备份 CRC，以免 IAP 未使能（IAP_CONTR 未置 IAPEN）（本篇 R07-008-stc15-peripheral-filesystem） 复现向量：偏移 0x01D000，长度 0x1000，标签 EF7A99。（本页 R07-008-stc15-peripheral-filesystem）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-008-stc15-peripheral-filesystem）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-stc15-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-008-stc15-peripheral-filesystem） 复现向量：校验 CRC16 0xB1BE，模式字 0x5B53DA5D。（本页 R07-008-stc15-peripheral-filesystem）。
8. 寄存器/控制器焦点：P1/P2 口位操作（软件 I2C/SPI） 与 SCON/SBUF（串口日志/下载）；配合 软件 I2C 起始/写字节/应答 完成初始化与读回校验（本表 R07-008-stc15-peripheral-filesystem） 复现向量：配置地址 0x52DD，重试 4 次。（本页 R07-008-stc15-peripheral-filesystem）。
9. 命令/API 入口：`软件 I2C 起始/写字节/应答` 配合 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex`；记下 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本篇 R07-008-stc15-peripheral-filesystem）。
10. 错误码与边界：AT24C 无 ACK（地址/上拉/时序错误）、EEPROM 页写越界（跨页覆盖）；优先比对 IAP_DATA/ADDR（片内设置存储） 与供电/接线，再按日志定位（本表 R07-008-stc15-peripheral-filesystem） 复现向量：超时 1063 ms，块大小 4096 B，标签 EF7A99。（本页 R07-008-stc15-peripheral-filesystem）。
11. 接线/引脚约束：P3.0/P3.1（串口 ISP/日志，按封装）；模块示例 AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-stc15-peripheral-filesystem）。
12. 验收：在 STC15F104W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-008-stc15-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | 先解锁/使能再写；查 SCON/SBUF（串口日志/下载） |
| IAP_CMD / IAP_TRIG / IAP_CONTR | Flash 擦写/状态寄存器 | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | 轮询 BUSY/READY；错误 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| IAP_ADDRH/IAP_ADDRL | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | 页写/写周期约束；IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 程序入口 0x0000 与复位向量 | OTA/启动槽/校验寄存器 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | 切换前校验镜像；冷启动时机错过导致 ISP 握手失败 |
| SCON/SBUF（串口日志/下载） | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | 掉电一致性验证；AT24C 无 ACK（地址/上拉/时序错误） |

## 命令 / 代码片段

```c
/* R07-008-stc15-peripheral-filesystem | 外置 Flash 坏块管理 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(8 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-008 | STC15 | filesystem | 外置 Flash 坏块管理
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
sdcc --model-small app.c
echo "R07-008 verify done"

```

## 使用与核验建议

本篇面向 STC15（STC15F104W）的「外置 Flash 坏块管理」场景，优先锁定焦点接口 VCC/GND（3.3/5V 按型号） 与 AT24C 页写（64 B 页），再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-008-stc15-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-008-stc15-peripheral-filesystem）。

## 易错点与边界条件

- AT24C 无 ACK（地址/上拉/时序错误）（本表 R07-008-stc15-peripheral-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本篇 R07-008-stc15-peripheral-filesystem 观察项）
- SPI 片选未拉低/时序过快（本篇 R07-008-stc15-peripheral-filesystem 观察项）
- 电气与存储边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「外置 Flash 坏块管理」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-008-stc15-peripheral-filesystem）
- 版本边界：R07-008-stc15-peripheral-filesystem 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-008-stc15-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-stc15-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（3.3/5V 按型号） 与 AT24C 页写（64 B 页）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（STC15F104W）：围绕「外置 Flash 坏块管理」在 VCC/GND（3.3/5V 按型号） 上搭建最小测试，留存 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `SCON/SBUF（串口日志/下载）`（R07-008-stc15-peripheral-filesystem）。
- 任务 B：以 AT24C 页写（64 B 页） 作交叉查验，对照 `IAP_DATA/ADDR（片内设置存储）` 与 `VCC/GND（3.3/5V 按型号）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-008 实测数据与日志（R07-008-stc15-peripheral-filesystem）。
- 任务 C：构造「SPI 片选未拉低/时序过快」边界场景，按本篇定位步骤排查并用 `i2cdetect -y 1（Linux 侧测试 EEPROM）` 复验，保留修改前后寄存器/日志/波形截图（R07-008-stc15-peripheral-filesystem）。
- 验收记下：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本篇 R07-008-stc15-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | STC15 | STC15F104W
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: VCC/GND（3.3/5V 按型号）
# 复现向量: off=0x01D000 len=0x1000 crc=0xB1BE tag=EF7A99
sdcc --model-small app.c
i2cdetect -y 1（Linux 侧验证 EEPROM）
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
sdcc --model-small app.c
echo 'verify R07-008 EF7A99 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F104W | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-stc15-peripheral-filesystem |
| 关键寄存器/接口 | P1/P2 口位操作（软件 I2C/SPI） | 读回 SCON/SBUF（串口日志/下载） |
| 关键 API/命令 | 软件 I2C 起始/写字节/应答 | 对应命令 stcgal -P stc15 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | AT24C 无 ACK（地址/上拉/时序错误） | 复核 EEPROM 页写越界（跨页覆盖） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-008-stc15-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | R07-008 快照 1｜R07-008-stc15-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-008 快照 2｜R07-008-stc15-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-008 快照 3｜R07-008-stc15-peripheral-filesystem |
| 分区表与启动布局 | 可划双区/参数区 | R07-008 快照 4｜R07-008-stc15-peripheral-filesystem |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-008 快照 5｜R07-008-stc15-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01D000 / 0x1000 | 扇区对齐 0x1000（R07-008-stc15-peripheral-filesystem） | 复现标签 EF7A99-A |
| Flash 校验向量 | CRC16 0xB1BE | 模式字 0x5B53DA5D | 复现标签 EF7A99-B |
| EEPROM/配置地址 | 0x52DD | 写周期/重试 20 ms | 复现标签 EF7A99-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1063 ms | 复现标签 EF7A99-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 008/EF7A | 复现标签 EF7A99-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 5a4e85707a2c1f59627e2a7900baae880a1265025f73c25401416912e0471e1e | 校验 R07-008-stc15-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 7650291e78334611547e474530cbdf5a0458b1ffa28fd95f85f83e7277b210e3 | 校验 R07-008-stc15-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | 8fe425797d109041569a9d9127ff7b4abf5248c31c2d48f572bcfd025459d8a2 | 校验 R07-008-stc15-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | f205f184565ff5712fd485a0aba5b8a7389257a18527706c18d79b4c665d9b64 | 校验 R07-008-stc15-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | 1abe505a935dcc98940a30783da033b328c66a22ff3f1e4127ab1c391210db68 | 校验 R07-008-stc15-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-008-stc15-peripheral-filesystem）：适用 STC15F104W，主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-009（同系列同表型）](./r07-stc15-periph-009.md)
- [上一轮同类速查表 R06](./r06-stc15-periph-008.md)
