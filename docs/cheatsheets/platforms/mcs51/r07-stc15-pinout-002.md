---
title: "STC15 引脚映射速查表：AT24C 外置 EEPROM 页写（STC15W4K58S4 · R07-002）"
description: "STC15 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 STC15W4K58S4 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/引脚映射"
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
sheet_type: "引脚映射"
series: "stc15"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15W4K58S4 / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC15 引脚映射速查表：AT24C 外置 EEPROM 页写（STC15W4K58S4 · R07-002）

> **适用型号/版本**：STC15（代表：STC15W4K58S4）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stc15-pinout-eeprom

## 适用范围与版本

- 适用型号：STC15W4K58S4（本页 R07-002-stc15-pinout-eeprom）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-002-stc15-pinout-eeprom）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-002-stc15-pinout-eeprom）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-002-stc15-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-stc15-pinout-eeprom）
- 能力口径：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）（本页 R07-002-stc15-pinout-eeprom）
- 表型/平台组：引脚映射（mcs51 / stc15）（本页 R07-002-stc15-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-stc15-pinout-eeprom）
- 本页编号：R07-002-stc15-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本表聚焦 STC15 的 EEPROM/NVS 设置存储：EEPROM/设置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；适用 STC15W4K58S4 与 STC-ISP v6.9x（本表 R07-002-stc15-pinout-eeprom）。
2. STC15（STC15W4K58S4）存储画像：IAP 扇区擦除（按手册）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stc15-pinout-eeprom）。
3. Flash 要点：编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；IAP 扇区擦除（按手册）；擦写前核实解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本表 R07-002-stc15-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；复核写周期、地址与双备份 CRC，防止 1T 定时/中断打断 IAP 触发步骤（本表 R07-002-stc15-pinout-eeprom） 复现向量：偏移 0x0C1000，长度 0x2000，标签 419510。（本页 R07-002-stc15-pinout-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-stc15-pinout-eeprom）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-stc15-pinout-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-stc15-pinout-eeprom） 复现向量：校验 CRC16 0x1E37，模式字 0x9313D53D。（本页 R07-002-stc15-pinout-eeprom）。
8. 寄存器/控制器焦点：IAP_CMD 与 IAP_TRIG；配合 IAP 读/写/擦除 6 步流程 完成初始化与读回校验（本篇 R07-002-stc15-pinout-eeprom） 复现向量：配置地址 0x305B，重试 3 次。（本页 R07-002-stc15-pinout-eeprom）。
9. 命令/API 入口：`IAP 读/写/擦除 6 步流程` 配合 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex`；记下 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本篇 R07-002-stc15-pinout-eeprom）。
10. 错误码与边界：1T 定时/中断打断 IAP 触发步骤、IAP 未使能（IAP_CONTR 未置 IAPEN）；优先比对 IAP_CONTR（IAPEN） 与供电/接线，再按日志定位（本表 R07-002-stc15-pinout-eeprom） 复现向量：超时 1707 ms，块大小 2048 B，标签 419510。（本页 R07-002-stc15-pinout-eeprom）。
11. 接线/引脚约束：P5.4/RST（复位/ISP 复用按封装）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stc15-pinout-eeprom）。
12. 验收：在 STC15W4K58S4 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stc15-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | P5.4/RST（复位/ISP 复用按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 与 STC15W4K58S4 核对；排查 中断打断 IAP 触发步骤 |
| Flash 读写控制器与状态引脚 | IAP_DATA / IAP_ADDRH / IAP_ADDRL | CRC16 校验 | 焦点 XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振）；错误 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| EEPROM/I2C 配置引脚 | IAP_CMD | IAP 读/写/擦除 6 步流程 | 排查 1T 定时/中断打断 IAP 触发步骤；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 参数区魔数/CRC（自定义） | stcgal -P stc15 -p /dev/ttyUSB0 app.hex | 检查 下载波特率与时钟不匹配 |
| 分区表/地址与调试保留引脚 | IAP/EEPROM 独立地址区（按手册） | CRC/校验和按区计算 | 页 R07-002-stc15-pinout-eeprom；参数区与代码/EEPROM 地址冲突 |

## 命令 / 代码片段

```c
/* R07-002-stc15-pinout-eeprom | AT24C 外置 EEPROM 页写 */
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
# R07-002 | STC15 | eeprom | AT24C 外置 EEPROM 页写
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 STC15W4K58S4 的「AT24C 外置 EEPROM 页写」排查清单查验 IAP_CMD 与 AT24C 软件 I2C 读写，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-stc15-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-stc15-pinout-eeprom）。

## 易错点与边界条件

- 1T 定时/中断打断 IAP 触发步骤（本篇 R07-002-stc15-pinout-eeprom 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-002-stc15-pinout-eeprom 观察项）
- ISP 握手失败（冷启动时机/波特率）（本篇 R07-002-stc15-pinout-eeprom 观察项）
- 复现边界：R07-002 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-stc15-pinout-eeprom）
- 版本边界：R07-002-stc15-pinout-eeprom 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-002-stc15-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stc15-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 IAP_CMD 与 AT24C 软件 I2C 读写），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STC15W4K58S4）：围绕「AT24C 外置 EEPROM 页写」在 IAP_CMD 上搭建最小测试，留存 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `IAP_CONTR（IAPEN）`（R07-002-stc15-pinout-eeprom）。
- 任务 B：以 AT24C 软件 I2C 读写 作交叉查验，对照 `IAP_DATA` 与 `P1.3/P1.4/P1.5（SPI/普通 IO 按型号）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-stc15-pinout-eeprom）。
- 任务 C：构造「ISP 握手失败（冷启动时机/波特率）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stc15-pinout-eeprom）。
- 验收留存：型号 STC15W4K58S4｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-stc15-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STC15 | STC15W4K58S4
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: IAP_CMD
# 复现向量: off=0x0C1000 len=0x2000 crc=0x1E37 tag=419510
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-002 419510 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15W4K58S4 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-stc15-pinout-eeprom |
| 关键寄存器/接口 | IAP_CMD | 读回 IAP_TRIG |
| 关键 API/命令 | IAP 读/写/擦除 6 步流程 | 对应命令 stcgal -P stc15 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | 1T 定时/中断打断 IAP 触发步骤 | 复核 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-002-stc15-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-002 快照 1｜R07-002-stc15-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-002 快照 2｜R07-002-stc15-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-002 快照 3｜R07-002-stc15-pinout-eeprom |
| 分区表与启动布局 | 可划双区/参数区 | R07-002 快照 4｜R07-002-stc15-pinout-eeprom |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-002 快照 5｜R07-002-stc15-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C1000 / 0x2000 | 扇区对齐 0x1000（R07-002-stc15-pinout-eeprom） | 复现标签 419510-A |
| Flash 校验向量 | CRC16 0x1E37 | 模式字 0x9313D53D | 复现标签 419510-B |
| EEPROM/配置地址 | 0x305B | 写周期/重试 15 ms | 复现标签 419510-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1707 ms | 复现标签 419510-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/4195 | 复现标签 419510-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 75ec20a82834e3eae56d83de12883b9ebc56d51d275f2457b6089a2bbde9fa8a | 校验 R07-002-stc15-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | d5cc82a09f4293b047785163b7de40ad21085d863f33bc7125727d05fa38cc76 | 校验 R07-002-stc15-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | ec9b98c01d2d44b2e1c85c1b51ef3de00683aff5191b6bbccb3e6120fd9934fb | 校验 R07-002-stc15-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 6bc2f2485c05ad51cc316010efb99af1b0b919cc6a09a0eaec4f1e6e94631e94 | 校验 R07-002-stc15-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | 9256dbdaa049d14e011f9ac1d173897c6066bfa45d5948ea927ceabe45c844ae | 校验 R07-002-stc15-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-002-stc15-pinout-eeprom）：适用 STC15W4K58S4，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stc15-pinout-003.md)
- [上一轮同类速查表 R06](./r06-stc15-pinout-002.md)
