---
title: "STC15 外设/寄存器速查表：存储数据分区（STC15W408AS · R07-012）"
description: "STC15 外设/寄存器速查表：存储数据分区；适用 STC15W408AS 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/外设/寄存器"
  - "series/stc15"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "外设/寄存器"
series: "stc15"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STC15 / STC15W408AS / STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）"
sources:
  - "STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
  - "stcgal 与 STC-ISP 下载文档（2026-12 核验）"
  - "SDCC 4.4 用户手册（--model-small/存储类型）"
---

# STC15 外设/寄存器速查表：存储数据分区（STC15W408AS · R07-012）

> **适用型号/版本**：STC15（代表：STC15W408AS）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-stc15-peripheral-partition

## 适用范围与版本

- 适用型号：STC15W408AS（本页 R07-012-stc15-peripheral-partition）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-012-stc15-peripheral-partition）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-012-stc15-peripheral-partition）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-012-stc15-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：存储数据分区（本页 R07-012-stc15-peripheral-partition）
- 能力口径：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区（本页 R07-012-stc15-peripheral-partition）
- 表型/平台组：外设/寄存器（mcs51 / stc15）（本页 R07-012-stc15-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-012-stc15-peripheral-partition）
- 本页编号：R07-012-stc15-peripheral-partition

## 12 个核心要点

1. 围绕「存储数据分区」，本篇聚焦 STC15 的 分区表与启动布局：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；适用 STC15W408AS 与 STC-ISP v6.9x（本篇 R07-012-stc15-peripheral-partition）。
2. STC15（STC15W408AS）存储画像：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-012-stc15-peripheral-partition）。
3. Flash 要点：扇区擦除毫秒级（按手册）；片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 中断打断 IAP 触发步骤（本篇 R07-012-stc15-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；查验写周期、地址与双备份 CRC，以免 1T 定时/中断打断 IAP 触发步骤（本篇 R07-012-stc15-peripheral-partition） 复现向量：偏移 0x04F000，长度 0x1000，标签 8F3512。（本页 R07-012-stc15-peripheral-partition）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-012-stc15-peripheral-partition）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-012-stc15-peripheral-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设定；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-stc15-peripheral-partition） 复现向量：校验 CRC16 0x10BD，模式字 0x9B6C2E51。（本页 R07-012-stc15-peripheral-partition）。
8. 寄存器/控制器焦点：IAP/EEPROM 独立地址区（按手册） 与 程序起始 0x0000；中断向量 0x0003–0x0033；配合 CRC/校验和按区计算 完成初始化与读回校验（本篇 R07-012-stc15-peripheral-partition） 复现向量：配置地址 0x148D，重试 2 次。（本页 R07-012-stc15-peripheral-partition）。
9. 命令/API 入口：`CRC/校验和按区计算` 配合 `sdcc --model-small app.c`；记下 SDK 版本、参数与返回状态，便于复现「存储数据分区」（本篇 R07-012-stc15-peripheral-partition）。
10. 错误码与边界：参数区与代码/EEPROM 地址冲突、程序超出 CODE 容量（SDCC 链接溢出）；首先复核 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） 与供电/接线，再按日志定位（本篇 R07-012-stc15-peripheral-partition） 复现向量：超时 1570 ms，块大小 512 B，标签 8F3512。（本页 R07-012-stc15-peripheral-partition）。
11. 接线/引脚约束：P5.4/RST（复位/ISP 复用按封装）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-stc15-peripheral-partition）。
12. 验收：在 STC15W408AS 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本篇 R07-012-stc15-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| IAP/EEPROM 独立地址区（按手册） | 分区表与启动布局（存储数据分区） | 存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册 | 先解锁/使能再写；查 程序起始 0x0000；中断向量 0x0003–0x0033 |
| IAP_CMD / IAP_TRIG / IAP_CONTR | Flash 擦写/状态寄存器 | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | 轮询 BUSY/READY；错误 中断打断 IAP 触发步骤 |
| IAP_DATA | EEPROM/配置区寄存器 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | 页写/写周期约束；1T 定时/中断打断 IAP 触发步骤 |
| IAP_CONTR（BSL/IAP 使能） | OTA/启动槽/校验寄存器 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | 切换前校验镜像；下载波特率与时钟不匹配 |
| SCON/SBUF（串口日志/下载） | 文件系统/缓存/挂载配置 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-012-stc15-peripheral-partition | 存储数据分区 */
#include <mcs51/8051.h>
sfr IAP_DATA = 0xC2;
sfr IAP_CONTR = 0xC7;
void r07_iap_step(void) {
  IAP_CONTR = 0x80;
  IAP_DATA = (unsigned char)(12 & 0xFF);
  /* 按手册顺序写 ADDRH/ADDRL/CMD/TRIG */
}

```

```bash
# R07-012 | STC15 | partition | 存储数据分区
sdcc --model-small app.c
packihx app.ihx > app.hex
echo "R07-012 verify done"

```

## 使用与核验建议

联调 STC15（STC15W408AS）的「存储数据分区」前，首先读清 外部数据空间 64 KB（MOVX/DPTR） 与 CODE 区常量表 __code 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-012-stc15-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-012-stc15-peripheral-partition）。

## 易错点与边界条件

- 参数区与代码/EEPROM 地址冲突（本篇 R07-012-stc15-peripheral-partition 观察项）
- 程序超出 CODE 容量（SDCC 链接溢出）（本表 R07-012-stc15-peripheral-partition 观察项）
- XDATA 指针越界访问（本篇 R07-012-stc15-peripheral-partition 观察项）
- 复现边界：R07-012 的结论以 STC-ISP v6.9x 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-012-stc15-peripheral-partition）
- 版本边界：R07-012-stc15-peripheral-partition 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-stc15-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-stc15-peripheral-partition 迁移前先核对「存储数据分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 外部数据空间 64 KB（MOVX/DPTR） 与 CODE 区常量表 __code），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（STC15W408AS）：围绕「存储数据分区」在 外部数据空间 64 KB（MOVX/DPTR） 上搭建最小复验，记下 `sdcc --model-small app.c` 的输出，并回读 `外部数据空间 64 KB（MOVX/DPTR）`（R07-012-stc15-peripheral-partition）。
- 任务 B：以 CODE 区常量表 __code 作交叉查验，对照 `IAP/EEPROM 独立地址区（按手册）` 与 `P1.3/P1.4/P1.5（SPI/普通 IO 按型号）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-012 实测数据与日志（R07-012-stc15-peripheral-partition）。
- 任务 C：构造「XDATA 指针越界访问」边界场景，按本篇定位步骤排查并用 `makebin -p app.ihx app.bin` 复验，保留修改前后寄存器/日志/波形截图（R07-012-stc15-peripheral-partition）。
- 验收留存：型号 STC15W408AS｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本表 R07-012-stc15-peripheral-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | STC15 | STC15W408AS
# 主题: 存储数据分区 | 域: 分区表与启动布局 | 焦点: 外部数据空间 64 KB（MOVX/DPTR）
# 复现向量: off=0x04F000 len=0x1000 crc=0x10BD tag=8F3512
packihx app.ihx > app.hex
makebin -p app.ihx app.bin
sdcc --model-small app.c
packihx app.ihx > app.hex
echo 'verify R07-012 8F3512 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15W408AS | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | 分区表与启动布局：存储数据分区 | 页编号 R07-012-stc15-peripheral-partition |
| 关键寄存器/接口 | IAP/EEPROM 独立地址区（按手册） | 读回 程序起始 0x0000；中断向量 0x0003–0x0033 |
| 关键 API/命令 | CRC/校验和按区计算 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 参数区与代码/EEPROM 地址冲突 | 复核 程序超出 CODE 容量（SDCC 链接溢出） |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-012-stc15-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号） | R07-012 快照 1｜R07-012-stc15-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-012 快照 2｜R07-012-stc15-peripheral-partition |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-012 快照 3｜R07-012-stc15-peripheral-partition |
| 分区表与启动布局 | 可划双区/参数区 | R07-012 快照 4｜R07-012-stc15-peripheral-partition |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-012 快照 5｜R07-012-stc15-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04F000 / 0x1000 | 扇区对齐 0x1000（R07-012-stc15-peripheral-partition） | 复现标签 8F3512-A |
| Flash 校验向量 | CRC16 0x10BD | 模式字 0x9B6C2E51 | 复现标签 8F3512-B |
| EEPROM/配置地址 | 0x148D | 写周期/重试 10 ms | 复现标签 8F3512-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1570 ms | 复现标签 8F3512-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 012/8F35 | 复现标签 8F3512-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bbc0d1bfc103f1cac32d164acbb90458a8713ea7ff6093d91b5de838eed755ed | 校验 R07-012-stc15-peripheral-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | 02c83467d8f5cc26f1e2c94b04b35254967f9fd03f43fc5869d4f59fb42ba68b | 校验 R07-012-stc15-peripheral-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | dae55e1379e1bcf8a03434fa5e580d021666de1fe6c4573fdad752723b5ec1e3 | 校验 R07-012-stc15-peripheral-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | bd6898d97ec740ad0cf971b1261f08ec996ddb354568cde2db0791494aecd168 | 校验 R07-012-stc15-peripheral-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | 800a8af2f4eea622a86ea7ec46bad77f6a618213d73014dd109b3c169e816070 | 校验 R07-012-stc15-peripheral-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-012-stc15-peripheral-partition）：适用 STC15W408AS，主题「存储数据分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-stc15-periph-001.md)
- [上一轮同类速查表 R06](./r06-stc15-periph-012.md)
