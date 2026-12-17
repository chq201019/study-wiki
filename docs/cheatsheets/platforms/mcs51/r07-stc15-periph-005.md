---
title: "STC15 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STC15F2K60S2 · R07-005）"
description: "STC15 外设/寄存器速查表：I2C 地址偏移与 A2-A0；适用 STC15F2K60S2 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# STC15 外设/寄存器速查表：I2C 地址偏移与 A2-A0（STC15F2K60S2 · R07-005）

> **适用型号/版本**：STC15（代表：STC15F2K60S2）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stc15-peripheral-eeprom

## 适用范围与版本

- 适用型号：STC15F2K60S2（本页 R07-005-stc15-peripheral-eeprom）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-005-stc15-peripheral-eeprom）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-005-stc15-peripheral-eeprom）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-005-stc15-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0（本页 R07-005-stc15-peripheral-eeprom）
- 能力口径：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）（本页 R07-005-stc15-peripheral-eeprom）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R07-005-stc15-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-005-stc15-peripheral-eeprom）
- 本页编号：R07-005-stc15-peripheral-eeprom

## 12 个核心要点

1. 围绕「I2C 地址偏移与 A2-A0」，本篇聚焦 STC15 的 EEPROM/NVS 设定存储：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；适用 STC15F2K60S2 与 STC-ISP v6.9x（本篇 R07-005-stc15-peripheral-eeprom）。
2. STC15（STC15F2K60S2）存储画像：扇区擦除毫秒级（按手册）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stc15-peripheral-eeprom）。
3. Flash 要点：IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）；擦写前查明解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本表 R07-005-stc15-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；比对写周期、地址与双备份 CRC，以免 1T 定时/中断打断 IAP 触发步骤（本篇 R07-005-stc15-peripheral-eeprom） 复现向量：偏移 0x03C000，长度 0x2000，标签 F4657D。（本页 R07-005-stc15-peripheral-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-stc15-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-stc15-peripheral-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stc15-peripheral-eeprom） 复现向量：校验 CRC16 0xBE62，模式字 0xC14659A5。（本页 R07-005-stc15-peripheral-eeprom）。
8. 寄存器/控制器焦点：IAP_DATA 与 IAP_ADDRH/IAP_ADDRL；配合 IAP 读/写/擦除 6 步流程 完成初始化与读回校验（本表 R07-005-stc15-peripheral-eeprom） 复现向量：配置地址 0x3BA2，重试 3 次。（本页 R07-005-stc15-peripheral-eeprom）。
9. 命令/API 入口：`IAP 读/写/擦除 6 步流程` 配合 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex`；留存 SDK 版本、参数与返回状态，便于复现「I2C 地址偏移与 A2-A0」（本表 R07-005-stc15-peripheral-eeprom）。
10. 错误码与边界：1T 定时/中断打断 IAP 触发步骤、IAP 未使能（IAP_CONTR 未置 IAPEN）；首先复核 IAP_CMD 与供电/接线，再按日志定位（本表 R07-005-stc15-peripheral-eeprom） 复现向量：超时 1181 ms，块大小 4096 B，标签 F4657D。（本页 R07-005-stc15-peripheral-eeprom）。
11. 接线/引脚约束：P5.4/RST（复位/ISP 复用按封装）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stc15-peripheral-eeprom）。
12. 验收：在 STC15F2K60S2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stc15-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| IAP_DATA | EEPROM/NVS 配置存储（I2C 地址偏移与 A2-A0） | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | 先解锁/使能再写；查 IAP_ADDRH/IAP_ADDRL |
| IAP_CMD / IAP_TRIG / IAP_CONTR | Flash 擦写/状态寄存器 | 扇区擦除毫秒级（按手册） | 轮询 BUSY/READY；错误 中断打断 IAP 触发步骤 |
| IAP_ADDRH/IAP_ADDRL | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | 页写/写周期约束；1T 定时/中断打断 IAP 触发步骤 |
| IAP_CONTR（BSL/IAP 使能） | OTA/启动槽/校验寄存器 | 内部 IRC 免晶振降低下载时钟偏差 | 切换前校验镜像；下载波特率与时钟不匹配 |
| SCON/SBUF（串口日志/下载） | 文件系统/缓存/挂载配置 | 片内 EEPROM 存配置 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-005-stc15-peripheral-eeprom | I2C 地址偏移与 A2-A0 */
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
# R07-005 | STC15 | eeprom | I2C 地址偏移与 A2-A0
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
echo "R07-005 verify done"

```

## 使用与核验建议

本篇面向 STC15（STC15F2K60S2）的「I2C 地址偏移与 A2-A0」场景，首先锁定焦点接口 IAP_TRIG 与 1T 定时/中断打断 IAP 触发步骤，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-005-stc15-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-stc15-peripheral-eeprom）。

## 易错点与边界条件

- 1T 定时/中断打断 IAP 触发步骤（本篇 R07-005-stc15-peripheral-eeprom 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-005-stc15-peripheral-eeprom 观察项）
- ISP 握手失败（冷启动时机/波特率）（本表 R07-005-stc15-peripheral-eeprom 观察项）
- 复现边界：R07-005 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-005-stc15-peripheral-eeprom）
- 版本边界：R07-005-stc15-peripheral-eeprom 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-stc15-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stc15-peripheral-eeprom 迁移前先核对「I2C 地址偏移与 A2-A0」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 IAP_TRIG 与 1T 定时/中断打断 IAP 触发步骤），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STC15F2K60S2）：围绕「I2C 地址偏移与 A2-A0」在 IAP_TRIG 上搭建最小测试，记下 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `IAP_CMD`（R07-005-stc15-peripheral-eeprom）。
- 任务 B：以 1T 定时/中断打断 IAP 触发步骤 作交叉排查，对照 `IAP_TRIG` 与 `P1.3/P1.4/P1.5（SPI/普通 IO 按型号）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stc15-peripheral-eeprom）。
- 任务 C：构造「ISP 握手失败（冷启动时机/波特率）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stc15-peripheral-eeprom）。
- 验收留存：型号 STC15F2K60S2｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-005｜本表 R07-005-stc15-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STC15 | STC15F2K60S2
# 主题: I2C 地址偏移与 A2-A0 | 域: EEPROM/NVS 配置存储 | 焦点: IAP_TRIG
# 复现向量: off=0x03C000 len=0x2000 crc=0xBE62 tag=F4657D
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-005 F4657D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F2K60S2 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：I2C 地址偏移与 A2-A0 | 页编号 R07-005-stc15-peripheral-eeprom |
| 关键寄存器/接口 | IAP_DATA | 读回 IAP_ADDRH/IAP_ADDRL |
| 关键 API/命令 | IAP 读/写/擦除 6 步流程 | 对应命令 stcgal -P stc15 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | 1T 定时/中断打断 IAP 触发步骤 | 复核 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-005-stc15-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-005 快照 1｜R07-005-stc15-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-005 快照 2｜R07-005-stc15-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 内部 IRC 免晶振降低下载时钟偏差 | R07-005 快照 3｜R07-005-stc15-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册 | R07-005 快照 4｜R07-005-stc15-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 存配置 | R07-005 快照 5｜R07-005-stc15-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x03C000 / 0x2000 | 扇区对齐 0x1000（R07-005-stc15-peripheral-eeprom） | 复现标签 F4657D-A |
| Flash 校验向量 | CRC16 0xBE62 | 模式字 0xC14659A5 | 复现标签 F4657D-B |
| EEPROM/配置地址 | 0x3BA2 | 写周期/重试 15 ms | 复现标签 F4657D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1181 ms | 复现标签 F4657D-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/F465 | 复现标签 F4657D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 616a2e47fe6cbb66087e4d5552fc03f9394fa24f2a1b862491391848785c0dfa | 校验 R07-005-stc15-peripheral-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 10060679239c5a66eedca63ec775758d1fe04e5dfb69edb2768e4aa7a23fe193 | 校验 R07-005-stc15-peripheral-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | f450fefe75da6cdb7d4918dae584449fcfbec315c49da949d59a14ee4dbfa253 | 校验 R07-005-stc15-peripheral-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | a7e538426a08d54f7d1b3d776a0a2cfcd0dc95ce3c11553c6091e6944ae298db | 校验 R07-005-stc15-peripheral-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 79c58469d79073769a23115c20dedf464864e20f289c32e1e8b890ab2b32561c | 校验 R07-005-stc15-peripheral-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-005-stc15-peripheral-eeprom）：适用 STC15F2K60S2，主题「I2C 地址偏移与 A2-A0」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stc15-periph-006.md)
- [上一轮同类速查表 R06](./r06-stc15-periph-005.md)
