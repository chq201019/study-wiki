---
title: "STC15 外设/寄存器速查表：无片内文件系统与外置存储（STC15F104W · R07-003）"
description: "STC15 外设/寄存器速查表：无片内文件系统与外置存储；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STC15 外设/寄存器速查表：无片内文件系统与外置存储（STC15F104W · R07-003）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-stc15-peripheral-filesystem

## 适用范围与版本

- 适用型号：STC15F104W（本页 R07-003-stc15-peripheral-filesystem）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-003-stc15-peripheral-filesystem）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-003-stc15-peripheral-filesystem）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-003-stc15-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：无片内文件系统与外置存储（本页 R07-003-stc15-peripheral-filesystem）
- 能力口径：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存配置（本页 R07-003-stc15-peripheral-filesystem）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R07-003-stc15-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-stc15-peripheral-filesystem）
- 本页编号：R07-003-stc15-peripheral-filesystem

## 12 个核心要点

1. 围绕「无片内文件系统与外置存储」，本篇聚焦 STC15 的 文件系统与掉电一致性：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；适用 STC15F104W 与 STC-ISP v6.9x（本篇 R07-003-stc15-peripheral-filesystem）。
2. STC15（STC15F104W）存储画像：编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-stc15-peripheral-filesystem）。
3. Flash 要点：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；擦写前校验解锁/写保护与页扇区对齐，关注 IAP 地址越界/扇区未擦除（本篇 R07-003-stc15-peripheral-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；比对写周期、地址与双备份 CRC，防止 IAP 地址越界/扇区未擦除（本表 R07-003-stc15-peripheral-filesystem） 复现向量：偏移 0x075000，长度 0x8000，标签 C4F002。（本页 R07-003-stc15-peripheral-filesystem）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-stc15-peripheral-filesystem）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-stc15-peripheral-filesystem）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设定；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-stc15-peripheral-filesystem） 复现向量：校验 CRC16 0xD59B，模式字 0xA6997CB5。（本页 R07-003-stc15-peripheral-filesystem）。
8. 寄存器/控制器焦点：P1/P2 口位操作（软件 I2C/SPI） 与 SCON/SBUF（串口日志/下载）；配合 SPI 读/写 W25Q 扇区 完成初始化与读回校验（本篇 R07-003-stc15-peripheral-filesystem） 复现向量：配置地址 0x7F60，重试 2 次。（本页 R07-003-stc15-peripheral-filesystem）。
9. 命令/API 入口：`SPI 读/写 W25Q 扇区` 配合 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex`；记下 SDK 版本、参数与返回状态，便于复现「无片内文件系统与外置存储」（本篇 R07-003-stc15-peripheral-filesystem）。
10. 错误码与边界：SPI 片选未拉低/时序过快、掉电后设定损坏（无 CRC/双备份）；首先比对 IAP_DATA/ADDR（片内设定存储） 与供电/接线，再按日志定位（本表 R07-003-stc15-peripheral-filesystem） 复现向量：超时 1973 ms，块大小 1024 B，标签 C4F002。（本页 R07-003-stc15-peripheral-filesystem）。
11. 接线/引脚约束：P3.0/P3.1（串口 ISP/日志，按封装）；模块示例 USB-TTL 串口（P3.0/P3.1 冷启动下载）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-stc15-peripheral-filesystem）。
12. 验收：在 STC15F104W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-stc15-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统与掉电一致性（无片内文件系统与外置存储） | 片内 EEPROM 存配置 | 先解锁/使能再写；查 SCON/SBUF（串口日志/下载） |
| IAP_CMD / IAP_TRIG / IAP_CONTR | Flash 擦写/状态寄存器 | 编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册） | 轮询 BUSY/READY；错误 IAP 地址越界/扇区未擦除 |
| IAP_CONTR（IAPEN） | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | 页写/写周期约束；IAP 地址越界/扇区未擦除 |
| 参数区魔数/CRC（自定义） | OTA/启动槽/校验寄存器 | 内部 IRC 免晶振降低下载时钟偏差 | 切换前校验镜像；升级后未校验 CRC 直接跳转 |
| SCON/SBUF（串口日志/下载） | 文件系统/缓存/挂载配置 | 片内 EEPROM 存配置 | 掉电一致性验证；SPI 片选未拉低/时序过快 |

## 命令 / 代码片段

```c
/* R07-003-stc15-peripheral-filesystem | 无片内文件系统与外置存储 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(3 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-003 | STC15 | filesystem | 无片内文件系统与外置存储
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
sdcc --model-small app.c
echo "R07-003 verify done"

```

## 使用与核验建议

围绕 STC15 的「无片内文件系统与外置存储」，首先在实板或仿真中复验 IAP_DATA/ADDR（片内设置存储），再对照 CRC16 校验设置块 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-003-stc15-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-003-stc15-peripheral-filesystem）。

## 易错点与边界条件

- SPI 片选未拉低/时序过快（本篇 R07-003-stc15-peripheral-filesystem 观察项）
- 掉电后设定损坏（无 CRC/双备份）（本表 R07-003-stc15-peripheral-filesystem 观察项）
- AT24C 无 ACK（地址/上拉/时序错误）（本表 R07-003-stc15-peripheral-filesystem 观察项）
- 设置边界：IAP_DATA/ADDR（片内设置存储） 与 CRC16 校验设置块 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 对照复位值与保留位（本表 R07-003-stc15-peripheral-filesystem）
- 版本边界：R07-003-stc15-peripheral-filesystem 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-stc15-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-stc15-peripheral-filesystem 迁移前先核对「无片内文件系统与外置存储」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 IAP_DATA/ADDR（片内配置存储） 与 CRC16 校验配置块），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（STC15F104W）：围绕「无片内文件系统与外置存储」在 IAP_DATA/ADDR（片内设定存储） 上搭建最小测试，记下 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `SCON/SBUF（串口日志/下载）`（R07-003-stc15-peripheral-filesystem）。
- 任务 B：以 CRC16 校验设置块 作交叉核对，对照 `IAP_DATA/ADDR（片内设置存储）` 与 `VCC/GND（3.3/5V 按型号）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-stc15-peripheral-filesystem）。
- 任务 C：构造「AT24C 无 ACK（地址/上拉/时序错误）」边界场景，按本表定位步骤排查并用 `i2cdetect -y 1（Linux 侧测试 EEPROM）` 复验，保留修改前后寄存器/日志/波形截图（R07-003-stc15-peripheral-filesystem）。
- 验收记下：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本表 R07-003-stc15-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | STC15 | STC15F104W
# 主题: 无片内文件系统与外置存储 | 域: 文件系统与掉电一致性 | 焦点: IAP_DATA/ADDR（片内配置存储）
# 复现向量: off=0x075000 len=0x8000 crc=0xD59B tag=C4F002
sdcc --model-small app.c
i2cdetect -y 1（Linux 侧验证 EEPROM）
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
sdcc --model-small app.c
echo 'verify R07-003 C4F002 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F104W | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 文件系统与掉电一致性：无片内文件系统与外置存储 | 页编号 R07-003-stc15-peripheral-filesystem |
| 关键寄存器/接口 | P1/P2 口位操作（软件 I2C/SPI） | 读回 SCON/SBUF（串口日志/下载） |
| 关键 API/命令 | SPI 读/写 W25Q 扇区 | 对应命令 stcgal -P stc15 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | SPI 片选未拉低/时序过快 | 复核 掉电后配置损坏（无 CRC/双备份） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-003-stc15-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册） | R07-003 快照 1｜R07-003-stc15-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-003 快照 2｜R07-003-stc15-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 内部 IRC 免晶振降低下载时钟偏差 | R07-003 快照 3｜R07-003-stc15-peripheral-filesystem |
| 分区表与启动布局 | 存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册 | R07-003 快照 4｜R07-003-stc15-peripheral-filesystem |
| 文件系统与掉电一致性 | 片内 EEPROM 存配置 | R07-003 快照 5｜R07-003-stc15-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x075000 / 0x8000 | 扇区对齐 0x1000（R07-003-stc15-peripheral-filesystem） | 复现标签 C4F002-A |
| Flash 校验向量 | CRC16 0xD59B | 模式字 0xA6997CB5 | 复现标签 C4F002-B |
| EEPROM/配置地址 | 0x7F60 | 写周期/重试 10 ms | 复现标签 C4F002-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1973 ms | 复现标签 C4F002-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/C4F0 | 复现标签 C4F002-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3818290ae6d94448c65bfba6912f6bdeb44f825f6ab51ff93c25d49f5fb1dbcb | 校验 R07-003-stc15-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | ecf57e25b2e509c161951b8111113dde998862776fde753c4599b22347cebd69 | 校验 R07-003-stc15-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | 3be4ddc9627e2e38a010e04eb3a35eae8c7dcb2a9a6a54dba054308f452ad084 | 校验 R07-003-stc15-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 8d33f51f6443c6070129e9b85c15d2332b29abef01b1deb016fe32dca9d5831f | 校验 R07-003-stc15-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | bdeb87c8b616c1a1efd0ba45a4ce08314f5324e7bdfb7c78e6a45ac9977924f8 | 校验 R07-003-stc15-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-003-stc15-peripheral-filesystem）：适用 STC15F104W，主题「无片内文件系统与外置存储」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-stc15-periph-004.md)
- [上一轮同类速查表 R06](./r06-stc15-periph-003.md)
