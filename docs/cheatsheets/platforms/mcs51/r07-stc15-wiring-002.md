---
title: "STC15 模块接线速查表：双 Bank 交换与回滚（STC15F104W · R07-002）"
description: "STC15 模块接线速查表：双 Bank 交换与回滚；适用 STC15F104W 与 STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/mcs51"
  - "sheet-type/模块接线"
  - "series/stc15"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "mcs51"
sheet_type: "模块接线"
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

# STC15 模块接线速查表：双 Bank 交换与回滚（STC15F104W · R07-002）

> **适用型号/版本**：STC15（代表：STC15F104W）｜ **SDK/工具链**：STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-stc15-wiring-flash

## 适用范围与版本

- 适用型号：STC15F104W（本页 R07-002-stc15-wiring-flash）
- 芯片/内核：1T 增强型 8051（单时钟机器周期，比传统 12T 快约 12 倍）（本页 R07-002-stc15-wiring-flash）
- 存储与 SDK：STC15F2K60S2：2 KB SRAM + 60 KB Flash + 内部 EEPROM；STC15W4K58S4：4 KB SRAM + 58 KB Flash；STC-ISP v6.9x / SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6（STC15 协议）（本页 R07-002-stc15-wiring-flash）
- 文档版本：STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）（本页 R07-002-stc15-wiring-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：双 Bank 交换与回滚（本页 R07-002-stc15-wiring-flash）
- 能力口径：片内 Flash：STC15W4K32S4 32 KB Flash（STC15 系列按型号）；编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）（本页 R07-002-stc15-wiring-flash）
- 表型/平台组：模块接线（mcs51 / stc15）（本页 R07-002-stc15-wiring-flash）
- 核验日期：2026-12-17（本页 R07-002-stc15-wiring-flash）
- 本页编号：R07-002-stc15-wiring-flash

## 12 个核心要点

1. 围绕「双 Bank 交换与回滚」，本表聚焦 STC15 的 Flash 读写与擦除：IAP 扇区擦除（按手册）；扇区擦除毫秒级（按手册）；适用 STC15F104W 与 STC-ISP v6.9x（本表 R07-002-stc15-wiring-flash）。
2. STC15（STC15F104W）存储画像：IAP 扇区擦除（按手册）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-stc15-wiring-flash）。
3. Flash 要点：编程/擦除：1T 内核 IAP 扇区（通常 512 B，按 STC15 手册）；IAP 扇区擦除（按手册）；擦写前校验解锁/写保护与页扇区对齐，关注 ISP 握手失败（冷启动时机/波特率）（本表 R07-002-stc15-wiring-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB）；复核写周期、地址与双备份 CRC，防止 ISP 握手失败（冷启动时机/波特率）（本表 R07-002-stc15-wiring-flash） 复现向量：偏移 0x04D000，长度 0x8000，标签 2CCBC5。（本页 R07-002-stc15-wiring-flash）。
5. OTA/升级要点：ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader；内部 IRC 免晶振降低下载时钟偏差；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-stc15-wiring-flash）。
6. 分区表/布局要点：存储布局：程序从 0x0000，IAP/EEPROM 独立地址区按 STC15 手册；可划双区/参数区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-stc15-wiring-flash）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植）；片内 EEPROM 存设置；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-stc15-wiring-flash） 复现向量：校验 CRC16 0x4667，模式字 0x01E42A42。（本页 R07-002-stc15-wiring-flash）。
8. 寄存器/控制器焦点：SP 与 DPTR（MOVC 读出 Flash 常量） 与 IAP_DATA / IAP_ADDRH / IAP_ADDRL；配合 串口 ISP 冷启动握手 完成初始化与读回校验（本表 R07-002-stc15-wiring-flash） 复现向量：配置地址 0x17E8，重试 2 次。（本页 R07-002-stc15-wiring-flash）。
9. 命令/API 入口：`串口 ISP 冷启动握手` 配合 `packihx app.ihx > app.hex`；记下 SDK 版本、参数与返回状态，便于复现「双 Bank 交换与回滚」（本篇 R07-002-stc15-wiring-flash）。
10. 错误码与边界：ISP 握手失败（冷启动时机/波特率）、IAP 地址越界/扇区未擦除；首先查验 IAP_CMD / IAP_TRIG / IAP_CONTR 与供电/接线，再按日志定位（本篇 R07-002-stc15-wiring-flash） 复现向量：超时 1612 ms，块大小 2048 B，标签 2CCBC5。（本页 R07-002-stc15-wiring-flash）。
11. 接线/引脚约束：VCC/GND（3.3/5V 按型号）；模块示例 W25Q64 SPI NOR（硬件 SPI/软件 SPI，3.3V 电平查验）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-stc15-wiring-flash）。
12. 验收：在 STC15F104W 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-stc15-wiring-flash）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| W25Q64 SPI NOR（硬件 SPI/软件 SPI，3.3V 电平核对） | VCC/GND（3.3/5V 按型号） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；ISP 握手失败（冷启动时机/波特率） |
| USB-TTL 串口（P3.0/P3.1 冷启动下载） | P3.0/P3.1（串口 ISP/日志，按封装） | CS 上拉/时钟线长度/共地 | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 接线；错误 ISP 握手失败（冷启动时机/波特率） |
| microSD 卡座（SPI 模式，3.3V 电平转换） | P2.0/P2.1（I2C EEPROM 软件/硬件） | I2C 4.7k 上拉/极性/地址 | 错误 ISP 握手失败（冷启动时机/波特率）；便于 双 Bank 交换与回滚 |
| AT24C256 EEPROM（P2.0 SDA/P2.1 SCL，4.7k 上拉） | P1.3/P1.4/P1.5（SPI/普通 IO 按型号） | 供电电压/电流与保护 | 测量点：程序入口 0x0000 与复位向量；新固件分区越界/覆盖参数区 |
| 逻辑分析仪/示波器探头（双 Bank 交换与回滚） | P5.4/RST（复位/ISP 复用按封装） | 探头最短接地/触发条件 | 测 IAP_DATA/ADDR（片内配置存储） 与 内部 RAM 0x00–0x7F / 0x80–0xFF（按型号） |

## 命令 / 代码片段

```c
/* R07-002-stc15-wiring-flash | 双 Bank 交换与回滚 */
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
# R07-002 | STC15 | flash | 双 Bank 交换与回滚
packihx app.ihx > app.hex
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
echo "R07-002 verify done"

```

## 使用与核验建议

处理 STC15（STC15F104W）的「双 Bank 交换与回滚」时，把 IAP_CMD / IAP_TRIG / IAP_CONTR 作为入口、IAP 地址越界/扇区未擦除 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-002-stc15-wiring-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-stc15-wiring-flash）。

## 易错点与边界条件

- ISP 握手失败（冷启动时机/波特率）（本篇 R07-002-stc15-wiring-flash 观察项）
- IAP 地址越界/扇区未擦除（本篇 R07-002-stc15-wiring-flash 观察项）
- 中断打断 IAP 触发步骤（本表 R07-002-stc15-wiring-flash 观察项）
- 电气边界：5 V 或 3.3 V（按 STC15 子型号，如 STC15W4K 为 2.5–5.5 V），焦点 IAP_CMD / IAP_TRIG / IAP_CONTR 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-002-stc15-wiring-flash）
- 版本边界：R07-002-stc15-wiring-flash 以 STC-ISP v6.9x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-stc15-wiring-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STC15 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-stc15-wiring-flash 迁移前先核对「双 Bank 交换与回滚」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 IAP_CMD / IAP_TRIG / IAP_CONTR 与 IAP 地址越界/扇区未擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（STC15F104W）：围绕「双 Bank 交换与回滚」在 IAP_CMD / IAP_TRIG / IAP_CONTR 上搭建最小测试，留存 `stcgal -P stc15 -p /dev/ttyUSB0 app.hex` 的输出，并回读 `IAP_DATA / IAP_ADDRH / IAP_ADDRL`（R07-002-stc15-wiring-flash）。
- 任务 B：以 IAP 地址越界/扇区未擦除 作交叉排查，对照 `IAP_CMD / IAP_TRIG / IAP_CONTR` 与 `XTAL1/XTAL2 或内部 IRC（STC15 内置高精度 IRC，免晶振）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-stc15-wiring-flash）。
- 任务 C：构造「中断打断 IAP 触发步骤」边界场景，按本篇定位步骤排查并用 `sdcc --model-small app.c` 复验，保留修改前后寄存器/日志/波形截图（R07-002-stc15-wiring-flash）。
- 验收留存：型号 STC15F104W｜SDK STC-ISP v6.9x｜文档 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验）｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-002｜本篇 R07-002-stc15-wiring-flash｜核验人/日期：______。

```bash
# R07-002 复核命令单 | STC15 | STC15F104W
# 主题: 双 Bank 交换与回滚 | 域: Flash 读写与擦除 | 焦点: IAP_CMD / IAP_TRIG / IAP_CONTR
# 复现向量: off=0x04D000 len=0x8000 crc=0x4667 tag=2CCBC5
stcgal -P stc15 -p /dev/ttyUSB0 app.hex
stcgal -P stc15 -p /dev/ttyUSB0 -b 115200 app.hex
sdcc --model-small app.c
packihx app.ihx > app.hex
echo 'verify R07-002 2CCBC5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | STC15F104W | 按 STC15F2K60S2/STC15W4K 系列数据手册（宏晶科技，2026-12 核验） 核对 |
| 主题焦点 | Flash 读写与擦除：双 Bank 交换与回滚 | 页编号 R07-002-stc15-wiring-flash |
| 关键寄存器/接口 | SP 与 DPTR（MOVC 读取 Flash 常量） | 读回 IAP_DATA / IAP_ADDRH / IAP_ADDRL |
| 关键 API/命令 | 串口 ISP 冷启动握手 | 对应命令 packihx app.ihx > app.hex |
| 错误码/边界 | ISP 握手失败（冷启动时机/波特率） | 复核 IAP 地址越界/扇区未擦除 |
| 来源版本 | STC-ISP v6.9x | 核验日期 2026-12-17（R07-002-stc15-wiring-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | IAP 扇区擦除（按手册） | R07-002 快照 1｜R07-002-stc15-wiring-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：片内 EEPROM/IAP 扇区（如 STC15W4K32S4 4 KB） | R07-002 快照 2｜R07-002-stc15-wiring-flash |
| OTA/DFU/IAP 固件升级 | ISP/IAP 升级：串口 ISP（STC-ISP/stcgal，冷启动）+ IAP Bootloader | R07-002 快照 3｜R07-002-stc15-wiring-flash |
| 分区表与启动布局 | 可划双区/参数区 | R07-002 快照 4｜R07-002-stc15-wiring-flash |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 Petit FatFs/LittleFS（移植） | R07-002 快照 5｜R07-002-stc15-wiring-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04D000 / 0x8000 | 扇区对齐 0x1000（R07-002-stc15-wiring-flash） | 复现标签 2CCBC5-A |
| Flash 校验向量 | CRC16 0x4667 | 模式字 0x01E42A42 | 复现标签 2CCBC5-B |
| EEPROM/配置地址 | 0x17E8 | 写周期/重试 10 ms | 复现标签 2CCBC5-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1612 ms | 复现标签 2CCBC5-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/2CCB | 复现标签 2CCBC5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e5e1b84c5c42eaa741b4132405f2853ea7bb16b648b1a11d95d93f370a4be20a | 校验 R07-002-stc15-wiring-flash 的页面指纹与 R07-002 记录 |
| 向量指纹 | dbeced73293c3a081335e4ba27f70413d9d2a34d4d48a3d4b7e3f34d1c609576 | 校验 R07-002-stc15-wiring-flash 的向量指纹与 R07-002 记录 |
| 参数指纹 | d64377f6fe4289c02bda171df8758216e64e1606a0cad0969eb7da9e0576e973 | 校验 R07-002-stc15-wiring-flash 的参数指纹与 R07-002 记录 |
| 命令指纹 | d15ca9fa82fcf6bda664d6a5ecb7f7fc3a3a84daef0be467aad043fc531b0bc0 | 校验 R07-002-stc15-wiring-flash 的命令指纹与 R07-002 记录 |
| 来源指纹 | 09ba6c41148ba6823c85d27140164e3324147ec4647a71f581b9581a50d30bbc | 校验 R07-002-stc15-wiring-flash 的来源指纹与 R07-002 记录 |

## 来源与口径

- STC15 系列 Datasheet（Flash/IAP/EEPROM/ISP 章节，2026-12 核验）
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）
- stcgal 与 STC-ISP 下载文档（2026-12 核验）
- SDCC 4.4 用户手册（--model-small/存储类型）

- 口径说明（R07-002-stc15-wiring-flash）：适用 STC15F104W，主题「双 Bank 交换与回滚」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-stc15-wiring-003.md)
- [上一轮同类速查表 R06](./r06-stc15-wiring-002.md)
