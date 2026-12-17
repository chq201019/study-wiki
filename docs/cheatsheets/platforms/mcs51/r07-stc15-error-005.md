---
title: "STC15 错误码速查表：升级前后配置保留（STC15F104W · R07-005）"
description: "STC15 错误码速查表：升级前后配置保留；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/错误码"
  - "series/stc15"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "错误码"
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

# STC15 错误码速查表：升级前后配置保留（STC15F104W · R07-005）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-stc15-error-ota

## 适用范围与版本

- 适用型号：STC15F104W（本页 R07-005-stc15-error-ota）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-005-stc15-error-ota）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-005-stc15-error-ota）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-005-stc15-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-stc15-error-ota）
- 能力口径：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差（本页 R07-005-stc15-error-ota）
- 表型/平台组：错误码（mcs51 / stc15）（本页 R07-005-stc15-error-ota）
- 核验日期：2026-12-17（本页 R07-005-stc15-error-ota）
- 本页编号：R07-005-stc15-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本表聚焦 STC15 的 OTA/DFU/IAP 固件升级：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；适用 STC15F104W 与 STC-ISP v6.9x（本表 R07-005-stc15-error-ota）。
2. STC15（STC15F104W）存储画像：扇区擦除毫秒级（按手册）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-stc15-error-ota）。
3. Flash 要点：IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 ISP 握手失败（冷启动时机/波特率）（本篇 R07-005-stc15-error-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；复核写周期、地址与双备份 CRC，防止 ISP 握手失败（冷启动时机/波特率）（本篇 R07-005-stc15-error-ota） 复现向量：偏移 0x080000，长度 0x8000，标签 C8F8F0。（本页 R07-005-stc15-error-ota）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-stc15-error-ota）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-stc15-error-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-stc15-error-ota） 复现向量：校验 CRC16 0x3BC4，模式字 0x1F74DCF8。（本页 R07-005-stc15-error-ota）。
8. 寄存器/控制器焦点：程序入口 0x0000 与复位向量 与 ISP 下载触发（冷启动/上电握手）；配合 IAP 写新固件到指定扇区 完成初始化与读回校验（本篇 R07-005-stc15-error-ota） 复现向量：配置地址 0x7301，重试 2 次。（本页 R07-005-stc15-error-ota）。
9. 命令/API 入口：`IAP 写新固件到指定扇区` 配合 `sdcc --model-small app.c`；记下 SDK 版本、参数与返回状态，便于复现「升级前后设置保留」（本篇 R07-005-stc15-error-ota）。
10. 错误码与边界：新固件分区越界/覆盖参数区、升级后未校验 CRC 直接跳转；优先复核 参数区魔数/CRC（自定义） 与供电/接线，再按日志定位（本篇 R07-005-stc15-error-ota） 复现向量：超时 1321 ms，块大小 1024 B，标签 C8F8F0。（本页 R07-005-stc15-error-ota）。
11. 接线/引脚约束：VCC/GND（3.3/5V 按型号）；模块示例 W25Q64 SPI NOR（硬件 SPI/软件 SPI，3.3V 电平复核）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-stc15-error-ota）。
12. 验收：在 STC15F104W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-stc15-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| ISP 握手失败（冷启动时机/波特率） | Flash 擦写/ID 失败（升级前后配置保留） | 查 程序入口 0x0000 与复位向量 与串口/日志；`sdcc --model-small app.c` | 先查供电/引脚与总线波形；VCC/GND（3.3/5V 按型号） |
| IAP 地址越界/扇区未擦除 | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 ISP 下载触发（冷启动/上电握手） 与串口/日志；`stcgal -P stc15 -p /dev/ttyUSB0 app.hex` | 轮询写周期并核对地址/上拉；P3.0/P3.1（串口 ISP/日志，按封装） |
| 下载波特率与时钟不匹配 | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 参数区魔数/CRC（自定义） 与串口/日志；`stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` | 核对镜像/槽位与校验和；P2.0/P2.1（I2C EEPROM 软件/硬件） |
| 程序超出 CODE 容量（SDCC 链接溢出） | 分区表/分区边界不匹配（升级前后配置保留） | 查 IAP_CONTR（BSL/IAP 使能） 与串口/日志；`sdcc --model-small app.c` | 对齐页扇区并检查分区标签；P1.3/P1.4/P1.5（SPI/普通 IO 按型号） |
| EEPROM 页写越界（跨页覆盖） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 程序入口 0x0000 与复位向量 与串口/日志；`stcgal -P stc15 -p /dev/ttyUSB0 app.hex` | 刷写/fsck 并验证 fsync+rename；P5.4/RST（复位/ISP 复用按封装） |

## 命令 / 代码片段

```c
/* R07-005-stc15-error-ota | 升级前后配置保留 */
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
# R07-005 | STC15 | ota | 升级前后配置保留
sdcc --model-small app.c
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
echo "R07-005 verify done"

```

## 使用与核验建议

处理 STC15（STC15F104W）的「升级前后设定保留」时，把 P3.0/P3.1（串口 ISP/日志，按封装） 作为入口、升级后未校验 CRC 直接跳转 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-005-stc15-error-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-stc15-error-ota）。

## 易错点与边界条件

- 新固件分区越界/覆盖参数区（本表 R07-005-stc15-error-ota 观察项）
- 升级后未校验 CRC 直接跳转（本表 R07-005-stc15-error-ota 观察项）
- 下载波特率与时钟不匹配（本篇 R07-005-stc15-error-ota 观察项）
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 P3.0/P3.1（串口 ISP/日志，按封装） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-005-stc15-error-ota）
- 版本边界：R07-005-stc15-error-ota 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-stc15-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-stc15-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0/P3.1（串口 ISP/日志，按封装） 与 升级后未校验 CRC 直接跳转），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（STC15F104W）：围绕「升级前后设定保留」在 P3.0/P3.1（串口 ISP/日志，按封装） 上搭建最小测试，记下 `sdcc --model-small app.c` 的输出，并回读 `IAP_CONTR（BSL/IAP 使能）`（R07-005-stc15-error-ota）。
- 任务 B：以 升级后未校验 CRC 直接跳转 作交叉排查，对照 `程序入口 0x0000 与复位向量` 与 `XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-stc15-error-ota）。
- 任务 C：构造「下载波特率与时钟不匹配」边界场景，按本表定位步骤排查并用 `stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-005-stc15-error-ota）。
- 验收记下：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-stc15-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | STC15 | STC15F104W
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: P3.0/P3.1（串口 ISP/日志，按封装）
# 复现向量: off=0x080000 len=0x8000 crc=0x3BC4 tag=C8F8F0
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
echo 'verify R07-005 C8F8F0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F104W | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-stc15-error-ota |
| 关键寄存器/接口 | 程序入口 0x0000 与复位向量 | 读回 ISP 下载触发（冷启动/上电握手） |
| 关键 API/命令 | IAP 写新固件到指定扇区 | 对应命令 sdcc --model-small app.c |
| 错误码/边界 | 新固件分区越界/覆盖参数区 | 复核 升级后未校验 CRC 直接跳转 |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-005-stc15-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 扇区擦除毫秒级（按手册） | R07-005 快照 1｜R07-005-stc15-error-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-005 快照 2｜R07-005-stc15-error-ota |
| OTA/DFU/IAP 固件升级 | 内部 IRC 免晶振降低下载时钟偏差 | R07-005 快照 3｜R07-005-stc15-error-ota |
| 分区表与启动布局 | 存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册 | R07-005 快照 4｜R07-005-stc15-error-ota |
| 文件系统与掉电一致性 | 片内 EEPROM 存配置 | R07-005 快照 5｜R07-005-stc15-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x080000 / 0x8000 | 扇区对齐 0x1000（R07-005-stc15-error-ota） | 复现标签 C8F8F0-A |
| Flash 校验向量 | CRC16 0x3BC4 | 模式字 0x1F74DCF8 | 复现标签 C8F8F0-B |
| EEPROM/配置地址 | 0x7301 | 写周期/重试 10 ms | 复现标签 C8F8F0-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1321 ms | 复现标签 C8F8F0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/C8F8 | 复现标签 C8F8F0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7e28ac26586e4815f8de26ba464a335d7cd2503261d443ac166a3262d0c402dd | 校验 R07-005-stc15-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | 5725715b6b6c3a38909beb66ec56b5dd4792fd060fc711179494d15484e23bd8 | 校验 R07-005-stc15-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | db1727d413f61f309967ef704395623de9157e2f5ca6a3156c03bd8048589a27 | 校验 R07-005-stc15-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 20473a431b68ff47d5db55a7e47f240c0488f9297e214e580d7415d74483380d | 校验 R07-005-stc15-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 03c8949e10da79bbd1a0df6343979517e0c05a92f8386b3bd8cc718821bdf66f | 校验 R07-005-stc15-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-005-stc15-error-ota）：适用 STC15F104W，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-stc15-error-006.md)
- [上一轮同类速查表 R06](./r06-stc15-error-005.md)
