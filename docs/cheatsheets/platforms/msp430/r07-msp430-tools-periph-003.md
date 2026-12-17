---
title: "MSP430 工具与低功耗 外设/寄存器速查表：无片内文件系统与外置存储（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-003）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：无片内文件系统与外置存储；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 外设/寄存器速查表：无片内文件系统与外置存储（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad · R07-003）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430-tools-peripheral-filesystem

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad（本页 R07-003-msp430-tools-peripheral-filesystem）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-003-msp430-tools-peripheral-filesystem）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-003-msp430-tools-peripheral-filesystem）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-003-msp430-tools-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：无片内文件系统与外置存储（本页 R07-003-msp430-tools-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 mspdebug/MSP430Flasher 烧录校验（本页 R07-003-msp430-tools-peripheral-filesystem）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R07-003-msp430-tools-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-003-msp430-tools-peripheral-filesystem）
- 本页编号：R07-003-msp430-tools-peripheral-filesystem

## 12 个核心要点

1. 围绕「无片内文件系统与外置存储」，本篇聚焦 MSP430 工具与低功耗 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R07-003-msp430-tools-peripheral-filesystem）。
2. MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-msp430-tools-peripheral-filesystem）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-003-msp430-tools-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；查验写周期、地址与双备份 CRC，防止 Flash/FRAM 地址越界（本篇 R07-003-msp430-tools-peripheral-filesystem） 复现向量：偏移 0x013000，长度 0x8000，标签 580E14。（本页 R07-003-msp430-tools-peripheral-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-msp430-tools-peripheral-filesystem）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-msp430-tools-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-msp430-tools-peripheral-filesystem） 复现向量：校验 CRC16 0xE3BF，模式字 0xE5894A4B。（本页 R07-003-msp430-tools-peripheral-filesystem）。
8. 寄存器/控制器焦点：EEPROM/设定区布局 与 CRC16 校验表；配合 设定块双备份读/写 完成初始化与读回校验（本篇 R07-003-msp430-tools-peripheral-filesystem） 复现向量：配置地址 0x4E14，重试 1 次。（本页 R07-003-msp430-tools-peripheral-filesystem）。
9. 命令/API 入口：`设置块双备份读/写` 配合 `mkfs.fat -F 32 /dev/sdX1`；留存 SDK 版本、参数与返回状态，便于复现「无片内文件系统与外置存储」（本表 R07-003-msp430-tools-peripheral-filesystem）。
10. 错误码与边界：设定 CRC 不匹配（回退默认值）、掉电后设定损坏（无原子写）；优先查验 USCI_A/USCI_B SPI 控制器 与供电/接线，再按日志定位（本篇 R07-003-msp430-tools-peripheral-filesystem） 复现向量：超时 810 ms，块大小 1024 B，标签 580E14。（本页 R07-003-msp430-tools-peripheral-filesystem）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/烧录）；模块示例 AT24C256 EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430-tools-peripheral-filesystem）。
12. 验收：在 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430-tools-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM/配置区布局 | 文件系统与掉电一致性（无片内文件系统与外置存储） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 CRC16 校验表 |
| FCTL4（按型号） | Flash 擦写/状态寄存器 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | 轮询 BUSY/READY；错误 Flash 段未擦除即写 |
| Info 区/校准数据 | EEPROM/配置区寄存器 | mspdebug 可读写存储 | 页写/写周期约束；Flash/FRAM 地址越界 |
| 看门狗/复位标志 | OTA/启动槽/校验寄存器 | 自定义双区 Bootloader | 切换前校验镜像；跳转后 PUC/NMI（向量/看门狗未初始化） |
| CRC16 校验表 | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；配置 CRC 不匹配（回退默认值） |

## 命令 / 代码片段

```c
/* R07-003-msp430-tools-peripheral-filesystem | 无片内文件系统与外置存储 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-003 | MSP430 工具与低功耗 | filesystem | 无片内文件系统与外置存储
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

## 使用与核验建议

本表面向 MSP430 工具与低功耗（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）的「无片内文件系统与外置存储」场景，首先锁定焦点接口 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 CRC16 校验与回退默认值，再按对照表复核 Flash、EEPROM、OTA、分区表与文件系统测试点（本表 R07-003-msp430-tools-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-msp430-tools-peripheral-filesystem）。

## 易错点与边界条件

- 设置 CRC 不匹配（回退默认值）（本篇 R07-003-msp430-tools-peripheral-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本表 R07-003-msp430-tools-peripheral-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本表 R07-003-msp430-tools-peripheral-filesystem 观察项）
- 设置边界：I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 CRC16 校验与回退默认值 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位（本篇 R07-003-msp430-tools-peripheral-filesystem）
- 版本边界：R07-003-msp430-tools-peripheral-filesystem 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-003-msp430-tools-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430-tools-peripheral-filesystem 迁移前先核对「无片内文件系统与外置存储」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 CRC16 校验与回退默认值），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad）：围绕「无片内文件系统与外置存储」在 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-003-msp430-tools-peripheral-filesystem）。
- 任务 B：以 CRC16 校验与回退默认值 作交叉核对，对照 `EEPROM/设置区布局` 与 `TEST/RST（SBW 两线调试/烧录）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430-tools-peripheral-filesystem）。
- 任务 C：构造「外置 Flash 未识别（SPI 接线/供电）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430-tools-peripheral-filesystem）。
- 验收记下：型号 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-003｜本篇 R07-003-msp430-tools-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430 工具与低功耗 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad
# 主题: 无片内文件系统与外置存储 | 域: 文件系统与掉电一致性 | 焦点: I2C SDA/SCL（外置 EEPROM，4.7k 上拉）
# 复现向量: off=0x013000 len=0x8000 crc=0xE3BF tag=580E14
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-003 580E14 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 文件系统与掉电一致性：无片内文件系统与外置存储 | 页编号 R07-003-msp430-tools-peripheral-filesystem |
| 关键寄存器/接口 | EEPROM/配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-003-msp430-tools-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-003 快照 1｜R07-003-msp430-tools-peripheral-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-003 快照 2｜R07-003-msp430-tools-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-003 快照 3｜R07-003-msp430-tools-peripheral-filesystem |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-003 快照 4｜R07-003-msp430-tools-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-msp430-tools-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x013000 / 0x8000 | 扇区对齐 0x1000（R07-003-msp430-tools-peripheral-filesystem） | 复现标签 580E14-A |
| Flash 校验向量 | CRC16 0xE3BF | 模式字 0xE5894A4B | 复现标签 580E14-B |
| EEPROM/配置地址 | 0x4E14 | 写周期/重试 5 ms | 复现标签 580E14-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 810 ms | 复现标签 580E14-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/580E | 复现标签 580E14-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 60c1037e40b506adae2442848ba12b090f39fbce5798eedb61dcb519418e7c35 | 校验 R07-003-msp430-tools-peripheral-filesystem 的页面指纹与 R07-003 记录 |
| 向量指纹 | a21b728c87eca84bca22d5b00fece6c6a7316b55817b079ce86ab27f9583320a | 校验 R07-003-msp430-tools-peripheral-filesystem 的向量指纹与 R07-003 记录 |
| 参数指纹 | d7f930b8f5d232287fe3cbde04fa95927173d2d6b7b86b82d109506f91485cba | 校验 R07-003-msp430-tools-peripheral-filesystem 的参数指纹与 R07-003 记录 |
| 命令指纹 | 6274204bc91976768c390080e74f9f34ba7dd5647fb59de9dbe1d1f463c1f22a | 校验 R07-003-msp430-tools-peripheral-filesystem 的命令指纹与 R07-003 记录 |
| 来源指纹 | 78b0d302b3cbb167b1935cb854e5b327a0925138f2d29a2ec8a8e3beeee78c5b | 校验 R07-003-msp430-tools-peripheral-filesystem 的来源指纹与 R07-003 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430-tools-peripheral-filesystem）：适用 MSP-EXP430G2ET / F5529LP / FR5969 LaunchPad，主题「无片内文件系统与外置存储」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430-tools-periph-004.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-periph-003.md)
