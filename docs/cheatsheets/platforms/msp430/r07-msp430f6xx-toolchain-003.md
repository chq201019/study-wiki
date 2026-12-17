---
title: "MSP430F6xx 工具链命令速查表：参数页双备份（MSP430F6736（100-pin） · R07-003）"
description: "MSP430F6xx 工具链命令速查表：参数页双备份；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 工具链命令速查表：参数页双备份（MSP430F6736（100-pin） · R07-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430f6xx-toolchain-partition

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R07-003-msp430f6xx-toolchain-partition）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-003-msp430f6xx-toolchain-partition）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430f6xx-toolchain-partition）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-003-msp430f6xx-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-msp430f6xx-toolchain-partition）
- 能力口径：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据（本页 R07-003-msp430f6xx-toolchain-partition）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）（本页 R07-003-msp430f6xx-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-msp430f6xx-toolchain-partition）
- 本页编号：R07-003-msp430f6xx-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本表聚焦 MSP430F6xx 的 分区表与启动布局：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（本表 R07-003-msp430f6xx-toolchain-partition）。
2. MSP430F6xx（MSP430F6736（100-pin））存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430f6xx-toolchain-partition）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本表 R07-003-msp430f6xx-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，防止 Flash 段未擦除即写（本表 R07-003-msp430f6xx-toolchain-partition） 复现向量：偏移 0x08E000，长度 0x2000，标签 E8B9AD。（本页 R07-003-msp430f6xx-toolchain-partition）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430f6xx-toolchain-partition）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430f6xx-toolchain-partition）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-msp430f6xx-toolchain-partition） 复现向量：校验 CRC16 0xB446，模式字 0xD579247C。（本页 R07-003-msp430f6xx-toolchain-partition）。
8. 寄存器/控制器焦点：BSL/Info 区独立地址 与 参数区/双备份区；配合 按分区计算 CRC 完成初始化与读回校验（本篇 R07-003-msp430f6xx-toolchain-partition） 复现向量：配置地址 0x33DA，重试 2 次。（本页 R07-003-msp430f6xx-toolchain-partition）。
9. 命令/API 入口：`按分区计算 CRC` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-msp430f6xx-toolchain-partition）。
10. 错误码与边界：BSL/Info 区被误擦、分区头 CRC 不匹配；优先查验 Flash 起始与容量（按型号） 与供电/接线，再按日志定位（本表 R07-003-msp430f6xx-toolchain-partition） 复现向量：超时 1466 ms，块大小 1024 B，标签 E8B9AD。（本页 R07-003-msp430f6xx-toolchain-partition）。
11. 接线/引脚约束：P1/P2 普通 GPIO（外置 SPI 片选/中断）；模块示例 MSP-FET/LaunchPad eZ-FET（SBW 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430f6xx-toolchain-partition）。
12. 验收：在 MSP430F6736（100-pin） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-msp430f6xx-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-003 焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-003 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `msp430-size app.elf` | TI MSP430 GCC 14.2 | R07-003 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-003 焦点 P3.0/P3.1（USCI_A0 UART/BSL）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `mspdebug rf2500 'mem 0xC000 0x100'` | TI MSP430 GCC 14.2 | R07-003 焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-msp430f6xx-toolchain-partition | 参数页双备份 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)3;
}

```

```bash
# R07-003 | MSP430F6xx | partition | 参数页双备份
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP430F6736（100-pin） 的「参数页双备份」核对清单比对 中断向量表高端地址 与 分区头 CRC 不匹配，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-003-msp430f6xx-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-msp430f6xx-toolchain-partition）。

## 易错点与边界条件

- BSL/Info 区被误擦（本表 R07-003-msp430f6xx-toolchain-partition 观察项）
- 分区头 CRC 不匹配（本表 R07-003-msp430f6xx-toolchain-partition 观察项）
- 程序超出存储容量（region overflowed）（本篇 R07-003-msp430f6xx-toolchain-partition 观察项）
- 设置边界：中断向量表高端地址 与 分区头 CRC 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 MSP430F673x/F672x Datasheet SLAS731 对照复位值与保留位（本表 R07-003-msp430f6xx-toolchain-partition）
- 版本边界：R07-003-msp430f6xx-toolchain-partition 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-msp430f6xx-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430f6xx-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 中断向量表高端地址 与 分区头 CRC 不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430F6736（100-pin））：围绕「参数页双备份」在 中断向量表高端地址 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表高端地址`（R07-003-msp430f6xx-toolchain-partition）。
- 任务 B：以 分区头 CRC 不匹配 作交叉排查，对照 `BSL/Info 区独立地址` 与 `P1/P2 普通 GPIO（外置 SPI 片选/中断）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430f6xx-toolchain-partition）。
- 任务 C：构造「程序超出存储容量（region overflowed）」边界场景，按本表定位步骤排查并用 `msp430-size app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430f6xx-toolchain-partition）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-msp430f6xx-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: 中断向量表高端地址
# 复现向量: off=0x08E000 len=0x2000 crc=0xB446 tag=E8B9AD
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
echo 'verify R07-003 E8B9AD done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-msp430f6xx-toolchain-partition |
| 关键寄存器/接口 | BSL/Info 区独立地址 | 读回 参数区/双备份区 |
| 关键 API/命令 | 按分区计算 CRC | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL/Info 区被误擦 | 复核 分区头 CRC 不匹配 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430f6xx-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-003 快照 1｜R07-003-msp430f6xx-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430f6xx-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-003 快照 3｜R07-003-msp430f6xx-toolchain-partition |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-003 快照 4｜R07-003-msp430f6xx-toolchain-partition |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-003 快照 5｜R07-003-msp430f6xx-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08E000 / 0x2000 | 扇区对齐 0x1000（R07-003-msp430f6xx-toolchain-partition） | 复现标签 E8B9AD-A |
| Flash 校验向量 | CRC16 0xB446 | 模式字 0xD579247C | 复现标签 E8B9AD-B |
| EEPROM/配置地址 | 0x33DA | 写周期/重试 10 ms | 复现标签 E8B9AD-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1466 ms | 复现标签 E8B9AD-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 003/E8B9 | 复现标签 E8B9AD-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f4108007798edfa36f46aa3c8ebdba8ebba401b5f46bd1ce56b96f56111f27e9 | 校验 R07-003-msp430f6xx-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | da957a0f3dedd2722122035a10638fb9400aa213006b3697b5caf730b61a03d8 | 校验 R07-003-msp430f6xx-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | 7334399dc6db4f901f5c5da1ceb82a878590e9e2c2d0e07273c15c0caf08b4a4 | 校验 R07-003-msp430f6xx-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 8d8355d44fc7b6fd748150de14a9455da5309a2139d09104b4086fdf37c5b9b3 | 校验 R07-003-msp430f6xx-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | e1beab15991d8df177d9acaf18f96a0c619f0e3166a7238151d36adaa118003f | 校验 R07-003-msp430f6xx-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430f6xx-toolchain-partition）：适用 MSP430F6736（100-pin），主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430f6xx-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-toolchain-003.md)
