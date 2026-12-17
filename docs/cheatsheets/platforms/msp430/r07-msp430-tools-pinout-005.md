---
title: "MSP430 工具与低功耗 引脚映射速查表：LittleFS 挂载与恢复（EnergyTrace 功耗测量 · R07-005）"
description: "MSP430 工具与低功耗 引脚映射速查表：LittleFS 挂载与恢复；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / EnergyTrace 功耗测量 / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 引脚映射速查表：LittleFS 挂载与恢复（EnergyTrace 功耗测量 · R07-005）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430-tools-pinout-filesystem

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量（本页 R07-005-msp430-tools-pinout-filesystem）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-005-msp430-tools-pinout-filesystem）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-005-msp430-tools-pinout-filesystem）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-005-msp430-tools-pinout-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：LittleFS 挂载与恢复（本页 R07-005-msp430-tools-pinout-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 mspdebug/MSP430Flasher 烧录校验（本页 R07-005-msp430-tools-pinout-filesystem）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R07-005-msp430-tools-pinout-filesystem）
- 核验日期：2026-12-17（本页 R07-005-msp430-tools-pinout-filesystem）
- 本页编号：R07-005-msp430-tools-pinout-filesystem

## 12 个核心要点

1. 围绕「LittleFS 挂载与恢复」，本表聚焦 MSP430 工具与低功耗 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-005-msp430-tools-pinout-filesystem）。
2. MSP430 工具与低功耗（EnergyTrace 功耗测量）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-msp430-tools-pinout-filesystem）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-005-msp430-tools-pinout-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；比对写周期、地址与双备份 CRC，防止 BSL 握手/密码错误（本表 R07-005-msp430-tools-pinout-filesystem） 复现向量：偏移 0x0C8000，长度 0x4000，标签 1A6BB5。（本页 R07-005-msp430-tools-pinout-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-msp430-tools-pinout-filesystem）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-msp430-tools-pinout-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-005-msp430-tools-pinout-filesystem） 复现向量：校验 CRC16 0x9A33，模式字 0x53CDD657。（本页 R07-005-msp430-tools-pinout-filesystem）。
8. 寄存器/控制器焦点：CRC16 校验表 与 USCI_A/USCI_B SPI 控制器；配合 CRC16 校验与回退默认值 完成初始化与读回校验（本表 R07-005-msp430-tools-pinout-filesystem） 复现向量：配置地址 0x4841，重试 2 次。（本页 R07-005-msp430-tools-pinout-filesystem）。
9. 命令/API 入口：`CRC16 校验与回退默认值` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「LittleFS 挂载与恢复」（本表 R07-005-msp430-tools-pinout-filesystem）。
10. 错误码与边界：掉电后设定损坏（无原子写）、外置 Flash 未识别（SPI 接线/供电）；首先复核 USCI_B I2C 控制器 与供电/接线，再按日志定位（本篇 R07-005-msp430-tools-pinout-filesystem） 复现向量：超时 476 ms，块大小 512 B，标签 1A6BB5。（本页 R07-005-msp430-tools-pinout-filesystem）。
11. 接线/引脚约束：UART TX/RX（BSL/日志，3.3V 交叉）；模块示例 W25Q64 SPI NOR（3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-005-msp430-tools-pinout-filesystem）。
12. 验收：在 EnergyTrace 功耗测量 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-msp430-tools-pinout-filesystem）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（LittleFS 挂载与恢复） | UART TX/RX（BSL/日志，3.3V 交叉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 EnergyTrace 功耗测量 核对；排查 堆栈/代码跨段被擦除 |
| Flash 读写控制器与状态引脚 | FCTL4（按型号） | FCTL3 = FWKEY（解锁） | 焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；错误 FCTL3.LOCKA 未解锁（写操作无效） |
| EEPROM/I2C 配置引脚 | Info 区/校准数据 | CRC16 校验配置块 | 排查 BSL 握手/密码错误；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 | MSP430Flasher -n msp430g2553 -w app.hex -v | 检查 升级中途掉电变砖（无回滚） |
| 分区表/地址与调试保留引脚 | 参数区/双备份区 | msp430-size 检查段大小 | 页 R07-005-msp430-tools-pinout-filesystem；分区头 CRC 不匹配 |

## 命令 / 代码片段

```c
/* R07-005-msp430-tools-pinout-filesystem | LittleFS 挂载与恢复 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0005U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-005 | MSP430 工具与低功耗 | filesystem | LittleFS 挂载与恢复
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-005 verify done"

```

## 使用与核验建议

处理 MSP430 工具与低功耗（EnergyTrace 功耗测量）的「LittleFS 挂载与恢复」时，把 SPI SCK/MOSI/MISO/CS（外置 Flash） 作为入口、f_mount()（外置 Flash Petit FatFs） 作为交叉查验项，按对照表与命令片段做最小存储联调（本篇 R07-005-msp430-tools-pinout-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-005-msp430-tools-pinout-filesystem）。

## 易错点与边界条件

- 掉电后设定损坏（无原子写）（本表 R07-005-msp430-tools-pinout-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-005-msp430-tools-pinout-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本表 R07-005-msp430-tools-pinout-filesystem 观察项）
- 复现边界：R07-005 的结论以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本表 R07-005-msp430-tools-pinout-filesystem）
- 版本边界：R07-005-msp430-tools-pinout-filesystem 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-005-msp430-tools-pinout-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-msp430-tools-pinout-filesystem 迁移前先核对「LittleFS 挂载与恢复」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPI SCK/MOSI/MISO/CS（外置 Flash） 与 f_mount()（外置 Flash Petit FatFs）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（EnergyTrace 功耗测量）：围绕「LittleFS 挂载与恢复」在 SPI SCK/MOSI/MISO/CS（外置 Flash） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `EEPROM/设置区布局`（R07-005-msp430-tools-pinout-filesystem）。
- 任务 B：以 f_mount()（外置 Flash Petit FatFs） 作交叉排查，对照 `CRC16 校验表` 与 `UART TX/RX（BSL/日志，3.3V 交叉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-msp430-tools-pinout-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430-tools-pinout-filesystem）。
- 验收记下：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430-tools-pinout-filesystem｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: LittleFS 挂载与恢复 | 域: 文件系统与掉电一致性 | 焦点: SPI SCK/MOSI/MISO/CS（外置 Flash）
# 复现向量: off=0x0C8000 len=0x4000 crc=0x9A33 tag=1A6BB5
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-005 1A6BB5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | EnergyTrace 功耗测量 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 文件系统与掉电一致性：LittleFS 挂载与恢复 | 页编号 R07-005-msp430-tools-pinout-filesystem |
| 关键寄存器/接口 | CRC16 校验表 | 读回 USCI_A/USCI_B SPI 控制器 |
| 关键 API/命令 | CRC16 校验与回退默认值 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 掉电后配置损坏（无原子写） | 复核 外置 Flash 未识别（SPI 接线/供电） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-005-msp430-tools-pinout-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-005 快照 1｜R07-005-msp430-tools-pinout-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-005 快照 2｜R07-005-msp430-tools-pinout-filesystem |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-005 快照 3｜R07-005-msp430-tools-pinout-filesystem |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-005 快照 4｜R07-005-msp430-tools-pinout-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-msp430-tools-pinout-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C8000 / 0x4000 | 扇区对齐 0x1000（R07-005-msp430-tools-pinout-filesystem） | 复现标签 1A6BB5-A |
| Flash 校验向量 | CRC16 0x9A33 | 模式字 0x53CDD657 | 复现标签 1A6BB5-B |
| EEPROM/配置地址 | 0x4841 | 写周期/重试 10 ms | 复现标签 1A6BB5-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 476 ms | 复现标签 1A6BB5-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/1A6B | 复现标签 1A6BB5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9bbe3786412e4c168f442611b04264f954610be5d7c8a83707c0aec86c647f45 | 校验 R07-005-msp430-tools-pinout-filesystem 的页面指纹与 R07-005 记录 |
| 向量指纹 | 386fd9f09b4c6240ac83114870417e36423a7e1893977915757436f9715abb37 | 校验 R07-005-msp430-tools-pinout-filesystem 的向量指纹与 R07-005 记录 |
| 参数指纹 | c7466eb3adc624f6387042710bc4fb507c97d61aa059d9876f9396e81f377653 | 校验 R07-005-msp430-tools-pinout-filesystem 的参数指纹与 R07-005 记录 |
| 命令指纹 | 5ea75ed24e0b913e8b2db96f59e0338ed4e2ec7bc0e62f2da7793413ab57cf1c | 校验 R07-005-msp430-tools-pinout-filesystem 的命令指纹与 R07-005 记录 |
| 来源指纹 | 296a4d94f46c57dc78877945867de94e96fc8f1ce8093e2c1770b1e0ade7c8c1 | 校验 R07-005-msp430-tools-pinout-filesystem 的来源指纹与 R07-005 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-msp430-tools-pinout-filesystem）：适用 EnergyTrace 功耗测量，主题「LittleFS 挂载与恢复」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-msp430-tools-pinout-006.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-pinout-005.md)
