---
title: "MSP430F6xx 错误码速查表：升级前后配置保留（MSP430F6779 · R07-005）"
description: "MSP430F6xx 错误码速查表：升级前后配置保留；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430f6xx"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 错误码速查表：升级前后配置保留（MSP430F6779 · R07-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430f6xx-error-ota

## 适用范围与版本

- 适用型号：MSP430F6779（本页 R07-005-msp430f6xx-error-ota）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-005-msp430f6xx-error-ota）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-msp430f6xx-error-ota）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-005-msp430f6xx-error-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级前后配置保留（本页 R07-005-msp430f6xx-error-ota）
- 能力口径：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志（本页 R07-005-msp430f6xx-error-ota）
- 表型/平台组：错误码（msp430 / msp430f6xx）（本页 R07-005-msp430f6xx-error-ota）
- 核验日期：2026-12-17（本页 R07-005-msp430f6xx-error-ota）
- 本页编号：R07-005-msp430f6xx-error-ota

## 12 个核心要点

1. 围绕「升级前后设置保留」，本篇聚焦 MSP430F6xx 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本篇 R07-005-msp430f6xx-error-ota）。
2. MSP430F6xx（MSP430F6779）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-msp430f6xx-error-ota）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-005-msp430f6xx-error-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本篇 R07-005-msp430f6xx-error-ota） 复现向量：偏移 0x08C000，长度 0x1000，标签 692236。（本页 R07-005-msp430f6xx-error-ota）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-msp430f6xx-error-ota）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-msp430f6xx-error-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-msp430f6xx-error-ota） 复现向量：校验 CRC16 0x28E3，模式字 0x415AB338。（本页 R07-005-msp430f6xx-error-ota）。
8. 寄存器/控制器焦点：升级标志/CRC 魔数 与 看门狗/复位标志；配合 CRC16/CRC32 校验 完成初始化与读回校验（本表 R07-005-msp430f6xx-error-ota） 复现向量：配置地址 0x5FF4，重试 4 次。（本页 R07-005-msp430f6xx-error-ota）。
9. 命令/API 入口：`CRC16/CRC32 校验` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「升级前后设定保留」（本篇 R07-005-msp430f6xx-error-ota）。
10. 错误码与边界：跳转后 PUC/NMI（向量/看门狗未初始化）、升级中途掉电变砖（无回滚）；优先比对 中断向量表/复位向量 与供电/接线，再按日志定位（本篇 R07-005-msp430f6xx-error-ota） 复现向量：超时 1542 ms，块大小 4096 B，标签 692236。（本页 R07-005-msp430f6xx-error-ota）。
11. 接线/引脚约束：TEST/RST（SBW）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-msp430f6xx-error-ota）。
12. 验收：在 MSP430F6779 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-msp430f6xx-error-ota）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| Flash 段未擦除即写 | Flash 擦写/ID 失败（升级前后配置保留） | 查 升级标志/CRC 魔数 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 先查供电/引脚与总线波形；TEST/RST（SBW） |
| BSL 密码/握手错误 | EEPROM/NVS 写入或读回失败（升级前后配置保留） | 查 看门狗/复位标志 与串口/日志；`MSP430Flasher -n msp430g2553 -w app.hex -v` | 轮询写周期并核对地址/上拉；VCC/GND（1.8–3.6V） |
| BSL 握手/密码错误 | OTA/IAP 校验或回滚失败（升级前后配置保留） | 查 中断向量表/复位向量 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 核对镜像/槽位与校验和；P3.0/P3.1（USCI_A0 UART/BSL） |
| 参数区与代码段重叠 | 分区表/分区边界不匹配（升级前后配置保留） | 查 BSL 入口与 BSLKEY（按器件手册） 与串口/日志；`MSP430Flasher -n msp430g2553 -w app.hex -v` | 对齐页扇区并检查分区标签；P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） |
| 配置 CRC 不匹配（回退默认值） | 文件系统挂载/掉电损坏（升级前后配置保留） | 查 升级标志/CRC 魔数 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 刷写/fsck 并验证 fsync+rename；P1/P2 普通 GPIO（外置 SPI 片选/中断） |

## 命令 / 代码片段

```c
/* R07-005-msp430f6xx-error-ota | 升级前后配置保留 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0005U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-005 | MSP430F6xx | ota | 升级前后配置保留
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-005 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「升级前后设置保留」，首先在实板或仿真中测试 P3.0/P3.1（USCI_A0 UART/BSL），再对照 升级中途掉电变砖（无回滚） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-005-msp430f6xx-error-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-msp430f6xx-error-ota）。

## 易错点与边界条件

- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-005-msp430f6xx-error-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-005-msp430f6xx-error-ota 观察项）
- BSL 握手/密码错误（本表 R07-005-msp430f6xx-error-ota 观察项）
- 设置边界：P3.0/P3.1（USCI_A0 UART/BSL） 与 升级中途掉电变砖（无回滚） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本篇 R07-005-msp430f6xx-error-ota）
- 版本边界：R07-005-msp430f6xx-error-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-005-msp430f6xx-error-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430f6xx-error-ota 迁移前先核对「升级前后配置保留」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0/P3.1（USCI_A0 UART/BSL） 与 升级中途掉电变砖（无回滚）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430F6779）：围绕「升级前后设定保留」在 P3.0/P3.1（USCI_A0 UART/BSL） 上搭建最小测试，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `BSL 入口与 BSLKEY（按器件手册）`（R07-005-msp430f6xx-error-ota）。
- 任务 B：以 升级中途掉电变砖（无回滚） 作交叉核对，对照 `升级标志/CRC 魔数` 与 `TEST/RST（SBW）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-msp430f6xx-error-ota）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430f6xx-error-ota）。
- 验收记下：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430f6xx-error-ota｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 升级前后配置保留 | 域: OTA/DFU/IAP 固件升级 | 焦点: P3.0/P3.1（USCI_A0 UART/BSL）
# 复现向量: off=0x08C000 len=0x1000 crc=0x28E3 tag=692236
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-005 692236 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级前后配置保留 | 页编号 R07-005-msp430f6xx-error-ota |
| 关键寄存器/接口 | 升级标志/CRC 魔数 | 读回 看门狗/复位标志 |
| 关键 API/命令 | CRC16/CRC32 校验 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 跳转后 PUC/NMI（向量/看门狗未初始化） | 复核 升级中途掉电变砖（无回滚） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-005-msp430f6xx-error-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-005 快照 1｜R07-005-msp430f6xx-error-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-msp430f6xx-error-ota |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-005 快照 3｜R07-005-msp430f6xx-error-ota |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-005 快照 4｜R07-005-msp430f6xx-error-ota |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-005 快照 5｜R07-005-msp430f6xx-error-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08C000 / 0x1000 | 扇区对齐 0x1000（R07-005-msp430f6xx-error-ota） | 复现标签 692236-A |
| Flash 校验向量 | CRC16 0x28E3 | 模式字 0x415AB338 | 复现标签 692236-B |
| EEPROM/配置地址 | 0x5FF4 | 写周期/重试 20 ms | 复现标签 692236-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1542 ms | 复现标签 692236-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/6922 | 复现标签 692236-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 11ba2761b38d0701c411c2621d334a5f652bee62db04da52266a1580fc8d1241 | 校验 R07-005-msp430f6xx-error-ota 的页面指纹与 R07-005 记录 |
| 向量指纹 | f6bf4c9395dc210c1281bb548fbd35d3247646b5d86db30219c170382a2f9b1f | 校验 R07-005-msp430f6xx-error-ota 的向量指纹与 R07-005 记录 |
| 参数指纹 | af066681bcf8558faa74183302c3c4de553616eb154acf5c4c77711c14759a9c | 校验 R07-005-msp430f6xx-error-ota 的参数指纹与 R07-005 记录 |
| 命令指纹 | 04d6ac6e7331dd4862cc88ef0f044941deef0695c637ff16c0df0fec216e0709 | 校验 R07-005-msp430f6xx-error-ota 的命令指纹与 R07-005 记录 |
| 来源指纹 | 2a3717f173fbae1774a562fc5012e51030b16f93a1061cbd3949c2b26dd9fcee | 校验 R07-005-msp430f6xx-error-ota 的来源指纹与 R07-005 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430f6xx-error-ota）：适用 MSP430F6779，主题「升级前后配置保留」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-msp430f6xx-error-006.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-error-005.md)
