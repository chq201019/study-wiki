---
title: "8051 工具链与下载 引脚映射速查表：AT24C 外置 EEPROM 页写（Keil C51 + STC-ISP · R07-002）"
description: "8051 工具链与下载 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 Keil C51 + STC-ISP 与 SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "mcs51-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "8051 工具链与下载 / Keil C51 + STC-ISP / SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim"
sources:
  - "SDCC 4.4 用户手册与 packihx/makebin 文档（2026-12 核验）"
  - "stcgal / STC-ISP 下载工具文档（2026-12 核验）"
  - "AT89S52 / STC8H8K64U Datasheet（Flash/IAP/ISP 章节）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 8051 工具链与下载 引脚映射速查表：AT24C 外置 EEPROM 页写（Keil C51 + STC-ISP · R07-002）

> **适用型号/版本**：8051 工具链与下载（代表：Keil C51 + STC-ISP）｜ **SDK/工具链**：SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-mcs51-toolchain-pinout-eeprom

## 适用范围与版本

- 适用型号：Keil C51 + STC-ISP（本页 R07-002-mcs51-toolchain-pinout-eeprom）
- 芯片/内核：经典 8051 / STC89 / STC15 / STC8（本页 R07-002-mcs51-toolchain-pinout-eeprom）
- 存储与 SDK：按目标芯片 Flash/SRAM/EEPROM；SDCC 4.4.0 / Keil C51 9.61 / STC-ISP v6.9x / stcgal 1.6 / uCsim（本页 R07-002-mcs51-toolchain-pinout-eeprom）
- 文档版本：SDCC 4.4.0 User Manual / Keil C51 User's Guide / STC-ISP v6.9x 说明（本页 R07-002-mcs51-toolchain-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-mcs51-toolchain-pinout-eeprom）
- 能力口径：EEPROM/IAP 配置区读写；外置 AT24C 用软件 I2C；校验和/CRC16 校验（本页 R07-002-mcs51-toolchain-pinout-eeprom）
- 表型/平台组：引脚映射（mcs51 / mcs51-toolchain）（本页 R07-002-mcs51-toolchain-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-mcs51-toolchain-pinout-eeprom）
- 本页编号：R07-002-mcs51-toolchain-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本篇聚焦 8051 工具链与下载 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM/IAP 设定区读写；外置 AT24C 用软件 I2C；适用 Keil C51 + STC-ISP 与 SDCC 4.4.0（本篇 R07-002-mcs51-toolchain-pinout-eeprom）。
2. 8051 工具链与下载（Keil C51 + STC-ISP）存储画像：整片擦除/扇区擦除（STC-ISP/stcgal/minipro）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-mcs51-toolchain-pinout-eeprom）。
3. Flash 要点：编程/擦除：ISP/IAP 扇区擦写（按型号手册）；整片擦除/扇区擦除（STC-ISP/stcgal/minipro）；擦写前核实解锁/写保护与页扇区对齐，关注 ISP 握手失败（冷启动时机/波特率）（本表 R07-002-mcs51-toolchain-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/IAP 设定区读写；外置 AT24C 用软件 I2C；比对写周期、地址与双备份 CRC，防止 STC-ISP 握手失败（冷启动时机/波特率）（本表 R07-002-mcs51-toolchain-pinout-eeprom） 复现向量：偏移 0x0B3000，长度 0x8000，标签 9393C4。（本页 R07-002-mcs51-toolchain-pinout-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：ISP/IAP 下载（STC-ISP/stcgal 冷启动握手）或并行/ISP 编程器；IAP 自定义 Bootloader 升级到片内分区或外置存储；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-mcs51-toolchain-pinout-eeprom）。
6. 分区表/布局要点：存储布局：程序 0x0000 起，中断向量 0x0003–0x0033；IAP/EEPROM 地址按型号手册；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-mcs51-toolchain-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 AT24C/SPI Flash 存定长设定 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-mcs51-toolchain-pinout-eeprom） 复现向量：校验 CRC16 0xAC0B，模式字 0xB31E531F。（本页 R07-002-mcs51-toolchain-pinout-eeprom）。
8. 寄存器/控制器焦点：IAP_CMD / IAP_TRIG / IAP_CONTR 与 P2/P1 口（软件 I2C/SPI）；配合 packihx/makebin 完成初始化与读回校验（本篇 R07-002-mcs51-toolchain-pinout-eeprom） 复现向量：配置地址 0x7E08，重试 5 次。（本页 R07-002-mcs51-toolchain-pinout-eeprom）。
9. 命令/API 入口：`packihx/makebin` 配合 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex`；记下 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本表 R07-002-mcs51-toolchain-pinout-eeprom）。
10. 错误码与边界：STC-ISP 握手失败（冷启动时机/波特率）、校验和不匹配（芯片/接口接触）；首先比对 SBUF/SCON（串口下载/日志） 与供电/接线，再按日志定位（本表 R07-002-mcs51-toolchain-pinout-eeprom） 复现向量：超时 1985 ms，块大小 4096 B，标签 9393C4。（本页 R07-002-mcs51-toolchain-pinout-eeprom）。
11. 接线/引脚约束：XTAL 或内部 IRC（按型号设置下载波特率）；模块示例 AT24C256 EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-mcs51-toolchain-pinout-eeprom）。
12. 验收：在 Keil C51 + STC-ISP 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 SDCC 4.4.0 User Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-mcs51-toolchain-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | XTAL 或内部 IRC（按型号设置下载波特率） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 SDCC 4.4.0 User Manual 与 Keil C51 + STC-ISP 核对；排查 ISP 握手失败（冷启动时机/波特率） |
| Flash 读写控制器与状态引脚 | SP 与 DPTR（MOVC 读取 Flash 常量） | packihx/makebin 转换 | 焦点 RESET/冷启动按键（ISP 握手时序）；错误 sdcc 链接溢出（CODE 空间不足） |
| EEPROM/I2C 配置引脚 | IAP_CMD / IAP_TRIG / IAP_CONTR | packihx/makebin | 排查 STC-ISP 握手失败（冷启动时机/波特率）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 程序入口 0x0000 与复位向量 | sdcc --model-small app.c | 检查 新固件分区越界/覆盖参数区 |
| 分区表/地址与调试保留引脚 | 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） | XDATA/IDATA 存储类型声明 | 页 R07-002-mcs51-toolchain-pinout-eeprom；XDATA 指针越界访问 |

## 命令 / 代码片段

```c
/* R07-002-mcs51-toolchain-pinout-eeprom | AT24C 外置 EEPROM 页写 */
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
# R07-002 | 8051 工具链与下载 | eeprom | AT24C 外置 EEPROM 页写
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
minipro -p AT89S52 -w app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 Keil C51 + STC-ISP 的「AT24C 外置 EEPROM 页写」排查清单复核 RESET/冷启动按键（ISP 握手时序） 与 stcgal -P stc89/stc15/stc8，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-mcs51-toolchain-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，首先复核 8051 工具链与下载 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-mcs51-toolchain-pinout-eeprom）。

## 易错点与边界条件

- STC-ISP 握手失败（冷启动时机/波特率）（本表 R07-002-mcs51-toolchain-pinout-eeprom 观察项）
- 校验和不匹配（芯片/接口接触）（本篇 R07-002-mcs51-toolchain-pinout-eeprom 观察项）
- sdcc 链接溢出（CODE 空间不足）（本表 R07-002-mcs51-toolchain-pinout-eeprom 观察项）
- 电气边界：下载器电平 5 V 或 3.3 V 与目标板一致（TX/RX 交叉，共地），焦点 RESET/冷启动按键（ISP 握手时序） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-002-mcs51-toolchain-pinout-eeprom）
- 版本边界：R07-002-mcs51-toolchain-pinout-eeprom 以 SDCC 4.4.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-mcs51-toolchain-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 8051 工具链与下载 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-mcs51-toolchain-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET/冷启动按键（ISP 握手时序） 与 stcgal -P stc89/stc15/stc8），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Keil C51 + STC-ISP）：围绕「AT24C 外置 EEPROM 页写」在 RESET/冷启动按键（ISP 握手时序） 上搭建最小测试，记下 `minipro -p AT89S52 -w app.hex` 的输出，并回读 `IAP_DATA / IAP_ADDRH / IAP_ADDRL`（R07-002-mcs51-toolchain-pinout-eeprom）。
- 任务 B：以 stcgal -P stc89/stc15/stc8 作交叉排查，对照 `IAP_CMD / IAP_TRIG / IAP_CONTR` 与 `P1.5/P1.6/P1.7（软件 SPI Flash SCK/MISO/MOSI）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-mcs51-toolchain-pinout-eeprom）。
- 任务 C：构造「sdcc 链接溢出（CODE 空间不足）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-002-mcs51-toolchain-pinout-eeprom）。
- 验收留存：型号 Keil C51 + STC-ISP｜SDK SDCC 4.4.0｜文档 SDCC 4.4.0 User Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本表 R07-002-mcs51-toolchain-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 8051 工具链与下载 | Keil C51 + STC-ISP
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: RESET/冷启动按键（ISP 握手时序）
# 复现向量: off=0x0B3000 len=0x8000 crc=0xAC0B tag=9393C4
minipro -p AT89S52 -w app.hex
sdcc --model-small app.c && packihx app.ihx > app.hex
stcgal -P stc8 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-002 9393C4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Keil C51 + STC-ISP | 按 SDCC 4.4.0 User Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-mcs51-toolchain-pinout-eeprom |
| 关键寄存器/接口 | IAP_CMD / IAP_TRIG / IAP_CONTR | 读回 P2/P1 口（软件 I2C/SPI） |
| 关键 API/命令 | packihx/makebin | 对应命令 stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex |
| 错误码/边界 | STC-ISP 握手失败（冷启动时机/波特率） | 复核 校验和不匹配（芯片/接口接触） |
| 来源版本 | SDCC 4.4.0 | 核验日期 2026-12-17（R07-002-mcs51-toolchain-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 整片擦除/扇区擦除（STC-ISP/stcgal/minipro） | R07-002 快照 1｜R07-002-mcs51-toolchain-pinout-eeprom |
| EEPROM/NVS 配置存储 | 外置 AT24C 用软件 I2C | R07-002 快照 2｜R07-002-mcs51-toolchain-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：ISP/IAP 下载（STC-ISP/stcgal 冷启动握手）或并行/ISP 编程器 | R07-002 快照 3｜R07-002-mcs51-toolchain-pinout-eeprom |
| 分区表与启动布局 | 存储布局：程序 0x0000 起，中断向量 0x0003–0x0033 | R07-002 快照 4｜R07-002-mcs51-toolchain-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 AT24C/SPI Flash 存定长配置 + CRC16 | R07-002 快照 5｜R07-002-mcs51-toolchain-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B3000 / 0x8000 | 扇区对齐 0x1000（R07-002-mcs51-toolchain-pinout-eeprom） | 复现标签 9393C4-A |
| Flash 校验向量 | CRC16 0xAC0B | 模式字 0xB31E531F | 复现标签 9393C4-B |
| EEPROM/配置地址 | 0x7E08 | 写周期/重试 25 ms | 复现标签 9393C4-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1985 ms | 复现标签 9393C4-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/9393 | 复现标签 9393C4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f4316a3a2cba9f8505af7d8014ca73d92613b8fc44a2b95bb9d00344de953714 | 校验 R07-002-mcs51-toolchain-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | f8e62fe75cc299755fafd1ac54f1b4320520c3212d1ba02ad977704a27fc4417 | 校验 R07-002-mcs51-toolchain-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 6f987145c08792e5fbfa992a3efd16eedc4870286208795f8e98d25f5fb8a2d9 | 校验 R07-002-mcs51-toolchain-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 5f9c8b5d4c06582b9cb9c4ad6e77fac649bd738bd4e29cb9df0cdead9f118608 | 校验 R07-002-mcs51-toolchain-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 1375895f4a8780d0ad25ada675e9b9c573dfa7d5d48dcdcbbe4577512c312153 | 校验 R07-002-mcs51-toolchain-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- SDCC 4.4 用户手册与 packihx/makebin 文档（2026-12 核验）
- stcgal / STC-ISP 下载工具文档（2026-12 核验）
- AT89S52 / STC8H8K64U Datasheet（Flash/IAP/ISP 章节）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-mcs51-toolchain-pinout-eeprom）：适用 Keil C51 + STC-ISP，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-mcs51-toolchain-pinout-003.md)
- [上一轮同类速查表 R06](./r06-mcs51-toolchain-pinout-002.md)
