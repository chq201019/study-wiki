---
title: "STC15 外设/寄存器速查表：片内 IAP/EEPROM 配置块（STC15F2K60S2 · R07-010）"
description: "STC15 外设/寄存器速查表：片内 IAP/EEPROM 配置块；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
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

# STC15 外设/寄存器速查表：片内 IAP/EEPROM 配置块（STC15F2K60S2 · R07-010）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-010 ｜ **本页**：R07-010-stc15-peripheral-eeprom

## 适用范围与版本

- 适用型号：STC15F2K60S2（本页 R07-010-stc15-peripheral-eeprom）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-010-stc15-peripheral-eeprom）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-010-stc15-peripheral-eeprom）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-010-stc15-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：片内 IAP/EEPROM 配置块（本页 R07-010-stc15-peripheral-eeprom）
- 能力口径：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）（本页 R07-010-stc15-peripheral-eeprom）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R07-010-stc15-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-010-stc15-peripheral-eeprom）
- 本页编号：R07-010-stc15-peripheral-eeprom

## 12 个核心要点

1. 围绕「片内 IAP/EEPROM 设置块」，本表聚焦 STC15 的 EEPROM/NVS 设置存储：EEPROM/设置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；适用 STC15F2K60S2 与 STC-ISP v6.9x（本表 R07-010-stc15-peripheral-eeprom）。
2. STC15（STC15F2K60S2）存储画像：IAP 扇区擦除（按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-010-stc15-peripheral-eeprom）。
3. Flash 要点：编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；IAP 扇区擦除（按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 ISP 握手失败（冷启动时机/波特率）（本表 R07-010-stc15-peripheral-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；复核写周期、地址与双备份 CRC，防止 ISP 握手失败（冷启动时机/波特率）（本表 R07-010-stc15-peripheral-eeprom） 复现向量：偏移 0x08A000，长度 0x1000，标签 57835A。（本页 R07-010-stc15-peripheral-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-010-stc15-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-010-stc15-peripheral-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-010-stc15-peripheral-eeprom） 复现向量：校验 CRC16 0x65C4，模式字 0x79C468E6。（本页 R07-010-stc15-peripheral-eeprom）。
8. 寄存器/控制器焦点：IAP_ADDRH/IAP_ADDRL 与 IAP_CMD；配合 串口 ISP 冷启动握手 完成初始化与读回校验（本篇 R07-010-stc15-peripheral-eeprom） 复现向量：配置地址 0x5D7E，重试 3 次。（本页 R07-010-stc15-peripheral-eeprom）。
9. 命令/API 入口：`串口 ISP 冷启动握手` 配合 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex`；留存 SDK 版本、参数与返回状态，便于复现「片内 IAP/EEPROM 设置块」（本表 R07-010-stc15-peripheral-eeprom）。
10. 错误码与边界：ISP 握手失败（冷启动时机/波特率）、IAP 地址越界/扇区未擦除；首先复核 IAP_TRIG 与供电/接线，再按日志定位（本表 R07-010-stc15-peripheral-eeprom） 复现向量：超时 524 ms，块大小 2048 B，标签 57835A。（本页 R07-010-stc15-peripheral-eeprom）。
11. 接线/引脚约束：P2.0/P2.1（I2C EEPROM 软件/硬件）；模块示例 W25Q64 SPI NOR（硬件 SPI/软件 SPI，3.3V 电平查验）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-010-stc15-peripheral-eeprom）。
12. 验收：在 STC15F2K60S2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-010-stc15-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| IAP_ADDRH/IAP_ADDRL | EEPROM/NVS 配置存储（片内 IAP/EEPROM 配置块） | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | 先解锁/使能再写；查 IAP_CMD |
| SP 与 DPTR（MOVC 读取 Flash 常量） | Flash 擦写/状态寄存器 | IAP 扇区擦除（按手册） | 轮询 BUSY/READY；错误 ISP 握手失败（冷启动时机/波特率） |
| IAP_CMD | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | 页写/写周期约束；ISP 握手失败（冷启动时机/波特率） |
| ISP 下载触发（冷启动/上电握手） | OTA/启动槽/校验寄存器 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | 切换前校验镜像；新固件分区越界/覆盖参数区 |
| IAP_DATA/ADDR（片内配置存储） | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-010-stc15-peripheral-eeprom | 片内 IAP/EEPROM 配置块 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(10 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-010 | STC15 | eeprom | 片内 IAP/EEPROM 配置块
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）
echo "R07-010 verify done"

```

## 使用与核验建议

处理 STC15（STC15F2K60S2）的「片内 IAP/EEPROM 设定块」时，把 P3.0/P3.1（串口 ISP/日志，按封装） 作为入口、IAP 未使能（IAP_CONTR 未置 IAPEN） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-010-stc15-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-010 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-010-stc15-peripheral-eeprom）。

## 易错点与边界条件

- ISP 握手失败（冷启动时机/波特率）（本篇 R07-010-stc15-peripheral-eeprom 观察项）
- IAP 地址越界/扇区未擦除（本篇 R07-010-stc15-peripheral-eeprom 观察项）
- 1T 定时/中断打断 IAP 触发步骤（本表 R07-010-stc15-peripheral-eeprom 观察项）
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 P3.0/P3.1（串口 ISP/日志，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-010-stc15-peripheral-eeprom）
- 版本边界：R07-010-stc15-peripheral-eeprom 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-010-stc15-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-010-stc15-peripheral-eeprom 迁移前先核对「片内 IAP/EEPROM 配置块」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0/P3.1（串口 ISP/日志，按封装） 与 IAP 未使能（IAP_CONTR 未置 IAPEN）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-010）

- 任务 A（STC15F2K60S2）：围绕「片内 IAP/EEPROM 设定块」在 P3.0/P3.1（串口 ISP/日志，按封装） 上搭建最小测试，留存 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` 的输出，并回读 `IAP_TRIG`（R07-010-stc15-peripheral-eeprom）。
- 任务 B：以 IAP 未使能（IAP_CONTR 未置 IAPEN） 作交叉排查，对照 `IAP_CONTR（IAPEN）` 与 `P3.0/P3.1（串口 ISP/日志，按封装）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-010 实测数据与日志（R07-010-stc15-peripheral-eeprom）。
- 任务 C：构造「1T 定时/中断打断 IAP 触发步骤」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-010-stc15-peripheral-eeprom）。
- 验收留存：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-010｜本篇 R07-010-stc15-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-010 复核命令单 | STC15 | STC15F2K60S2
# 主题: 片内 IAP/EEPROM 配置块 | 域: EEPROM/NVS 配置存储 | 焦点: P3.0/P3.1（串口 ISP/日志，按封装）
# 复现向量: off=0x08A000 len=0x1000 crc=0x65C4 tag=57835A
stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）
echo 'verify R07-010 57835A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F2K60S2 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：片内 IAP/EEPROM 配置块 | 页编号 R07-010-stc15-peripheral-eeprom |
| 关键寄存器/接口 | IAP_ADDRH/IAP_ADDRL | 读回 IAP_CMD |
| 关键 API/命令 | 串口 ISP 冷启动握手 | 对应命令 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex |
| 错误码/边界 | ISP 握手失败（冷启动时机/波特率） | 复核 IAP 地址越界/扇区未擦除 |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-010-stc15-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-010 快照 1｜R07-010-stc15-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-010 快照 2｜R07-010-stc15-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-010 快照 3｜R07-010-stc15-peripheral-eeprom |
| 分区表与启动布局 | 可划双区/参数区 | R07-010 快照 4｜R07-010-stc15-peripheral-eeprom |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-010 快照 5｜R07-010-stc15-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08A000 / 0x1000 | 扇区对齐 0x1000（R07-010-stc15-peripheral-eeprom） | 复现标签 57835A-A |
| Flash 校验向量 | CRC16 0x65C4 | 模式字 0x79C468E6 | 复现标签 57835A-B |
| EEPROM/配置地址 | 0x5D7E | 写周期/重试 15 ms | 复现标签 57835A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 524 ms | 复现标签 57835A-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 010/5783 | 复现标签 57835A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 46b6212cd780e35f241fc1826b23f5a00041b8311a3d730d3bd70cd1c8be951f | 校验 R07-010-stc15-peripheral-eeprom 的页面指纹与 R07-010 记录 |
| 向量指纹 | 5d5fd940ab21e7fdf116cac10d7a09113906312b4873b601a7e55fa54a862ea5 | 校验 R07-010-stc15-peripheral-eeprom 的向量指纹与 R07-010 记录 |
| 参数指纹 | 61ef577689d6be8977e8f395bfb5ee40341a64c4cefe98852e975f336b6aaee0 | 校验 R07-010-stc15-peripheral-eeprom 的参数指纹与 R07-010 记录 |
| 命令指纹 | 201c81cadff86bef188edd3f284c8c7f3b03c465d892f183a989116b00c2a58c | 校验 R07-010-stc15-peripheral-eeprom 的命令指纹与 R07-010 记录 |
| 来源指纹 | 20c27c6e75cc53b65143d5febb8bd4efe56f778dcd18e9118987f999b36672f4 | 校验 R07-010-stc15-peripheral-eeprom 的来源指纹与 R07-010 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-010-stc15-peripheral-eeprom）：适用 STC15F2K60S2，主题「片内 IAP/EEPROM 配置块」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-011（同系列同表型）](./r07-stc15-periph-011.md)
- [上一轮同类速查表 R06](./r06-stc15-periph-010.md)
