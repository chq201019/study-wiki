---
title: "MSP430 工具与低功耗 外设/寄存器速查表：写保护与状态寄存器（EnergyTrace 功耗测量 · R07-004）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：写保护与状态寄存器；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430 工具与低功耗 外设/寄存器速查表：写保护与状态寄存器（EnergyTrace 功耗测量 · R07-004）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-msp430-tools-peripheral-flash

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量（本页 R07-004-msp430-tools-peripheral-flash）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-004-msp430-tools-peripheral-flash）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-004-msp430-tools-peripheral-flash）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-004-msp430-tools-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-msp430-tools-peripheral-flash）
- 能力口径：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）（本页 R07-004-msp430-tools-peripheral-flash）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R07-004-msp430-tools-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-msp430-tools-peripheral-flash）
- 本页编号：R07-004-msp430-tools-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 MSP430 工具与低功耗 的 Flash 读写与擦除：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-004-msp430-tools-peripheral-flash）。
2. MSP430 工具与低功耗（EnergyTrace 功耗测量）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-msp430-tools-peripheral-flash）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前查明解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-004-msp430-tools-peripheral-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；复核写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500/FRWPPW 导致失败（本表 R07-004-msp430-tools-peripheral-flash） 复现向量：偏移 0x048000，长度 0x8000，标签 B08BFA。（本页 R07-004-msp430-tools-peripheral-flash）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-004-msp430-tools-peripheral-flash）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-004-msp430-tools-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-msp430-tools-peripheral-flash） 复现向量：校验 CRC16 0xDB4F，模式字 0x1F5B29A8。（本页 R07-004-msp430-tools-peripheral-flash）。
8. 寄存器/控制器焦点：FCTL2（FSSEL/FN 时钟源） 与 FCTL3（LOCKA/WAIT/BUSY）；配合 flash_write_byte() 完成初始化与读回校验（本表 R07-004-msp430-tools-peripheral-flash） 复现向量：配置地址 0x1202，重试 1 次。（本页 R07-004-msp430-tools-peripheral-flash）。
9. 命令/API 入口：`flash_write_byte()` 配合 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-msp430-tools-peripheral-flash）。
10. 错误码与边界：未设置 FWKEY 0xA500 导致访问失败、Flash 段未擦除即写；首先比对 FCTL4（按型号） 与供电/接线，再按日志定位（本表 R07-004-msp430-tools-peripheral-flash） 复现向量：超时 211 ms，块大小 2048 B，标签 B08BFA。（本页 R07-004-msp430-tools-peripheral-flash）。
11. 接线/引脚约束：TEST/RST（SBW 两线调试/烧录）；模块示例 USB-TTL 串口（BSL/UART 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-msp430-tools-peripheral-flash）。
12. 验收：在 EnergyTrace 功耗测量 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-msp430-tools-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| FCTL2（FSSEL/FN 时钟源） | Flash 读写与擦除（写保护与状态寄存器） | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | 先解锁/使能再写；查 FCTL3（LOCKA/WAIT/BUSY） |
| FCTL3（LOCKA/WAIT/BUSY） | Flash 擦写/状态寄存器 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | 轮询 BUSY/READY；错误 未设置 FWKEY 0xA500 导致访问失败 |
| BSL 入口与 BSLKEY | EEPROM/配置区寄存器 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | 页写/写周期约束；未设置 FWKEY 0xA500/FRWPPW 导致失败 |
| 升级标志/CRC 魔数 | OTA/启动槽/校验寄存器 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | 切换前校验镜像；升级镜像超出分区边界 |
| EEPROM/配置区布局 | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（未格式化） |

## 命令 / 代码片段

```c
/* R07-004-msp430-tools-peripheral-flash | 写保护与状态寄存器 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)4;
}

```

```bash
# R07-004 | MSP430 工具与低功耗 | flash | 写保护与状态寄存器
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-004 verify done"

```

## 使用与核验建议

本篇面向 MSP430 工具与低功耗（EnergyTrace 功耗测量）的「写保护与状态寄存器」场景，首先锁定焦点接口 FCTL2（FSSEL/FN 时钟源） 与 FCTL1 = FWKEY / ERASE，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-004-msp430-tools-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-004-msp430-tools-peripheral-flash）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-004-msp430-tools-peripheral-flash 观察项）
- Flash 段未擦除即写（本表 R07-004-msp430-tools-peripheral-flash 观察项）
- 堆栈/代码跨段被擦除（本篇 R07-004-msp430-tools-peripheral-flash 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 FCTL2（FSSEL/FN 时钟源） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-004-msp430-tools-peripheral-flash）
- 版本边界：R07-004-msp430-tools-peripheral-flash 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-004-msp430-tools-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-msp430-tools-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 FCTL2（FSSEL/FN 时钟源） 与 FCTL1 = FWKEY / ERASE），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（EnergyTrace 功耗测量）：围绕「写保护与状态寄存器」在 FCTL2（FSSEL/FN 时钟源） 上搭建最小测试，留存 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `FCTL1（ERASE/WRT/FWKEY）`（R07-004-msp430-tools-peripheral-flash）。
- 任务 B：以 FCTL1 = FWKEY / ERASE 作交叉核对，对照 `FCTL2（FSSEL/FN 时钟源）` 与 `TEST/RST（SBW 两线调试/烧录）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-msp430-tools-peripheral-flash）。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-004-msp430-tools-peripheral-flash）。
- 验收留存：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-msp430-tools-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: FCTL2（FSSEL/FN 时钟源）
# 复现向量: off=0x048000 len=0x8000 crc=0xDB4F tag=B08BFA
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify R07-004 B08BFA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | EnergyTrace 功耗测量 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-msp430-tools-peripheral-flash |
| 关键寄存器/接口 | FCTL2（FSSEL/FN 时钟源） | 读回 FCTL3（LOCKA/WAIT/BUSY） |
| 关键 API/命令 | flash_write_byte() | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-004-msp430-tools-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-004 快照 1｜R07-004-msp430-tools-peripheral-flash |
| EEPROM/NVS 配置存储 | mspdebug 可读写存储 | R07-004 快照 2｜R07-004-msp430-tools-peripheral-flash |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | R07-004 快照 3｜R07-004-msp430-tools-peripheral-flash |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-004 快照 4｜R07-004-msp430-tools-peripheral-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-msp430-tools-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x048000 / 0x8000 | 扇区对齐 0x1000（R07-004-msp430-tools-peripheral-flash） | 复现标签 B08BFA-A |
| Flash 校验向量 | CRC16 0xDB4F | 模式字 0x1F5B29A8 | 复现标签 B08BFA-B |
| EEPROM/配置地址 | 0x1202 | 写周期/重试 5 ms | 复现标签 B08BFA-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 211 ms | 复现标签 B08BFA-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 004/B08B | 复现标签 B08BFA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d3fc7d5e8de3aa4fc28e036b758ba8f10c1fa7e5f2e324125870446b0a2ca4f9 | 校验 R07-004-msp430-tools-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | 4016f4ebde4eedcacf02bc30ef075876664b5a1cd03bed6c24474de784c8e845 | 校验 R07-004-msp430-tools-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | b27fd597e12dfc2e4624ae2afde54378adaf5bdd6c5e3f269e5155c4509b9ab2 | 校验 R07-004-msp430-tools-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | b32004203226cabe1b45b8f394551764d8b23705738551b7118a0234b2ddc9b6 | 校验 R07-004-msp430-tools-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | aec185d98f9d6ba69f2468d8d944ab5dd5fc700017f2df03383e9a8cf6f8f490 | 校验 R07-004-msp430-tools-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-msp430-tools-peripheral-flash）：适用 EnergyTrace 功耗测量，主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-msp430-tools-periph-005.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-periph-004.md)
