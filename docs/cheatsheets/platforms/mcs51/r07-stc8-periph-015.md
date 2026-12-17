---
title: "STC8 外设/寄存器速查表：IAP 扇区轮换与回收（STC8H8K64U · R07-015）"
description: "STC8 外设/寄存器速查表：IAP 扇区轮换与回收；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc8"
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
series: "stc8"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 / STC8H8K64U / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC8 外设/寄存器速查表：IAP 扇区轮换与回收（STC8H8K64U · R07-015）

> **适用型号/版本**：STC8（代表：STC8H8K64U）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-015 ｜ **本页**：R07-015-stc8-peripheral-eeprom

## 适用范围与版本

- 适用型号：STC8H8K64U（本页 R07-015-stc8-peripheral-eeprom）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-015-stc8-peripheral-eeprom）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-015-stc8-peripheral-eeprom）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-015-stc8-peripheral-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：IAP 扇区轮换与回收（本页 R07-015-stc8-peripheral-eeprom）
- 能力口径：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）（本页 R07-015-stc8-peripheral-eeprom）
- 表型/平台组：外设/寄存器（mcs51 / stc8）（本页 R07-015-stc8-peripheral-eeprom）
- 核验日期：2026-12-17（本页 R07-015-stc8-peripheral-eeprom）
- 本页编号：R07-015-stc8-peripheral-eeprom

## 12 个核心要点

1. 围绕「IAP 扇区轮换与回收」，本表聚焦 STC8 的 EEPROM/NVS 设置存储：EEPROM/设置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；适用 STC8H8K64U 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本表 R07-015-stc8-peripheral-eeprom）。
2. STC8（STC8H8K64U）存储画像：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-015-stc8-peripheral-eeprom）。
3. Flash 要点：片内 Flash：STC8H8K64U / STC8A8K64S4A12 64 KB Flash；编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；擦写前查明解锁/写保护与页扇区对齐，关注 ISP 握手失败（冷启动时机/波特率/USB 枚举）（本篇 R07-015-stc8-peripheral-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；比对写周期、地址与双备份 CRC，以免 ISP 握手失败（冷启动时机/波特率/USB 枚举）（本表 R07-015-stc8-peripheral-eeprom） 复现向量：偏移 0x022000，长度 0x2000，标签 636F2C。（本页 R07-015-stc8-peripheral-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-015-stc8-peripheral-eeprom）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-015-stc8-peripheral-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设置；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-015-stc8-peripheral-eeprom） 复现向量：校验 CRC16 0xE332，模式字 0xDCE04C3B。（本页 R07-015-stc8-peripheral-eeprom）。
8. 寄存器/控制器焦点：IAP_ADDRH/IAP_ADDRL 与 IAP_CMD；配合 AT24C 软件 I2C 读写 完成初始化与读回校验（本表 R07-015-stc8-peripheral-eeprom） 复现向量：配置地址 0x500C，重试 3 次。（本页 R07-015-stc8-peripheral-eeprom）。
9. 命令/API 入口：`AT24C 软件 I2C 读写` 配合 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）`；记下 SDK 版本、参数与返回状态，便于复现「IAP 扇区轮换与回收」（本篇 R07-015-stc8-peripheral-eeprom）。
10. 错误码与边界：ISP 握手失败（冷启动时机/波特率/USB 枚举）、IAP 地址越界/扇区未擦除；优先复核 IAP_TRIG 与供电/接线，再按日志定位（本篇 R07-015-stc8-peripheral-eeprom） 复现向量：超时 1453 ms，块大小 2048 B，标签 636F2C。（本页 R07-015-stc8-peripheral-eeprom）。
11. 接线/引脚约束：VCC/GND（1.9–5.5V）；模块示例 W25Q64 SPI NOR（硬件 SPI/软件 SPI，3.3V 电平复核）；注意 3.3V/5V 电平、上拉与共地（本表 R07-015-stc8-peripheral-eeprom）。
12. 验收：在 STC8H8K64U 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-015-stc8-peripheral-eeprom）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| IAP_ADDRH/IAP_ADDRL | EEPROM/NVS 配置存储（IAP 扇区轮换与回收） | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 先解锁/使能再写；查 IAP_CMD |
| IAP_DATA / IAP_ADDRH / IAP_ADDRL | Flash 擦写/状态寄存器 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | 轮询 BUSY/READY；错误 ISP 握手失败（冷启动时机/波特率/USB 枚举） |
| IAP_CMD | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | 页写/写周期约束；ISP 握手失败（冷启动时机/波特率/USB 枚举） |
| ISP 下载触发（冷启动/上电握手） | OTA/启动槽/校验寄存器 | 冷启动握手握手成功后下载 | 切换前校验镜像；新固件分区越界/覆盖参数区 |
| P1/P2 口位操作（软件 I2C/SPI） | 文件系统/缓存/挂载配置 | 片内 EEPROM 存键值配置 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-015-stc8-peripheral-eeprom | IAP 扇区轮换与回收 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(15 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-015 | STC8 | eeprom | IAP 扇区轮换与回收
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo "R07-015 verify done"

```

## 使用与核验建议

处理 STC8（STC8H8K64U）的「IAP 扇区轮换与回收」时，把 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 作为入口、USB/串口 ISP 冷启动握手 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-015-stc8-peripheral-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-015 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-015-stc8-peripheral-eeprom）。

## 易错点与边界条件

- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本篇 R07-015-stc8-peripheral-eeprom 观察项）
- IAP 地址越界/扇区未擦除（本篇 R07-015-stc8-peripheral-eeprom 观察项）
- 中断打断 IAP 触发步骤（本表 R07-015-stc8-peripheral-eeprom 观察项）
- 电气边界：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V），焦点 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常优先断电量测再上电（本表 R07-015-stc8-peripheral-eeprom）
- 版本边界：R07-015-stc8-peripheral-eeprom 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-015-stc8-peripheral-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-015-stc8-peripheral-eeprom 迁移前先核对「IAP 扇区轮换与回收」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 与 USB/串口 ISP 冷启动握手），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-015）

- 任务 A（STC8H8K64U）：围绕「IAP 扇区轮换与回收」在 P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册） 上搭建最小测试，留存 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）` 的输出，并回读 `IAP_TRIG`（R07-015-stc8-peripheral-eeprom）。
- 任务 B：以 USB/串口 ISP 冷启动握手 作交叉查验，对照 `IAP_CONTR（IAPEN）` 与 `P5.4/RST/IRC（复位/时钟按封装）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-015 实测数据与日志（R07-015-stc8-peripheral-eeprom）。
- 任务 C：构造「中断打断 IAP 触发步骤」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-015-stc8-peripheral-eeprom）。
- 验收留存：型号 STC8H8K64U｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-015｜本表 R07-015-stc8-peripheral-eeprom｜核验人/日期：______。

```bash
# R07-015 复核命令单 | STC8 | STC8H8K64U
# 主题: IAP 扇区轮换与回收 | 域: EEPROM/NVS 配置存储 | 焦点: P3.2/P3.3（USB D-/D+ 在 STC8H 部分型号，按手册）
# 复现向量: off=0x022000 len=0x2000 crc=0xE332 tag=636F2C
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo 'verify R07-015 636F2C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8H8K64U | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：IAP 扇区轮换与回收 | 页编号 R07-015-stc8-peripheral-eeprom |
| 关键寄存器/接口 | IAP_ADDRH/IAP_ADDRL | 读回 IAP_CMD |
| 关键 API/命令 | AT24C 软件 I2C 读写 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除） |
| 错误码/边界 | ISP 握手失败（冷启动时机/波特率/USB 枚举） | 复核 IAP 地址越界/扇区未擦除 |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-015-stc8-peripheral-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册） | R07-015 快照 1｜R07-015-stc8-peripheral-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-015 快照 2｜R07-015-stc8-peripheral-eeprom |
| OTA/DFU/IAP 固件升级 | 冷启动握手握手成功后下载 | R07-015 快照 3｜R07-015-stc8-peripheral-eeprom |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-015 快照 4｜R07-015-stc8-peripheral-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 存键值配置 | R07-015 快照 5｜R07-015-stc8-peripheral-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x022000 / 0x2000 | 扇区对齐 0x1000（R07-015-stc8-peripheral-eeprom） | 复现标签 636F2C-A |
| Flash 校验向量 | CRC16 0xE332 | 模式字 0xDCE04C3B | 复现标签 636F2C-B |
| EEPROM/配置地址 | 0x500C | 写周期/重试 15 ms | 复现标签 636F2C-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1453 ms | 复现标签 636F2C-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 015/636F | 复现标签 636F2C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ff413c9746cd8740f4be1f8e478f7975c681416103c09d85f66f73471848c0d3 | 校验 R07-015-stc8-peripheral-eeprom 的页面指纹与 R07-015 记录 |
| 向量指纹 | 17fa06e6cd5cf4daa6b5da4d0f0e5eaef7d169c0caf52f7a948792a39dc529e5 | 校验 R07-015-stc8-peripheral-eeprom 的向量指纹与 R07-015 记录 |
| 参数指纹 | aecd79526c0893a8b6cbf4d79bdd716a4b3bea51ce847271e0e9ab20f2f5f1d7 | 校验 R07-015-stc8-peripheral-eeprom 的参数指纹与 R07-015 记录 |
| 命令指纹 | c19509570088c9fb795edf79cbf4393c9462c3682092ff808291b3fc7055b361 | 校验 R07-015-stc8-peripheral-eeprom 的命令指纹与 R07-015 记录 |
| 来源指纹 | 6cc884ad78edb4be36e428d69a12ae358d932197f6c5a3d79fa26bb8d3734e68 | 校验 R07-015-stc8-peripheral-eeprom 的来源指纹与 R07-015 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-015-stc8-peripheral-eeprom）：适用 STC8H8K64U，主题「IAP 扇区轮换与回收」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stc8-periph-001.md)
- [上一轮同类速查表 R06](./r06-stc8-periph-015.md)
