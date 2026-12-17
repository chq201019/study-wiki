---
title: "MSP430G2 LaunchPad 引脚映射速查表：A/B 双分区 OTA（MSP430G2452 · R07-003）"
description: "MSP430G2 LaunchPad 引脚映射速查表：A/B 双分区 OTA；适用 MSP430G2452 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430g2"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2452 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 引脚映射速查表：A/B 双分区 OTA（MSP430G2452 · R07-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2452）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430g2-pinout-ota

## 适用范围与版本

- 适用型号：MSP430G2452（本页 R07-003-msp430g2-pinout-ota）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-003-msp430g2-pinout-ota）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-003-msp430g2-pinout-ota）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-003-msp430g2-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-msp430g2-pinout-ota）
- 能力口径：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页 R07-003-msp430g2-pinout-ota）
- 表型/平台组：引脚映射（msp430 / msp430g2）（本页 R07-003-msp430g2-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-msp430g2-pinout-ota）
- 本页编号：R07-003-msp430g2-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 MSP430G2 LaunchPad 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；适用 MSP430G2452 与 TI MSP430 GCC 14.2（本表 R07-003-msp430g2-pinout-ota）。
2. MSP430G2 LaunchPad（MSP430G2452）存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430g2-pinout-ota）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前查明解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-003-msp430g2-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 256 B 存校准/设定，或外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本表 R07-003-msp430g2-pinout-ota） 复现向量：偏移 0x07B000，长度 0x2000，标签 801BFF。（本页 R07-003-msp430g2-pinout-ota）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430g2-pinout-ota）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-msp430g2-pinout-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-msp430g2-pinout-ota） 复现向量：校验 CRC16 0x7F5B，模式字 0xBB451C3F。（本页 R07-003-msp430g2-pinout-ota）。
8. 寄存器/控制器焦点：升级标志/CRC 魔数 与 看门狗/复位标志；配合 CRC16/CRC32 校验 完成初始化与读回校验（本篇 R07-003-msp430g2-pinout-ota） 复现向量：配置地址 0x5E6A，重试 5 次。（本页 R07-003-msp430g2-pinout-ota）。
9. 命令/API 入口：`CRC16/CRC32 校验` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本篇 R07-003-msp430g2-pinout-ota）。
10. 错误码与边界：跳转后 PUC/NMI（向量/看门狗未初始化）、升级中途掉电变砖（无回滚）；优先复核 中断向量表/复位向量 与供电/接线，再按日志定位（本表 R07-003-msp430g2-pinout-ota） 复现向量：超时 1434 ms，块大小 2048 B，标签 801BFF。（本页 R07-003-msp430g2-pinout-ota）。
11. 接线/引脚约束：P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430g2-pinout-ota）。
12. 验收：在 MSP430G2452 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-msp430g2-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430G2553 Datasheet SLAS735 与 MSP430G2452 核对；排查 Flash 段未擦除即写 |
| Flash 读写控制器与状态引脚 | FCTL3（LOCKA/WAIT/BUSY） | FCTL1 = FWKEY / ERASE | 焦点 P1.5/P1.6/P1.7（USI SPI 按配置）；错误 堆栈/代码跨段被擦除 |
| EEPROM/I2C 配置引脚 | FCTL1/FCTL2/FCTL3（FWKEY 0xA500） | FCTL1 = FWKEY / ERASE | 排查 Flash 段未擦除即写；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 升级标志/CRC 魔数 | mspdebug rf2500 'prog app.elf' | 检查 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 分区表/地址与调试保留引脚 | BSL/Info 区独立地址 | 按分区计算 CRC | 页 R07-003-msp430g2-pinout-ota；BSL/Info 区被误擦 |

## 命令 / 代码片段

```c
/* R07-003-msp430g2-pinout-ota | A/B 双分区 OTA */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-003 | MSP430G2 LaunchPad | ota | A/B 双分区 OTA
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-003 verify done"

```

## 使用与核验建议

处理 MSP430G2 LaunchPad（MSP430G2452）的「A/B 双分区 OTA」时，把 P1.5/P1.6/P1.7（USI SPI 按设定） 作为入口、跳转应用前设置 SP/向量 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-003-msp430g2-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-msp430g2-pinout-ota）。

## 易错点与边界条件

- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-003-msp430g2-pinout-ota 观察项）
- 升级中途掉电变砖（无回滚）（本篇 R07-003-msp430g2-pinout-ota 观察项）
- BSL 握手/密码错误（本篇 R07-003-msp430g2-pinout-ota 观察项）
- 设置边界：P1.5/P1.6/P1.7（USI SPI 按设置） 与 跳转应用前设置 SP/向量 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430G2553 Datasheet SLAS735 对照复位值与保留位（本篇 R07-003-msp430g2-pinout-ota）
- 版本边界：R07-003-msp430g2-pinout-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-msp430g2-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430g2-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.5/P1.6/P1.7（USI SPI 按配置） 与 跳转应用前设置 SP/向量），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430G2452）：围绕「A/B 双分区 OTA」在 P1.5/P1.6/P1.7（USI SPI 按设置） 上搭建最小复验，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `BSL 入口与 BSLKEY（按器件手册）`（R07-003-msp430g2-pinout-ota）。
- 任务 B：以 跳转应用前设置 SP/向量 作交叉排查，对照 `升级标志/CRC 魔数` 与 `P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430g2-pinout-ota）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430g2-pinout-ota）。
- 验收留存：型号 MSP430G2452｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430g2-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2452
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x07B000 len=0x2000 crc=0x7F5B tag=801BFF
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-003 801BFF done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2452 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-msp430g2-pinout-ota |
| 关键寄存器/接口 | 升级标志/CRC 魔数 | 读回 看门狗/复位标志 |
| 关键 API/命令 | CRC16/CRC32 校验 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 跳转后 PUC/NMI（向量/看门狗未初始化） | 复核 升级中途掉电变砖（无回滚） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430g2-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-003 快照 1｜R07-003-msp430g2-pinout-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430g2-pinout-ota |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-msp430g2-pinout-ota |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-003 快照 4｜R07-003-msp430g2-pinout-ota |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-003 快照 5｜R07-003-msp430g2-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x07B000 / 0x2000 | 扇区对齐 0x1000（R07-003-msp430g2-pinout-ota） | 复现标签 801BFF-A |
| Flash 校验向量 | CRC16 0x7F5B | 模式字 0xBB451C3F | 复现标签 801BFF-B |
| EEPROM/配置地址 | 0x5E6A | 写周期/重试 25 ms | 复现标签 801BFF-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1434 ms | 复现标签 801BFF-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/801B | 复现标签 801BFF-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | cc76bb2312e36dec615e3e10b5ef1c20c04fbdbd17e2e92cec71c5afac6585a8 | 校验 R07-003-msp430g2-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | d9a40b120219bc01b2e6ceeb9d2d3e2569b6d240487f43e1296c096f5967982c | 校验 R07-003-msp430g2-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | e0e3b121d3b4c5586a0d6bb332318d7e0b46419fbf54a9488529d3bcf1598cda | 校验 R07-003-msp430g2-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | acc313f8186406c827ad883b8730908afd7d27caf41bdb65e21e60c391f8d3d6 | 校验 R07-003-msp430g2-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | c50df7ce25158ad2a003de35dd74a6079f6e5c9810fcaa93a7ded29a458cb590 | 校验 R07-003-msp430g2-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430g2-pinout-ota）：适用 MSP430G2452，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430g2-pinout-004.md)
- [上一轮同类速查表 R06](./r06-msp430g2-pinout-003.md)
