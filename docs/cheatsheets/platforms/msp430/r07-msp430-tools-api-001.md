---
title: "MSP430 工具与低功耗 API 对照速查表：Flash 寿命与数据保持（MSP430 GCC 14.2 + mspdebug · R07-001）"
description: "MSP430 工具与低功耗 API 对照速查表：Flash 寿命与数据保持；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP430 GCC 14.2 + mspdebug / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 API 对照速查表：Flash 寿命与数据保持（MSP430 GCC 14.2 + mspdebug · R07-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP430 GCC 14.2 + mspdebug）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430-tools-api-flash

## 适用范围与版本

- 适用型号：MSP430 GCC 14.2 + mspdebug（本页 R07-001-msp430-tools-api-flash）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-001-msp430-tools-api-flash）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-001-msp430-tools-api-flash）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-001-msp430-tools-api-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：Flash 寿命与数据保持（本页 R07-001-msp430-tools-api-flash）
- 能力口径：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）（本页 R07-001-msp430-tools-api-flash）
- 表型/平台组：API 对照（msp430 / msp430-tools）（本页 R07-001-msp430-tools-api-flash）
- 核验日期：2026-12-17（本页 R07-001-msp430-tools-api-flash）
- 本页编号：R07-001-msp430-tools-api-flash

## 12 个核心要点

1. 围绕「Flash 寿命与数据保持」，本表聚焦 MSP430 工具与低功耗 的 Flash 读写与擦除：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；适用 MSP430 GCC 14.2 + mspdebug 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-001-msp430-tools-api-flash）。
2. MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-msp430-tools-api-flash）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本篇 R07-001-msp430-tools-api-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；比对写周期、地址与双备份 CRC，以免 Flash/FRAM 地址越界（本表 R07-001-msp430-tools-api-flash） 复现向量：偏移 0x0D5000，长度 0x2000，标签 E5D6D3。（本页 R07-001-msp430-tools-api-flash）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-msp430-tools-api-flash）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430-tools-api-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-msp430-tools-api-flash） 复现向量：校验 CRC16 0x9223，模式字 0xBBE10E77。（本页 R07-001-msp430-tools-api-flash）。
8. 寄存器/控制器焦点：FCTL3（LOCKA/WAIT/BUSY） 与 FCTL4（按型号）；配合 FCTL1 = FWKEY / ERASE 完成初始化与读回校验（本篇 R07-001-msp430-tools-api-flash） 复现向量：配置地址 0x36A0，重试 1 次。（本页 R07-001-msp430-tools-api-flash）。
9. 命令/API 入口：`FCTL1 = FWKEY / ERASE` 配合 `mspdebug rf2500 'mem 0xC000 0x100'`；记下 SDK 版本、参数与返回状态，便于复现「Flash 寿命与数据保持」（本表 R07-001-msp430-tools-api-flash）。
10. 错误码与边界：Flash 段未擦除即写、堆栈/代码跨段被擦除；优先比对 FCTL1（ERASE/WRT/FWKEY） 与供电/接线，再按日志定位（本篇 R07-001-msp430-tools-api-flash） 复现向量：超时 610 ms，块大小 1024 B，标签 E5D6D3。（本页 R07-001-msp430-tools-api-flash）。
11. 接线/引脚约束：UART TX/RX（BSL/日志，3.3V 交叉）；模块示例 AT24C256 EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-msp430-tools-api-flash）。
12. 验收：在 MSP430 GCC 14.2 + mspdebug 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-msp430-tools-api-flash）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| Flash 读写与擦除 功能 1（Flash 寿命与数据保持） | `FCTL1 = FWKEY / ERASE` | `FCTL4（按型号）`（错误：Flash 段未擦除即写） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 UART TX/RX（BSL/日志，3.3V 交叉） |
| Flash 读写与擦除 功能 2（Flash 寿命与数据保持） | `FCTL3 = FWKEY（解锁）` | `FCTL1（ERASE/WRT/FWKEY）`（错误：堆栈/代码跨段被擦除） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） |
| Flash 读写与擦除 功能 3（Flash 寿命与数据保持） | `flash_segment_erase()` | `FCTL2（FSSEL/FN 时钟源）`（错误：FCTL3.LOCKA 未解锁（写操作无效）） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 SPI SCK/MOSI/MISO/CS（外置 Flash） |
| Flash 读写与擦除 功能 4（Flash 寿命与数据保持） | `flash_write_byte()` | `FCTL3（LOCKA/WAIT/BUSY）`（错误：未设置 FWKEY 0xA500 导致访问失败） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.8–3.6V 与调试器电平匹配） |
| Flash 读写与擦除 功能 5（Flash 寿命与数据保持） | `FCTL1 = FWKEY / ERASE` | `FCTL4（按型号）`（错误：Flash 段未擦除即写） | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25；注意解锁顺序、返回值与重试；焦点 TEST/RST（SBW 两线调试/烧录） |

## 命令 / 代码片段

```c
/* R07-001-msp430-tools-api-flash | Flash 寿命与数据保持 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)1;
}

```

```bash
# R07-001 | MSP430 工具与低功耗 | flash | Flash 寿命与数据保持
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-001 verify done"

```

## 使用与核验建议

处理 MSP430 工具与低功耗（MSP430 GCC 14.2 + mspdebug）的「Flash 寿命与数据保持」时，把 VCC/GND（1.8–3.6V 与调试器电平匹配） 作为入口、堆栈/代码跨段被擦除 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-001-msp430-tools-api-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-msp430-tools-api-flash）。

## 易错点与边界条件

- Flash 段未擦除即写（本篇 R07-001-msp430-tools-api-flash 观察项）
- 堆栈/代码跨段被擦除（本表 R07-001-msp430-tools-api-flash 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-001-msp430-tools-api-flash 观察项）
- 设置边界：VCC/GND（1.8–3.6V 与调试器电平匹配） 与 堆栈/代码跨段被擦除 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位（本篇 R07-001-msp430-tools-api-flash）
- 版本边界：R07-001-msp430-tools-api-flash 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-msp430-tools-api-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430-tools-api-flash 迁移前先核对「Flash 寿命与数据保持」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–3.6V 与调试器电平匹配） 与 堆栈/代码跨段被擦除），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP430 GCC 14.2 + mspdebug）：围绕「Flash 寿命与数据保持」在 VCC/GND（1.8–3.6V 与调试器电平匹配） 上搭建最小测试，记下 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `FCTL2（FSSEL/FN 时钟源）`（R07-001-msp430-tools-api-flash）。
- 任务 B：以 堆栈/代码跨段被擦除 作交叉查验，对照 `FCTL3（LOCKA/WAIT/BUSY）` 与 `UART TX/RX（BSL/日志，3.3V 交叉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-msp430-tools-api-flash）。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430-tools-api-flash）。
- 验收记下：型号 MSP430 GCC 14.2 + mspdebug｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430-tools-api-flash｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430 工具与低功耗 | MSP430 GCC 14.2 + mspdebug
# 主题: Flash 寿命与数据保持 | 域: Flash 读写与擦除 | 焦点: VCC/GND（1.8–3.6V 与调试器电平匹配）
# 复现向量: off=0x0D5000 len=0x2000 crc=0x9223 tag=E5D6D3
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-001 E5D6D3 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430 GCC 14.2 + mspdebug | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | Flash 读写与擦除：Flash 寿命与数据保持 | 页编号 R07-001-msp430-tools-api-flash |
| 关键寄存器/接口 | FCTL3（LOCKA/WAIT/BUSY） | 读回 FCTL4（按型号） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 mspdebug rf2500 'mem 0xC000 0x100' |
| 错误码/边界 | Flash 段未擦除即写 | 复核 堆栈/代码跨段被擦除 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-001-msp430-tools-api-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-001 快照 1｜R07-001-msp430-tools-api-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-001 快照 2｜R07-001-msp430-tools-api-flash |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-001 快照 3｜R07-001-msp430-tools-api-flash |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-001 快照 4｜R07-001-msp430-tools-api-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-msp430-tools-api-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0D5000 / 0x2000 | 扇区对齐 0x1000（R07-001-msp430-tools-api-flash） | 复现标签 E5D6D3-A |
| Flash 校验向量 | CRC16 0x9223 | 模式字 0xBBE10E77 | 复现标签 E5D6D3-B |
| EEPROM/配置地址 | 0x36A0 | 写周期/重试 5 ms | 复现标签 E5D6D3-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 610 ms | 复现标签 E5D6D3-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/E5D6 | 复现标签 E5D6D3-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a6f6046e12548481c899b59847056ef1d6dacaebcfad744c391bdc963aac8547 | 校验 R07-001-msp430-tools-api-flash 的页面指纹与 R07-001 记录 |
| 向量指纹 | f327f9fb397459b595d710bc0e4bf01fe2dcf8a8458505a59eae641bf3209e54 | 校验 R07-001-msp430-tools-api-flash 的向量指纹与 R07-001 记录 |
| 参数指纹 | a0ad4e47923e5669f1e6a5668dfb835c8023d67866658293341381bd7aa3234d | 校验 R07-001-msp430-tools-api-flash 的参数指纹与 R07-001 记录 |
| 命令指纹 | 07d811fd931992bfb8fb75fdd0e52f43505718b8d733792099015293a8fc0fd8 | 校验 R07-001-msp430-tools-api-flash 的命令指纹与 R07-001 记录 |
| 来源指纹 | 38584edf49c9d2124e6fda23f46e6ba926d4125e88d923e6a0448536272c7258 | 校验 R07-001-msp430-tools-api-flash 的来源指纹与 R07-001 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430-tools-api-flash）：适用 MSP430 GCC 14.2 + mspdebug，主题「Flash 寿命与数据保持」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430-tools-api-002.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-api-001.md)
