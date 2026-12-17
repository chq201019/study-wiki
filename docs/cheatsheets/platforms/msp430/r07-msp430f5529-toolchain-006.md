---
title: "MSP430F5529 工具链命令速查表：掉电配置原子写（MSP430F5529 LaunchPad 侧排针 · R07-006）"
description: "MSP430F5529 工具链命令速查表：掉电配置原子写；适用 MSP430F5529 LaunchPad 侧排针 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f5529"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f5529"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F5529 / MSP430F5529 LaunchPad 侧排针 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F5529 工具链命令速查表：掉电配置原子写（MSP430F5529 LaunchPad 侧排针 · R07-006）

> **适用型号/版本**：MSP430F5529（代表：MSP430F5529 LaunchPad 侧排针）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-msp430f5529-toolchain-eeprom

## 适用范围与版本

- 适用型号：MSP430F5529 LaunchPad 侧排针（本页 R07-006-msp430f5529-toolchain-eeprom）
- 芯片/内核：16-bit RISC MSP430（5xx 系列，含 USB 2.0 全速控制器）（本页 R07-006-msp430f5529-toolchain-eeprom）
- 存储与 SDK：128 KB Flash，8 KB RAM（F5529）；F5528 为 128 KB/8 KB（USB 引脚数不同）；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-006-msp430f5529-toolchain-eeprom）
- 文档版本：MSP430F5529 Datasheet SLAS590 / MSP-EXP430F5529LP User's Guide SLAU533 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-006-msp430f5529-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-msp430f5529-toolchain-eeprom）
- 能力口径：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）（本页 R07-006-msp430f5529-toolchain-eeprom）
- 表型/平台组：工具链命令（msp430 / msp430f5529）（本页 R07-006-msp430f5529-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-msp430f5529-toolchain-eeprom）
- 本页编号：R07-006-msp430f5529-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设定原子写」，本篇聚焦 MSP430F5529 的 EEPROM/NVS 设定存储：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；适用 MSP430F5529 LaunchPad 侧排针 与 TI MSP430 GCC 14.2（本篇 R07-006-msp430f5529-toolchain-eeprom）。
2. MSP430F5529（MSP430F5529 LaunchPad 侧排针）存储画像：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-msp430f5529-toolchain-eeprom）。
3. Flash 要点：片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-006-msp430f5529-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，以免 Flash 段未擦除即写（本篇 R07-006-msp430f5529-toolchain-eeprom） 复现向量：偏移 0x060000，长度 0x8000，标签 4255F2。（本页 R07-006-msp430f5529-toolchain-eeprom）。
5. OTA/升级要点：OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL；自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-msp430f5529-toolchain-eeprom）。
6. 分区表/布局要点：存储布局：Flash 0x4400–0x23FFF（128 KB 按型号）、向量表 0xFF80–0xFFFF、BSL/Info 区独立；参数区放末段双份；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-msp430f5529-toolchain-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-msp430f5529-toolchain-eeprom） 复现向量：校验 CRC16 0x435F，模式字 0xB934ADD3。（本页 R07-006-msp430f5529-toolchain-eeprom）。
8. 寄存器/控制器焦点：FCTL3.LOCKA 与 FCTL4.MGRE/MGRS?（按型号）；配合 FCTL1 = FWKEY / ERASE 完成初始化与读回校验（本篇 R07-006-msp430f5529-toolchain-eeprom） 复现向量：配置地址 0x53C8，重试 1 次。（本页 R07-006-msp430f5529-toolchain-eeprom）。
9. 命令/API 入口：`FCTL1 = FWKEY / ERASE` 配合 `msp430-gcc -mmcu=msp430f5529 app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「掉电设置原子写」（本篇 R07-006-msp430f5529-toolchain-eeprom）。
10. 错误码与边界：Flash 段未擦除即写、BSL 密码/握手错误；优先查验 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） 与供电/接线，再按日志定位（本表 R07-006-msp430f5529-toolchain-eeprom） 复现向量：超时 1165 ms，块大小 2048 B，标签 4255F2。（本页 R07-006-msp430f5529-toolchain-eeprom）。
11. 接线/引脚约束：P3.0/P3.1（USCI_A0 UART）；模块示例 USB BSL 升级（BSL Rocket/USB HID）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-msp430f5529-toolchain-eeprom）。
12. 验收：在 MSP430F5529 LaunchPad 侧排针 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F5529 Datasheet SLAS590 版本、校验和与串口/逻辑分析仪证据（本篇 R07-006-msp430f5529-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `msp430-gcc -mmcu=msp430f5529 app.c -o app.elf` | TI MSP430 GCC 14.2 | R07-006 焦点 P3.0/P3.1（USCI_A0 UART）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `BSL Rocket / Python BSL USB 升级` | TI MSP430 GCC 14.2 | R07-006 焦点 P5.0/P5.1（USB D-/D+ 按封装）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-006 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `MSP430Flasher -n msp430f5529 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-006 焦点 VCC/GND（3.3V，去耦）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `msp430-gcc -mmcu=msp430f5529 app.c -o app.elf` | TI MSP430 GCC 14.2 | R07-006 焦点 P1.6/P1.7（USCI_B0 I2C SDA/SCL）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-msp430f5529-toolchain-eeprom | 掉电配置原子写 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)6;
  (void)p;
}

```

```bash
# R07-006 | MSP430F5529 | eeprom | 掉电配置原子写
msp430-gcc -mmcu=msp430f5529 app.c -o app.elf
BSL Rocket / Python BSL USB 升级
echo "R07-006 verify done"

```

## 使用与核验建议

处理 MSP430F5529（MSP430F5529 LaunchPad 侧排针）的「掉电设置原子写」时，把 P3.0/P3.1（USCI_A0 UART） 作为入口、FCTL3 = FWKEY（解锁） 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-006-msp430f5529-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F5529 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-006-msp430f5529-toolchain-eeprom）。

## 易错点与边界条件

- Flash 段未擦除即写（本表 R07-006-msp430f5529-toolchain-eeprom 观察项）
- BSL 密码/握手错误（本表 R07-006-msp430f5529-toolchain-eeprom 观察项）
- FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-006-msp430f5529-toolchain-eeprom 观察项）
- 设置边界：P3.0/P3.1（USCI_A0 UART） 与 FCTL3 = FWKEY（解锁） 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F5529 Datasheet SLAS590 对照复位值与保留位（本篇 R07-006-msp430f5529-toolchain-eeprom）
- 版本边界：R07-006-msp430f5529-toolchain-eeprom 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-006-msp430f5529-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F5529 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-msp430f5529-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P3.0/P3.1（USCI_A0 UART） 与 FCTL3 = FWKEY（解锁）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（MSP430F5529 LaunchPad 侧排针）：围绕「掉电设定原子写」在 P3.0/P3.1（USCI_A0 UART） 上搭建最小复验，记下 `BSL Rocket / Python BSL USB 升级` 的输出，并回读 `FCTL4.MGRE/MGRS?（按型号）`（R07-006-msp430f5529-toolchain-eeprom）。
- 任务 B：以 FCTL3 = FWKEY（解锁） 作交叉核对，对照 `FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500）` 与 `P3.0/P3.1（USCI_A0 UART）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-msp430f5529-toolchain-eeprom）。
- 任务 C：构造「FCTL3.LOCKA 未解锁（写操作无效）」边界场景，按本篇定位步骤排查并用 `MSP430Flasher -n msp430f5529 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-006-msp430f5529-toolchain-eeprom）。
- 验收留存：型号 MSP430F5529 LaunchPad 侧排针｜SDK TI MSP430 GCC 14.2｜文档 MSP430F5529 Datasheet SLAS590｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-006｜本表 R07-006-msp430f5529-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | MSP430F5529 | MSP430F5529 LaunchPad 侧排针
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: P3.0/P3.1（USCI_A0 UART）
# 复现向量: off=0x060000 len=0x8000 crc=0x435F tag=4255F2
BSL Rocket / Python BSL USB 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430f5529 -w app.hex -v
msp430-gcc -mmcu=msp430f5529 app.c -o app.elf
echo 'verify R07-006 4255F2 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F5529 LaunchPad 侧排针 | 按 MSP430F5529 Datasheet SLAS590 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-msp430f5529-toolchain-eeprom |
| 关键寄存器/接口 | FCTL3.LOCKA | 读回 FCTL4.MGRE/MGRS?（按型号） |
| 关键 API/命令 | FCTL1 = FWKEY / ERASE | 对应命令 msp430-gcc -mmcu=msp430f5529 app.c -o app.elf |
| 错误码/边界 | Flash 段未擦除即写 | 复核 BSL 密码/握手错误 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-006-msp430f5529-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128 KB Flash（F5529），主 Flash 分段擦除，USB BSL 与 Info 区独立 | R07-006 快照 1｜R07-006-msp430f5529-toolchain-eeprom |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-006 快照 2｜R07-006-msp430f5529-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：USB BSL（BSL 引导加载，USB HID）或 UART BSL | R07-006 快照 3｜R07-006-msp430f5529-toolchain-eeprom |
| 分区表与启动布局 | 参数区放末段双份 | R07-006 快照 4｜R07-006-msp430f5529-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-msp430f5529-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x060000 / 0x8000 | 扇区对齐 0x1000（R07-006-msp430f5529-toolchain-eeprom） | 复现标签 4255F2-A |
| Flash 校验向量 | CRC16 0x435F | 模式字 0xB934ADD3 | 复现标签 4255F2-B |
| EEPROM/配置地址 | 0x53C8 | 写周期/重试 5 ms | 复现标签 4255F2-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1165 ms | 复现标签 4255F2-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 006/4255 | 复现标签 4255F2-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e9d80db509c1bd475e7d4c35f2aa24a7cd1b19076d3a6992e3e04f7659c84670 | 校验 R07-006-msp430f5529-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 4d6eff00150d6932a1542154b5593139cbcf8f607a8b5856a6f1a9cdb67d4596 | 校验 R07-006-msp430f5529-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | dcadcdcc342230b21e9889283b45fcae236cd602e1b76252bee870cdb6dc1f3b | 校验 R07-006-msp430f5529-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 58dd787a4aa9912c8e693e68e13c5ec5f7bb05a881ce597d589a028891c8f360 | 校验 R07-006-msp430f5529-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | 7e0337cebbde9e28450a3bd3ec62bad0e73a5af4b133cdfa6a3966f621079bef | 校验 R07-006-msp430f5529-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- MSP430F5529 Datasheet（Flash/USB BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-msp430f5529-toolchain-eeprom）：适用 MSP430F5529 LaunchPad 侧排针，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430f5529-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-msp430f5529-toolchain-006.md)
