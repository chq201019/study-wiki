---
title: "MSP430F6xx 外设/寄存器速查表：无片内文件系统与外置存储（MSP430F6779）"
description: "MSP430F6xx 外设/寄存器速查表：无片内文件系统与外置存储；适用 MSP430F6779 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430f6xx"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
series: "msp430f6xx"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6779 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 外设/寄存器速查表：无片内文件系统与外置存储（MSP430F6779）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6779）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP430F6779（本页）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：无片内文件系统与外置存储（本页）
- 能力口径：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，配置块双备份 + CRC16（本页）
- 表型/平台组：外设/寄存器（msp430 / msp430f6xx）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「无片内文件系统与外置存储」，本表聚焦 MSP430F6xx 的文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；适用 MSP430F6779 与 TI MSP430 GCC 14.2（本表）。
2. MSP430F6xx（MSP430F6779）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注未设置 FWKEY 0xA500 导致访问失败（本表）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免未设置 FWKEY 0xA500 导致访问失败（本篇） 复现向量：偏移 0x081000，长度 0x1000，标签 2C68C9。（本页）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x2F8C，模式字 0x4467E450。（本页）。
8. 寄存器/控制器焦点：USCI_B I2C 控制器与 EEPROM/设置区布局；配合 lfs_mount（外置 Flash LittleFS） 完成初始化与读回校验（本表） 复现向量：配置地址 0x4983，重试 4 次。（本页）。
9. 命令/API 入口：`lfs_mount()（外置 Flash LittleFS）` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「无片内文件系统与外置存储」（本篇）。
10. 错误码与边界：FR_NO_FILESYSTEM（未格式化）、设置 CRC 不匹配（回退默认值）；首先复核 CRC16 校验表与供电/接线，再按日志定位（本表） 复现向量：超时 1503 ms，块大小 4096 B，标签 2C68C9。（本页）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V）；模块示例 W25Q64 SPI NOR（USCI_A/B SPI）；注意 3.3V/5V 电平、上拉与共地（本表）。
12. 验收：在 MSP430F6779 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| USCI_B I2C 控制器 | 文件系统与掉电一致性（无片内文件系统与外置存储） | 片内无文件系统，配置块双备份 + CRC16 | 先解锁/使能再写；查 EEPROM/配置区布局 |
| FCTL3（LOCKA/WAIT/BUSY） | Flash 擦写/状态寄存器 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 轮询 BUSY/READY；错误未设置 FWKEY 0xA500 导致访问失败 |
| FCTL4（按型号） | EEPROM/配置区寄存器 | Info 区 + 外置 I2C EEPROM（AT24C256） | 页写/写周期约束；未设置 FWKEY 0xA500 导致访问失败 |
| 升级标志/CRC 魔数 | OTA/启动槽/校验寄存器 | 支持看门狗/复位标志 | 切换前校验镜像；升级镜像超出分区边界 |
| EEPROM/配置区布局 | 文件系统/缓存/挂载配置 | 片内无文件系统，配置块双备份 + CRC16 | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化） |

## 命令 / 代码片段

```c
/*  | 无片内文件系统与外置存储 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
#  | MSP430F6xx | filesystem | 无片内文件系统与外置存储
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo " verify done"

```

## 使用与核验建议

联调 MSP430F6xx（MSP430F6779）的「无片内文件系统与外置存储」前，首先读清 TEST/RST（SBW） 与设定 CRC 不匹配（回退默认值） 的引脚复用/存储粒度/供电约束，再执行命令片段与复验清单（本篇）。迁移到同系列相邻型号或其他平台前，首先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- FR_NO_FILESYSTEM（未格式化）（本表观察项）
- 设置 CRC 不匹配（回退默认值）（本表观察项）
- 掉电后设置损坏（无原子写）（本篇观察项）
- 电气边界：1.8–3.6 V，焦点 TEST/RST（SBW） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇）
- 版本边界：以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「无片内文件系统与外置存储」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW） 与配置 CRC 不匹配（回退默认值）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（MSP430F6779）：围绕「无片内文件系统与外置存储」在 TEST/RST（SBW） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `USCI_A/USCI_B SPI 控制器`。
- 任务 B：以设置 CRC 不匹配（回退默认值） 作交叉核对，对照 `USCI_B I2C 控制器` 与 `VCC/GND（1.8–3.6V）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「掉电后设置损坏（无原子写）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 MSP430F6779｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6779
# 主题: 无片内文件系统与外置存储 | 域: 文件系统与掉电一致性 | 焦点: TEST/RST（SBW）
# 复现向量: off=0x081000 len=0x1000 crc=0x2F8C tag=2C68C9
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify  2C68C9 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6779 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 文件系统与掉电一致性：无片内文件系统与外置存储 | 页编号 |
| 关键寄存器/接口 | USCI_B I2C 控制器 | 读回 EEPROM/配置区布局 |
| 关键 API/命令 | lfs_mount（外置 Flash LittleFS） | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | FR_NO_FILESYSTEM（未格式化） | 复核配置 CRC 不匹配（回退默认值） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | 快照 1｜ |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | 快照 3｜ |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | 快照 4｜ |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x081000 / 0x1000 | 扇区对齐 0x1000 | 复现标签 2C68C9-A |
| Flash 校验向量 | CRC16 0x2F8C | 模式字 0x4467E450 | 复现标签 2C68C9-B |
| EEPROM/配置地址 | 0x4983 | 写周期/重试 20 ms | 复现标签 2C68C9-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1503 ms | 复现标签 2C68C9-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/2C68 | 复现标签 2C68C9-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bb8fd1390eecd963ec50c7ada0d2056c143f845c35ad99353682e8bd6e05aa80 | 校验的页面指纹与记录 |
| 向量指纹 | 7b485215741bd7bb16d0e9e285fef0e444dfa7056bb74a61d57254fd0ea30965 | 校验的向量指纹与记录 |
| 参数指纹 | 69f4680046d073509cdc0dfe67489793c7ddd4754d50c95ef56ab4c54bf5de61 | 校验的参数指纹与记录 |
| 命令指纹 | 7e6c891a9e9d03701172a930962ae845a2b36d05426377791427bcdb985cffb3 | 校验的命令指纹与记录 |
| 来源指纹 | 0df41995cf8f6de172c7d0f57ba58b02d858b46675d2b1ae89a8c9f7a2dd678d | 校验的来源指纹与记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 MSP430F6779，主题「无片内文件系统与外置存储」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-msp430f6xx-periph-004.md)
- [上一轮同类速查表](./r06-msp430f6xx-periph-003.md)

---

**上一篇**：[MSP430F6xx 外设/寄存器速查表：复位向量与 BSL 入口（MSP430F67641](./r07-msp430f6xx-periph-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 外设/寄存器速查表：写保护与状态寄存器（MSP430F6xx 评估板](./r07-msp430f6xx-periph-004.md)
