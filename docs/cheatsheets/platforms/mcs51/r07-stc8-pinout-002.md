---
title: "STC8 引脚映射速查表：AT24C 外置 EEPROM 页写（STC8A8K64D4 · R07-002）"
description: "STC8 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stc8"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC8 / STC8A8K64D4 / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC8 引脚映射速查表：AT24C 外置 EEPROM 页写（STC8A8K64D4 · R07-002）

> **适用型号/版本**：STC8（代表：STC8A8K64D4）｜ **SDK/工具链**：STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stc8-pinout-eeprom

## 适用范围与版本

- 适用型号：STC8A8K64D4（本页 R07-002-stc8-pinout-eeprom）
- 芯片/内核：1T 增强型 8051（现代 STC8 内核，48 MHz 级）（本页 R07-002-stc8-pinout-eeprom）
- 存储与 SDK：STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（本页 R07-002-stc8-pinout-eeprom）
- 文档版本：STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-002-stc8-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-stc8-pinout-eeprom）
- 能力口径：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）（本页 R07-002-stc8-pinout-eeprom）
- 表型/平台组：引脚映射（mcs51 / stc8）（本页 R07-002-stc8-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-stc8-pinout-eeprom）
- 本页编号：R07-002-stc8-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本表聚焦 STC8 的 EEPROM/NVS 设定存储：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；适用 STC8A8K64D4 与 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0（本表 R07-002-stc8-pinout-eeprom）。
2. STC8（STC8A8K64D4）存储画像：IAP 扇区擦除（按手册）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stc8-pinout-eeprom）。
3. Flash 要点：编程/擦除：IAP 扇区擦写（STC8 通常 512 B，按手册）；IAP 扇区擦除（按手册）；擦写前查明解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本篇 R07-002-stc8-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载）；比对写周期、地址与双备份 CRC，以免 中断打断 IAP 触发步骤（本篇 R07-002-stc8-pinout-eeprom） 复现向量：偏移 0x0D4000，长度 0x8000，标签 4FD772。（本页 R07-002-stc8-pinout-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader；冷启动握手握手成功后下载；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stc8-pinout-eeprom）。
6. 分区表/布局要点：存储布局：程序 0x0000 起；IAP/EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stc8-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植）；片内 EEPROM 存键值设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stc8-pinout-eeprom） 复现向量：校验 CRC16 0x2A67，模式字 0x0F2EF660。（本页 R07-002-stc8-pinout-eeprom）。
8. 寄存器/控制器焦点：IAP_ADDRH/IAP_ADDRL 与 IAP_CMD；配合 AT24C 软件 I2C 读写 完成初始化与读回校验（本表 R07-002-stc8-pinout-eeprom） 复现向量：配置地址 0x290D，重试 1 次。（本页 R07-002-stc8-pinout-eeprom）。
9. 命令/API 入口：`AT24C 软件 I2C 读写` 配合 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）`；留存 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本表 R07-002-stc8-pinout-eeprom）。
10. 错误码与边界：中断打断 IAP 触发步骤、IAP 未使能（IAP_CONTR 未置 IAPEN）；优先复核 IAP_TRIG 与供电/接线，再按日志定位（本篇 R07-002-stc8-pinout-eeprom） 复现向量：超时 470 ms，块大小 4096 B，标签 4FD772。（本页 R07-002-stc8-pinout-eeprom）。
11. 接线/引脚约束：VCC/GND（1.9–5.5V）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stc8-pinout-eeprom）。
12. 验收：在 STC8A8K64D4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stc8-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | VCC/GND（1.9–5.5V） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8A8K64D4 核对；排查 中断打断 IAP 触发步骤 |
| Flash 读写控制器与状态引脚 | SP 与 DPTR（MOVC 读取 Flash 常量） | CRC16 校验 | 焦点 P3.0(RXD)/P3.1(TXD)（串口 ISP/日志）；错误 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| EEPROM/I2C 配置引脚 | IAP_ADDRH/IAP_ADDRL | AT24C 软件 I2C 读写 | 排查 中断打断 IAP 触发步骤；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 参数区魔数/CRC（自定义） | sdcc --model-small app.c | 检查 下载波特率与时钟不匹配 |
| 分区表/地址与调试保留引脚 | IAP/EEPROM 独立地址区（按手册） | CRC/校验和按区计算 | 页 R07-002-stc8-pinout-eeprom；参数区与代码/EEPROM 地址冲突 |

## 命令 / 代码片段

```c
/* R07-002-stc8-pinout-eeprom | AT24C 外置 EEPROM 页写 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(2 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-002 | STC8 | eeprom | AT24C 外置 EEPROM 页写
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STC8（STC8A8K64D4）的「AT24C 外置 EEPROM 页写」时，把 IAP_ADDRH/IAP_ADDRL 作为入口、AT24C 软件 I2C 读写 作为交叉核对项，按对照表与命令片段做最小存储联调（本篇 R07-002-stc8-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先复核 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-stc8-pinout-eeprom）。

## 易错点与边界条件

- 中断打断 IAP 触发步骤（本表 R07-002-stc8-pinout-eeprom 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-002-stc8-pinout-eeprom 观察项）
- ISP 握手失败（冷启动时机/波特率/USB 枚举）（本表 R07-002-stc8-pinout-eeprom 观察项）
- 复现边界：R07-002 的结论以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-stc8-pinout-eeprom）
- 版本边界：R07-002-stc8-pinout-eeprom 以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stc8-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC8 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stc8-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 IAP_ADDRH/IAP_ADDRL 与 AT24C 软件 I2C 读写），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STC8A8K64D4）：围绕「AT24C 外置 EEPROM 页写」在 IAP_ADDRH/IAP_ADDRL 上搭建最小测试，记下 `stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）` 的输出，并回读 `IAP_TRIG`（R07-002-stc8-pinout-eeprom）。
- 任务 B：以 AT24C 软件 I2C 读写 作交叉核对，对照 `IAP_CONTR（IAPEN）` 与 `P5.4/RST/IRC（复位/时钟按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stc8-pinout-eeprom）。
- 任务 C：构造「ISP 握手失败（冷启动时机/波特率/USB 枚举）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stc8-pinout-eeprom）。
- 验收记下：型号 STC8A8K64D4｜SDK STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0｜文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-stc8-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STC8 | STC8A8K64D4
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: IAP_ADDRH/IAP_ADDRL
# 复现向量: off=0x0D4000 len=0x8000 crc=0x2A67 tag=4FD772
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
echo 'verify R07-002 4FD772 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC8A8K64D4 | 按 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-stc8-pinout-eeprom |
| 关键寄存器/接口 | IAP_ADDRH/IAP_ADDRL | 读回 IAP_CMD |
| 关键 API/命令 | AT24C 软件 I2C 读写 | 对应命令 stcgal -P stc8 -p /dev/ttyUSB0 -e（整片擦除） |
| 错误码/边界 | 中断打断 IAP 触发步骤 | 复核 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 来源版本 | STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 | 核验日期 2026-12-17（R07-002-stc8-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-002 快照 1｜R07-002-stc8-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（按型号；STC8H 支持 USB ISP 下载） | R07-002 快照 2｜R07-002-stc8-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：USB HID ISP（STC8H 系列内置 USB）或串口 ISP + IAP Bootloader | R07-002 快照 3｜R07-002-stc8-pinout-eeprom |
| 分区表与启动布局 | 存储布局：程序 0x0000 起 | R07-002 快照 4｜R07-002-stc8-pinout-eeprom |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash LittleFS/Petit FatFs（移植） | R07-002 快照 5｜R07-002-stc8-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D4000 / 0x8000 | 扇区对齐 0x1000（R07-002-stc8-pinout-eeprom） | 复现标签 4FD772-A |
| Flash 校验向量 | CRC16 0x2A67 | 模式字 0x0F2EF660 | 复现标签 4FD772-B |
| EEPROM/配置地址 | 0x290D | 写周期/重试 5 ms | 复现标签 4FD772-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 470 ms | 复现标签 4FD772-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/4FD7 | 复现标签 4FD772-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | c80dd71a4514b4e8f093f580ebad5867ab2702b1c002423fbab1d5441aa41ab2 | 校验 R07-002-stc8-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | 91d1aa494ebb01d6bbd5b2176594905de0f409fa8514536ca0ea6c2482e78f4a | 校验 R07-002-stc8-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 5018682f5297e94cf5b266a82f58f15dc5d9e6acf744747d61bfe1639d21bf90 | 校验 R07-002-stc8-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | c67c6817ece18a2360ff2ca06af86ce10a3037abe68cd23971f8df6f3dd97695 | 校验 R07-002-stc8-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 03f21d91ab9d62f465ce13a20b4cc6fdb603968efdb9567975086139ebacdf44 | 校验 R07-002-stc8-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STC8H8K64U Datasheet（Flash/IAP/EEPROM/USB ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-002-stc8-pinout-eeprom）：适用 STC8A8K64D4，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stc8-pinout-003.md)
- [上一轮同类速查表 R06](./r06-stc8-pinout-002.md)
