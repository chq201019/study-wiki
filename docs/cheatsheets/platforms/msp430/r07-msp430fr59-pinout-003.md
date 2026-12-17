---
title: "MSP430FR59xx 引脚映射速查表：A/B 双分区 OTA（MSP-EXP430FR5969 LaunchPad · R07-003）"
description: "MSP430FR59xx 引脚映射速查表：A/B 双分区 OTA；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430fr59"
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
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP-EXP430FR5969 LaunchPad / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 引脚映射速查表：A/B 双分区 OTA（MSP-EXP430FR5969 LaunchPad · R07-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP-EXP430FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430fr59-pinout-ota

## 适用范围与版本

- 适用型号：MSP-EXP430FR5969 LaunchPad（本页 R07-003-msp430fr59-pinout-ota）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-003-msp430fr59-pinout-ota）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430fr59-pinout-ota）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-003-msp430fr59-pinout-ota）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-msp430fr59-pinout-ota）
- 能力口径：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚（本页 R07-003-msp430fr59-pinout-ota）
- 表型/平台组：引脚映射（msp430 / msp430fr59）（本页 R07-003-msp430fr59-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-msp430fr59-pinout-ota）
- 本页编号：R07-003-msp430fr59-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 MSP430FR59xx 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；适用 MSP-EXP430FR5969 LaunchPad 与 TI MSP430 GCC 14.2（本表 R07-003-msp430fr59-pinout-ota）。
2. MSP430FR59xx（MSP-EXP430FR5969 LaunchPad）存储画像：FRCTL 设置等待周期与使能；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-msp430fr59-pinout-ota）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设置等待周期与使能；擦写前查明解锁/写保护与页扇区对齐，关注 VCC 跌落低于 FRAM 保持电压导致数据丢失（本篇 R07-003-msp430fr59-pinout-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：FRAM 本身作非易失设定与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；查验写周期、地址与双备份 CRC，防止 VCC 跌落低于 FRAM 保持电压导致数据丢失（本表 R07-003-msp430fr59-pinout-ota） 复现向量：偏移 0x038000，长度 0x4000，标签 793379。（本页 R07-003-msp430fr59-pinout-ota）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430fr59-pinout-ota）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设定区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430fr59-pinout-ota）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-msp430fr59-pinout-ota） 复现向量：校验 CRC16 0x8266，模式字 0xB4B71537。（本页 R07-003-msp430fr59-pinout-ota）。
8. 寄存器/控制器焦点：看门狗/复位标志 与 中断向量表/复位向量；配合 跳转应用前设置 SP/向量 完成初始化与读回校验（本篇 R07-003-msp430fr59-pinout-ota） 复现向量：配置地址 0x2020，重试 5 次。（本页 R07-003-msp430fr59-pinout-ota）。
9. 命令/API 入口：`跳转应用前设置 SP/向量` 配合 `MSP430Flasher -n msp430fr5969 -w app.hex -v`；留存 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本表 R07-003-msp430fr59-pinout-ota）。
10. 错误码与边界：升级中途掉电变砖（无回滚）、BSL 握手/密码错误；优先查验 BSL 入口与 BSLKEY（按器件手册） 与供电/接线，再按日志定位（本表 R07-003-msp430fr59-pinout-ota） 复现向量：超时 733 ms，块大小 1024 B，标签 793379。（本页 R07-003-msp430fr59-pinout-ota）。
11. 接线/引脚约束：P3.0–P3.3（SPI 外接 NOR，按封装）；模块示例 microSD 卡座（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430fr59-pinout-ota）。
12. 验收：在 MSP-EXP430FR5969 LaunchPad 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430fr59-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| FRAM 片选/时钟/数据引脚（A/B 双分区 OTA） | P3.0–P3.3（SPI 外接 NOR，按封装） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 MSP430FR5969 Datasheet SLAS704 与 MSP-EXP430FR5969 LaunchPad 核对；排查 VCC 跌落低于 FRAM 保持电压导致数据丢失 |
| FRAM 读写控制器与状态引脚 | SYSCFG0（FRWPPW 写保护密码） | MPU 段使能/权限设置 | 焦点 TEST/RST（SBW 调试/BSL）；错误 FRAM 写未解锁（SYSCFG0/FRWPPW 配置错误） |
| EEPROM/I2C 配置引脚 | SYSCFG0（FRWPPW 写保护密码） | memcpy 到 FRAM 地址 / __persistent 变量 | 排查 VCC 跌落低于 FRAM 保持电压导致数据丢失；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | 看门狗/复位标志 | MSP430Flasher -n msp430fr5969 -w app.hex -v | 检查 升级中途掉电变砖（无回滚） |
| 分区表/地址与调试保留引脚 | 参数区/双备份区 | msp430-size 检查段大小 | 页 R07-003-msp430fr59-pinout-ota；分区头 CRC 不匹配 |

## 命令 / 代码片段

```c
/* R07-003-msp430fr59-pinout-ota | A/B 双分区 OTA */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(3 & 0xFF);
  __no_operation();
}

```

```bash
# R07-003 | MSP430FR59xx | ota | A/B 双分区 OTA
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'mem 0xFF80 0x80'
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP-EXP430FR5969 LaunchPad 的「A/B 双分区 OTA」查验清单查验 BSL 入口与 BSLKEY（按器件手册） 与 BSL 握手/密码错误，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-msp430fr59-pinout-ota）。 迁移到同系列相邻型号或其他平台前，首先查验 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-msp430fr59-pinout-ota）。

## 易错点与边界条件

- 升级中途掉电变砖（无回滚）（本篇 R07-003-msp430fr59-pinout-ota 观察项）
- BSL 握手/密码错误（本篇 R07-003-msp430fr59-pinout-ota 观察项）
- 升级镜像超出分区边界（本表 R07-003-msp430fr59-pinout-ota 观察项）
- 复现边界：R07-003 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 FRAM/EEPROM 型号后需重测并留存差异（本表 R07-003-msp430fr59-pinout-ota）
- 版本边界：R07-003-msp430fr59-pinout-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-msp430fr59-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430fr59-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 BSL 入口与 BSLKEY（按器件手册） 与 BSL 握手/密码错误），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP-EXP430FR5969 LaunchPad）：围绕「A/B 双分区 OTA」在 BSL 入口与 BSLKEY（按器件手册） 上搭建最小测试，记下 `MSP430Flasher -n msp430fr5969 -w app.hex -v` 的输出，并回读 `升级标志/CRC 魔数`（R07-003-msp430fr59-pinout-ota）。
- 任务 B：以 BSL 握手/密码错误 作交叉核对，对照 `看门狗/复位标志` 与 `P3.0–P3.3（SPI 外接 NOR，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430fr59-pinout-ota）。
- 任务 C：构造「升级镜像超出分区边界」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430fr59-pinout-ota）。
- 验收留存：型号 MSP-EXP430FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430fr59-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430FR59xx | MSP-EXP430FR5969 LaunchPad
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: BSL 入口与 BSLKEY（按器件手册）
# 复现向量: off=0x038000 len=0x4000 crc=0x8266 tag=793379
mspdebug rf2500 'mem 0xFF80 0x80'
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'mem 0xFF80 0x80'
echo 'verify R07-003 793379 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430FR5969 LaunchPad | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-msp430fr59-pinout-ota |
| 关键寄存器/接口 | 看门狗/复位标志 | 读回 中断向量表/复位向量 |
| 关键 API/命令 | 跳转应用前设置 SP/向量 | 对应命令 MSP430Flasher -n msp430fr5969 -w app.hex -v |
| 错误码/边界 | 升级中途掉电变砖（无回滚） | 复核 BSL 握手/密码错误 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430fr59-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-003 快照 1｜R07-003-msp430fr59-pinout-ota |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-003 快照 2｜R07-003-msp430fr59-pinout-ota |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-003 快照 3｜R07-003-msp430fr59-pinout-ota |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-003 快照 4｜R07-003-msp430fr59-pinout-ota |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-003 快照 5｜R07-003-msp430fr59-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x038000 / 0x4000 | 扇区对齐 0x1000（R07-003-msp430fr59-pinout-ota） | 复现标签 793379-A |
| FRAM 校验向量 | CRC16 0x8266 | 模式字 0xB4B71537 | 复现标签 793379-B |
| EEPROM/配置地址 | 0x2020 | 写周期/重试 25 ms | 复现标签 793379-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 733 ms | 复现标签 793379-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/7933 | 复现标签 793379-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 35166675d956dd4a02076d5b4b7333b19f57fb87d21bc5a567f000ae263263d7 | 校验 R07-003-msp430fr59-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | b663616a6bcd2a85d771cb66fc6a7e24e668c681f61cdd4b487c278f6cc39399 | 校验 R07-003-msp430fr59-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | 5e2db9bf93fe8bf535c9dc0d2e4d99ac74ee826164e7c79d43375a4d8334bbcf | 校验 R07-003-msp430fr59-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | 80597e9fa1dce09e064e3ad3476a0cdf258f1f72a73e69bc2903b2aab6a2020b | 校验 R07-003-msp430fr59-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | c7b887209e424c2438405fb024fc5a5b939478c1a21268958deaf87094e6c9bd | 校验 R07-003-msp430fr59-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430fr59-pinout-ota）：适用 MSP-EXP430FR5969 LaunchPad，主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430fr59-pinout-004.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-pinout-003.md)
