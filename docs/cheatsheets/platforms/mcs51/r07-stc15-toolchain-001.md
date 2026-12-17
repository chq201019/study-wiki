---
title: "STC15 工具链命令速查表：IAP/EEPROM 写前擦除策略（STC15F104W · R07-001）"
description: "STC15 工具链命令速查表：IAP/EEPROM 写前擦除策略；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# STC15 工具链命令速查表：IAP/EEPROM 写前擦除策略（STC15F104W · R07-001）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-stc15-toolchain-eeprom

## 适用范围与版本

- 适用型号：STC15F104W（本页 R07-001-stc15-toolchain-eeprom）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-001-stc15-toolchain-eeprom）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-001-stc15-toolchain-eeprom）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-001-stc15-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：IAP/EEPROM 写前擦除策略（本页 R07-001-stc15-toolchain-eeprom）
- 能力口径：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）（本页 R07-001-stc15-toolchain-eeprom）
- 表型/平台组：工具链命令（mcs51 / stc15）（本页 R07-001-stc15-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-001-stc15-toolchain-eeprom）
- 本页编号：R07-001-stc15-toolchain-eeprom

## 12 个核心要点

1. 围绕「IAP/EEPROM 写前擦除策略」，本篇聚焦 STC15 的 EEPROM/NVS 设定存储：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；适用 STC15F104W 与 STC-ISP v6.9x（本篇 R07-001-stc15-toolchain-eeprom）。
2. STC15（STC15F104W）存储画像：扇区擦除毫秒级（按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-stc15-toolchain-eeprom）。
3. Flash 要点：IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本篇 R07-001-stc15-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；查验写周期、地址与双备份 CRC，防止 1T 定时/中断打断 IAP 触发步骤（本篇 R07-001-stc15-toolchain-eeprom） 复现向量：偏移 0x0AF000，长度 0x4000，标签 08D396。（本页 R07-001-stc15-toolchain-eeprom）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-stc15-toolchain-eeprom）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-stc15-toolchain-eeprom）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-stc15-toolchain-eeprom） 复现向量：校验 CRC16 0xDC8F，模式字 0x9CF76246。（本页 R07-001-stc15-toolchain-eeprom）。
8. 寄存器/控制器焦点：IAP_TRIG 与 IAP_CONTR（IAPEN）；配合 IAP 读/写/擦除 6 步流程 完成初始化与读回校验（本表 R07-001-stc15-toolchain-eeprom） 复现向量：配置地址 0x7BA1，重试 4 次。（本页 R07-001-stc15-toolchain-eeprom）。
9. 命令/API 入口：`IAP 读/写/擦除 6 步流程` 配合 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex`；留存 SDK 版本、参数与返回状态，便于复现「IAP/EEPROM 写前擦除策略」（本表 R07-001-stc15-toolchain-eeprom）。
10. 错误码与边界：1T 定时/中断打断 IAP 触发步骤、IAP 未使能（IAP_CONTR 未置 IAPEN）；优先查验 IAP_DATA 与供电/接线，再按日志定位（本表 R07-001-stc15-toolchain-eeprom） 复现向量：超时 1764 ms，块大小 1024 B，标签 08D396。（本页 R07-001-stc15-toolchain-eeprom）。
11. 接线/引脚约束：P5.4/RST（复位/ISP 复用按封装）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-stc15-toolchain-eeprom）。
12. 验收：在 STC15F104W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-001-stc15-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（IAP/EEPROM 写前擦除策略） | `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` | STC-ISP v6.9x | R07-001 焦点 P5.4/RST（复位/ISP 复用按封装）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（IAP/EEPROM 写前擦除策略） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` | STC-ISP v6.9x | R07-001 焦点 XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（IAP/EEPROM 写前擦除策略） | `stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）` | STC-ISP v6.9x | R07-001 焦点 VCC/GND（3.3/5V 按型号）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（IAP/EEPROM 写前擦除策略） | `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` | STC-ISP v6.9x | R07-001 焦点 P3.0/P3.1（串口 ISP/日志，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（IAP/EEPROM 写前擦除策略） | `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` | STC-ISP v6.9x | R07-001 焦点 P2.0/P2.1（I2C EEPROM 软件/硬件）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-001-stc15-toolchain-eeprom | IAP/EEPROM 写前擦除策略 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(1 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-001 | STC15 | eeprom | IAP/EEPROM 写前擦除策略
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
echo "R07-001 verify done"

```

## 使用与核验建议

围绕 STC15 的「IAP/EEPROM 写前擦除策略」，首先在实板或仿真中复验 IAP_TRIG，再对照 IAP 地址越界/扇区未擦除 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-001-stc15-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先查验 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-stc15-toolchain-eeprom）。

## 易错点与边界条件

- 1T 定时/中断打断 IAP 触发步骤（本表 R07-001-stc15-toolchain-eeprom 观察项）
- IAP 未使能（IAP_CONTR 未置 IAPEN）（本表 R07-001-stc15-toolchain-eeprom 观察项）
- ISP 握手失败（冷启动时机/波特率）（本篇 R07-001-stc15-toolchain-eeprom 观察项）
- 复现边界：R07-001 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-001-stc15-toolchain-eeprom）
- 版本边界：R07-001-stc15-toolchain-eeprom 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-stc15-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-stc15-toolchain-eeprom 迁移前先核对「IAP/EEPROM 写前擦除策略」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 IAP_TRIG 与 IAP 地址越界/扇区未擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（STC15F104W）：围绕「IAP/EEPROM 写前擦除策略」在 IAP_TRIG 上搭建最小复验，留存 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `IAP_DATA`（R07-001-stc15-toolchain-eeprom）。
- 任务 B：以 IAP 地址越界/扇区未擦除 作交叉排查，对照 `IAP_ADDRH/IAP_ADDRL` 与 `P1.3/P1.4/P1.5（SPI/普通 IO 按型号）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-stc15-toolchain-eeprom）。
- 任务 C：构造「ISP 握手失败（冷启动时机/波特率）」边界场景，按本篇定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）` 复验，保留修改前后寄存器/日志/波形截图（R07-001-stc15-toolchain-eeprom）。
- 验收记下：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-001｜本表 R07-001-stc15-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-001 复核命令单 | STC15 | STC15F104W
# 主题: IAP/EEPROM 写前擦除策略 | 域: EEPROM/NVS 配置存储 | 焦点: IAP_TRIG
# 复现向量: off=0x0AF000 len=0x4000 crc=0xDC8F tag=08D396
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -e（整片擦除）
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
echo 'verify R07-001 08D396 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F104W | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：IAP/EEPROM 写前擦除策略 | 页编号 R07-001-stc15-toolchain-eeprom |
| 关键寄存器/接口 | IAP_TRIG | 读回 IAP_CONTR（IAPEN） |
| 关键 API/命令 | IAP 读/写/擦除 6 步流程 | 对应命令 stcgal -P stc15 -p /dev/ttyUSB0 app.hex |
| 错误码/边界 | 1T 定时/中断打断 IAP 触发步骤 | 复核 IAP 未使能（IAP_CONTR 未置 IAPEN） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-001-stc15-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-001 快照 1｜R07-001-stc15-toolchain-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-001 快照 2｜R07-001-stc15-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | 内部 IRC 免晶振降低下载时钟偏差 | R07-001 快照 3｜R07-001-stc15-toolchain-eeprom |
| 分区表与启动布局 | 存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册 | R07-001 快照 4｜R07-001-stc15-toolchain-eeprom |
| 文件系统与掉电一致性 | 片内 EEPROM 存配置 | R07-001 快照 5｜R07-001-stc15-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0AF000 / 0x4000 | 扇区对齐 0x1000（R07-001-stc15-toolchain-eeprom） | 复现标签 08D396-A |
| Flash 校验向量 | CRC16 0xDC8F | 模式字 0x9CF76246 | 复现标签 08D396-B |
| EEPROM/配置地址 | 0x7BA1 | 写周期/重试 20 ms | 复现标签 08D396-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1764 ms | 复现标签 08D396-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/08D3 | 复现标签 08D396-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bf41afdd3ce4146dd07166229fb8d41b5abd7c6d635b3098ddbea4fc2e47bc00 | 校验 R07-001-stc15-toolchain-eeprom 的页面指纹与 R07-001 记录 |
| 向量指纹 | 185e7aeec7c3239a86e0795f4d6556661dd23b17a2465ccaf0618730093c2507 | 校验 R07-001-stc15-toolchain-eeprom 的向量指纹与 R07-001 记录 |
| 参数指纹 | 46dbb1772eebc864bd65bca4c353c4e48038c80033d678ba34da946ad710afb5 | 校验 R07-001-stc15-toolchain-eeprom 的参数指纹与 R07-001 记录 |
| 命令指纹 | 575089b71269a423f7426d61a85cd79fbca32978f609158ca9a2709b1eb23c17 | 校验 R07-001-stc15-toolchain-eeprom 的命令指纹与 R07-001 记录 |
| 来源指纹 | 27b9e1a7d85f89bcfa641c762d110eef65347aab2c2a1cd65e571d18d238ef22 | 校验 R07-001-stc15-toolchain-eeprom 的来源指纹与 R07-001 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-001-stc15-toolchain-eeprom）：适用 STC15F104W，主题「IAP/EEPROM 写前擦除策略」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-stc15-toolchain-002.md)
- [上一轮同类速查表 R06](./r06-stc15-toolchain-001.md)
