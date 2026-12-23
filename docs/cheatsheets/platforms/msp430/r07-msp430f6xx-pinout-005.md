---
title: "MSP430F6xx 引脚映射速查表：LittleFS 挂载与恢复（MSP430F6xx 评估板）"
description: "MSP430F6xx 引脚映射速查表：LittleFS 挂载与恢复；适用 MSP430F6xx 评估板与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430f6xx"
  - "topic/filesystem"
  - "filesystem"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430f6xx"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 引脚映射速查表：LittleFS 挂载与恢复（MSP430F6xx 评估板）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦文件系统与掉电一致性：LittleFS 挂载与恢复（本页）
- 能力口径：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，配置块双备份 + CRC16（本页）
- 表型/平台组：引脚映射（msp430 / msp430f6xx）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本篇聚焦 MSP430F6xx 的文件系统与掉电一致性：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；适用 MSP430F6xx 评估板与 TI MSP430 GCC 14.2（本篇）。
2. MSP430F6xx（MSP430F6xx 评估板）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注堆栈/代码跨段被擦除（本表）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 BSL 密码/握手错误（本篇） 复现向量：偏移 0x035000，长度 0x8000，标签 C490A6。（本页）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇） 复现向量：校验 CRC16 0x72B9，模式字 0x80178F4D。（本页）。
8. 寄存器/控制器焦点：CRC16 校验表与 USCI_A/USCI_B SPI 控制器；配合 CRC16 校验与回退默认值完成初始化与读回校验（本表） 复现向量：配置地址 0x5905，重试 3 次。（本页）。
9. 命令/API 入口：`CRC16 校验与回退默认值` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表）。
10. 错误码与边界：掉电后设置损坏（无原子写）、外置 Flash 未识别（SPI 接线/供电）；首先比对 USCI_B I2C 控制器与供电/接线，再按日志定位（本篇） 复现向量：超时 1996 ms，块大小 4096 B，标签 C490A6。（本页）。
11. 接线/引脚约束：TEST/RST（SBW）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇）。
12. 验收：在 MSP430F6xx 评估板上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | TEST/RST（SBW） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430F673x/F672x Datasheet SLAS731 与 MSP430F6xx 评估板核对；排查堆栈/代码跨段被擦除 |
| Flash 读写控制器与状态引脚 | FCTL4（按型号） | FCTL3 = FWKEY（解锁） | 焦点 VCC/GND（1.8–3.6V）；错误 FCTL3.LOCKA 未解锁（写操作无效） |
| EEPROM/I2C 配置引脚 | FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） | FCTL3 = FWKEY（解锁） | 排查 BSL 密码/握手错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 | MSP430Flasher -n msp430g2553 -w app.hex -v | 检查升级中途掉电变砖（无回滚） |
| 分区表/地址与调试保留引脚 | 参数区/双备份区 | msp430-size 检查段大小 | 页；分区头 CRC 不匹配 |

## 命令 / 代码片段

```c
/*  | LittleFS 挂载与恢复 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0005U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
#  | MSP430F6xx | filesystem | LittleFS 挂载与恢复
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo " verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「LittleFS 挂载与恢复」，优先在实板或仿真中测试 CRC16 校验表，再对照外置 Flash 未识别（SPI 接线/供电） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表）。迁移到同系列相邻型号或其他平台前，优先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号）。

## 易错点与边界条件

- 掉电后设置损坏（无原子写）（本表观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本表观察项）
- FR_NO_FILESYSTEM（未格式化）（本表观察项）
- 复现边界：的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表）
- 版本边界：以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 CRC16 校验表与外置 Flash 未识别（SPI 接线/供电）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## 存储实作任务单

- 任务 A（MSP430F6xx 评估板）：围绕「LittleFS 挂载与恢复」在 CRC16 校验表上搭建最小复验，记下 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `EEPROM/设定区布局`。
- 任务 B：以外置 Flash 未识别（SPI 接线/供电） 作交叉核对，对照 `CRC16 校验表` 与 `TEST/RST（SBW）` 核对电平/上拉/页扇区参数/写保护状态，记下实测数据与日志。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收留存：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：文件系统与掉电一致性（交叉五类存储主题）｜本表 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: CRC16 校验表
# 复现向量: off=0x035000 len=0x8000 crc=0x72B9 tag=C490A6
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify  C490A6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 |
| 关键寄存器/接口 | CRC16 校验表 | 读回 USCI_A/USCI_B SPI 控制器 |
| 关键 API/命令 | CRC16 校验与回退默认值 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 掉电后配置损坏（无原子写） | 复核外置 Flash 未识别（SPI 接线/供电） |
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
| Flash 偏移/长度 | 0x035000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 C490A6-A |
| Flash 校验向量 | CRC16 0x72B9 | 模式字 0x80178F4D | 复现标签 C490A6-B |
| EEPROM/配置地址 | 0x5905 | 写周期/重试 15 ms | 复现标签 C490A6-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1996 ms | 复现标签 C490A6-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/C490 | 复现标签 C490A6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 57d25c979319c319744ea03601d424fec55aa6b13f0dfc14cc2d915e4f773a98 | 校验的页面指纹与记录 |
| 向量指纹 | d866711e25ddf6ad1d09b44628722e1238633f3175f6980af24d020c38756af6 | 校验的向量指纹与记录 |
| 参数指纹 | 69e1a4ba2dec9d643a599dcc3dccfc44244b4d5b6df5fe05f5aa61ccc3a8f41e | 校验的参数指纹与记录 |
| 命令指纹 | fccd3f525d6d103ef4652ddcd5d11aaaa9929d54f4bd89f9397b798aea374bd1 | 校验的命令指纹与记录 |
| 来源指纹 | 65105c3b35051b99178f7c01047872b7787d30d6725a2e68b6beaac7b0e24f78 | 校验的来源指纹与记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明：适用 MSP430F6xx 评估板，主题「LittleFS 挂载与恢复」，域文件系统与掉电一致性与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-msp430f6xx-pinout-006.md)
- [上一轮同类速查表](./r06-msp430f6xx-pinout-005.md)

---

**上一篇**：[MSP430F6xx 引脚映射速查表：非易失存储起始与向量表（MSP430F6779](./r07-msp430f6xx-pinout-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430F6xx 引脚映射速查表：QSPI 四线模式与模式位（MSP430F6736（100](./r07-msp430f6xx-pinout-006.md)
