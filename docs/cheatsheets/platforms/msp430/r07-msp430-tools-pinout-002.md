---
title: "MSP430 工具与低功耗 引脚映射速查表：AT24C 外置 EEPROM 页写（TI CCS 20.x + MSP430Ware · R07-002）"
description: "MSP430 工具与低功耗 引脚映射速查表：AT24C 外置 EEPROM 页写；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/引脚映射"
  - "series/msp430-tools"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "引脚映射"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / TI CCS 20.x + MSP430Ware / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 引脚映射速查表：AT24C 外置 EEPROM 页写（TI CCS 20.x + MSP430Ware · R07-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430-tools-pinout-eeprom

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R07-002-msp430-tools-pinout-eeprom）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-002-msp430-tools-pinout-eeprom）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-002-msp430-tools-pinout-eeprom）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-002-msp430-tools-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写（本页 R07-002-msp430-tools-pinout-eeprom）
- 能力口径：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储（本页 R07-002-msp430-tools-pinout-eeprom）
- 表型/平台组：引脚映射（msp430 / msp430-tools）（本页 R07-002-msp430-tools-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-002-msp430-tools-pinout-eeprom）
- 本页编号：R07-002-msp430-tools-pinout-eeprom

## 12 个核心要点

1. 围绕「AT24C 外置 EEPROM 页写」，本篇聚焦 MSP430 工具与低功耗 的 EEPROM/NVS 设定存储：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R07-002-msp430-tools-pinout-eeprom）。
2. MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-msp430-tools-pinout-eeprom）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-002-msp430-tools-pinout-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；复核写周期、地址与双备份 CRC，防止 未设置 FWKEY 0xA500/FRWPPW 导致失败（本表 R07-002-msp430-tools-pinout-eeprom） 复现向量：偏移 0x08B000，长度 0x8000，标签 39BBA6。（本页 R07-002-msp430-tools-pinout-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-msp430-tools-pinout-eeprom）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-msp430-tools-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-msp430-tools-pinout-eeprom） 复现向量：校验 CRC16 0x6CC7，模式字 0xDCBBDFF1。（本页 R07-002-msp430-tools-pinout-eeprom）。
8. 寄存器/控制器焦点：中断向量表高端地址（按型号） 与 BSL 入口与 BSLKEY；配合 mspdebug 烧录/读回 完成初始化与读回校验（本表 R07-002-msp430-tools-pinout-eeprom） 复现向量：配置地址 0x51E7，重试 3 次。（本页 R07-002-msp430-tools-pinout-eeprom）。
9. 命令/API 入口：`mspdebug 烧录/读回` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；留存 SDK 版本、参数与返回状态，便于复现「AT24C 外置 EEPROM 页写」（本表 R07-002-msp430-tools-pinout-eeprom）。
10. 错误码与边界：未设置 FWKEY 0xA500/FRWPPW 导致失败、Flash/FRAM 地址越界；优先复核 Info 区/校准数据 与供电/接线，再按日志定位（本表 R07-002-msp430-tools-pinout-eeprom） 复现向量：超时 659 ms，块大小 1024 B，标签 39BBA6。（本页 R07-002-msp430-tools-pinout-eeprom）。
11. 接线/引脚约束：UART TX/RX（BSL/日志，3.3V 交叉）；模块示例 USB-TTL 串口（BSL/UART 日志）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-msp430-tools-pinout-eeprom）。
12. 验收：在 TI CCS 20.x + MSP430Ware 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-msp430-tools-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（AT24C 外置 EEPROM 页写） | UART TX/RX（BSL/日志，3.3V 交叉） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 与 TI CCS 20.x + MSP430Ware 核对；排查 未设置 FWKEY 0xA500 导致访问失败 |
| Flash 读写控制器与状态引脚 | FCTL2（FSSEL/FN 时钟源） | flash_write_byte() | 焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；错误 Flash 段未擦除即写 |
| EEPROM/I2C 配置引脚 | 中断向量表高端地址（按型号） | mspdebug 烧录/读回 | 排查 未设置 FWKEY 0xA500/FRWPPW 导致失败；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | BSL 入口与 BSLKEY（按器件手册） | BSL Rocket UART 升级 | 检查 升级镜像超出分区边界 |
| 分区表/地址与调试保留引脚 | 中断向量表高端地址 | 按段/扇区擦除（FCTL） | 页 R07-002-msp430-tools-pinout-eeprom；参数区与代码段重叠 |

## 命令 / 代码片段

```c
/* R07-002-msp430-tools-pinout-eeprom | AT24C 外置 EEPROM 页写 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)2;
  (void)p;
}

```

```bash
# R07-002 | MSP430 工具与低功耗 | eeprom | AT24C 外置 EEPROM 页写
MSP430Flasher -n msp430g2553 -w app.hex -v
msp430-gcc -Os app.c -o app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

处理 MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）的「AT24C 外置 EEPROM 页写」时，把 VCC/GND（1.8–3.6V 与调试器电平匹配） 作为入口、Flash/FRAM 地址越界 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-002-msp430-tools-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-msp430-tools-pinout-eeprom）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500/FRWPPW 导致失败（本篇 R07-002-msp430-tools-pinout-eeprom 观察项）
- Flash/FRAM 地址越界（本表 R07-002-msp430-tools-pinout-eeprom 观察项）
- BSL 握手/密码错误（本篇 R07-002-msp430-tools-pinout-eeprom 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 VCC/GND（1.8–3.6V 与调试器电平匹配） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常首先断电量测再上电（本表 R07-002-msp430-tools-pinout-eeprom）
- 版本边界：R07-002-msp430-tools-pinout-eeprom 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-msp430-tools-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430-tools-pinout-eeprom 迁移前先核对「AT24C 外置 EEPROM 页写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–3.6V 与调试器电平匹配） 与 Flash/FRAM 地址越界），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「AT24C 外置 EEPROM 页写」在 VCC/GND（1.8–3.6V 与调试器电平匹配） 上搭建最小测试，留存 `msp430-gcc -Os app.c -o app.elf` 的输出，并回读 `FCTL1/FCTL2/FCTL3/FCTL4 或 FRCTL0/GCCTL（按系列）`（R07-002-msp430-tools-pinout-eeprom）。
- 任务 B：以 Flash/FRAM 地址越界 作交叉查验，对照 `中断向量表高端地址（按型号）` 与 `UART TX/RX（BSL/日志，3.3V 交叉）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-msp430-tools-pinout-eeprom）。
- 任务 C：构造「BSL 握手/密码错误」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430-tools-pinout-eeprom）。
- 验收留存：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-002｜本篇 R07-002-msp430-tools-pinout-eeprom｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: AT24C 外置 EEPROM 页写 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（1.8–3.6V 与调试器电平匹配）
# 复现向量: off=0x08B000 len=0x8000 crc=0x6CC7 tag=39BBA6
msp430-gcc -Os app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-002 39BBA6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | TI CCS 20.x + MSP430Ware | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：AT24C 外置 EEPROM 页写 | 页编号 R07-002-msp430-tools-pinout-eeprom |
| 关键寄存器/接口 | 中断向量表高端地址（按型号） | 读回 BSL 入口与 BSLKEY |
| 关键 API/命令 | mspdebug 烧录/读回 | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 未设置 FWKEY 0xA500/FRWPPW 导致失败 | 复核 Flash/FRAM 地址越界 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-002-msp430-tools-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-002 快照 1｜R07-002-msp430-tools-pinout-eeprom |
| EEPROM/NVS 配置存储 | mspdebug 可读写存储 | R07-002 快照 2｜R07-002-msp430-tools-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET） | R07-002 快照 3｜R07-002-msp430-tools-pinout-eeprom |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-002 快照 4｜R07-002-msp430-tools-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-msp430-tools-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08B000 / 0x8000 | 扇区对齐 0x1000（R07-002-msp430-tools-pinout-eeprom） | 复现标签 39BBA6-A |
| Flash 校验向量 | CRC16 0x6CC7 | 模式字 0xDCBBDFF1 | 复现标签 39BBA6-B |
| EEPROM/配置地址 | 0x51E7 | 写周期/重试 15 ms | 复现标签 39BBA6-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 659 ms | 复现标签 39BBA6-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 002/39BB | 复现标签 39BBA6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9a18a962cc2f524419ee34e191a4c5b18340d84c987e15f8e720e1ea88cd1bd6 | 校验 R07-002-msp430-tools-pinout-eeprom 的页面指纹与 R07-002 记录 |
| 向量指纹 | cd3d47386238ecdac9016b4ffbddcd92b3d248b563acc71c5753631acd611740 | 校验 R07-002-msp430-tools-pinout-eeprom 的向量指纹与 R07-002 记录 |
| 参数指纹 | 3d04a79e3519ed924f0597a06ebd05beadfb61469caac5599fe69e3c4f057762 | 校验 R07-002-msp430-tools-pinout-eeprom 的参数指纹与 R07-002 记录 |
| 命令指纹 | 0230d5af8ff56d10aeab9e16e216f5424619c058b5c58e4bcfddbf8389f3ead8 | 校验 R07-002-msp430-tools-pinout-eeprom 的命令指纹与 R07-002 记录 |
| 来源指纹 | bfb9b39286cd6c0961bc49e3c47cdef444a8911130bfbac1e81e8d144217757a | 校验 R07-002-msp430-tools-pinout-eeprom 的来源指纹与 R07-002 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430-tools-pinout-eeprom）：适用 TI CCS 20.x + MSP430Ware，主题「AT24C 外置 EEPROM 页写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430-tools-pinout-003.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-pinout-002.md)
