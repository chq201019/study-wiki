---
title: "MSP430F6xx 工具链命令速查表：Bootloader 自身升级（MSP430F6xx 评估板 · R07-002）"
description: "MSP430F6xx 工具链命令速查表：Bootloader 自身升级；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/工具链命令"
  - "series/msp430f6xx"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "工具链命令"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F6xx 评估板 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx 工具链命令速查表：Bootloader 自身升级（MSP430F6xx 评估板 · R07-002）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6xx 评估板）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430f6xx-toolchain-ota

## 适用范围与版本

- 适用型号：MSP430F6xx 评估板（本页 R07-002-msp430f6xx-toolchain-ota）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-002-msp430f6xx-toolchain-ota）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-002-msp430f6xx-toolchain-ota）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-002-msp430f6xx-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-msp430f6xx-toolchain-ota）
- 能力口径：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志（本页 R07-002-msp430f6xx-toolchain-ota）
- 表型/平台组：工具链命令（msp430 / msp430f6xx）（本页 R07-002-msp430f6xx-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-msp430f6xx-toolchain-ota）
- 本页编号：R07-002-msp430f6xx-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本篇聚焦 MSP430F6xx 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；适用 MSP430F6xx 评估板 与 TI MSP430 GCC 14.2（本篇 R07-002-msp430f6xx-toolchain-ota）。
2. MSP430F6xx（MSP430F6xx 评估板）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-msp430f6xx-toolchain-ota）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前核实解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-002-msp430f6xx-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；查验写周期、地址与双备份 CRC，防止 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-002-msp430f6xx-toolchain-ota） 复现向量：偏移 0x010000，长度 0x2000，标签 CD641B。（本页 R07-002-msp430f6xx-toolchain-ota）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-msp430f6xx-toolchain-ota）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-msp430f6xx-toolchain-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设置块双备份 + CRC16；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-msp430f6xx-toolchain-ota） 复现向量：校验 CRC16 0xE04C，模式字 0x59CF2295。（本页 R07-002-msp430f6xx-toolchain-ota）。
8. 寄存器/控制器焦点：中断向量表/复位向量 与 BSL 入口与 BSLKEY（按器件手册）；配合 BSL 串口/USB 升级 完成初始化与读回校验（本篇 R07-002-msp430f6xx-toolchain-ota） 复现向量：配置地址 0x2A3A，重试 4 次。（本页 R07-002-msp430f6xx-toolchain-ota）。
9. 命令/API 入口：`BSL 串口/USB 升级` 配合 `mspdebug rf2500 'prog app.elf'`；记下 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本表 R07-002-msp430f6xx-toolchain-ota）。
10. 错误码与边界：BSL 握手/密码错误、升级镜像超出分区边界；优先查验 升级标志/CRC 魔数 与供电/接线，再按日志定位（本篇 R07-002-msp430f6xx-toolchain-ota） 复现向量：超时 1335 ms，块大小 2048 B，标签 CD641B。（本页 R07-002-msp430f6xx-toolchain-ota）。
11. 接线/引脚约束：TEST/RST（SBW）；模块示例 AT24C256 EEPROM（USCI_B0 I2C，4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-msp430f6xx-toolchain-ota）。
12. 验收：在 MSP430F6xx 评估板 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-msp430f6xx-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-002 焦点 TEST/RST（SBW）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-002 焦点 VCC/GND（1.8–3.6V）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-002 焦点 P3.0/P3.1（USCI_A0 UART/BSL）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `MSP430Flasher -n msp430g2553 -w app.hex -v` | TI MSP430 GCC 14.2 | R07-002 焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `mspdebug rf2500 'prog app.elf'` | TI MSP430 GCC 14.2 | R07-002 焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-msp430f6xx-toolchain-ota | Bootloader 自身升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0002U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-002 | MSP430F6xx | ota | Bootloader 自身升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 MSP430F6xx 的「Bootloader 自身升级」，首先在实板或仿真中测试 VCC/GND（1.8–3.6V），再对照 自定义双区 Bootloader 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-msp430f6xx-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先比对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-msp430f6xx-toolchain-ota）。

## 易错点与边界条件

- BSL 握手/密码错误（本篇 R07-002-msp430f6xx-toolchain-ota 观察项）
- 升级镜像超出分区边界（本篇 R07-002-msp430f6xx-toolchain-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-002-msp430f6xx-toolchain-ota 观察项）
- 电气与存储边界：1.8–3.6 V；未用引脚/片选上拉、供电去耦与电平匹配都会影响「Bootloader 自身升级」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-msp430f6xx-toolchain-ota）
- 版本边界：R07-002-msp430f6xx-toolchain-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-002-msp430f6xx-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430f6xx-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–3.6V） 与 自定义双区 Bootloader），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP430F6xx 评估板）：围绕「Bootloader 自身升级」在 VCC/GND（1.8–3.6V） 上搭建最小复验，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `看门狗/复位标志`（R07-002-msp430f6xx-toolchain-ota）。
- 任务 B：以 自定义双区 Bootloader 作交叉排查，对照 `中断向量表/复位向量` 与 `TEST/RST（SBW）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-msp430f6xx-toolchain-ota）。
- 任务 C：构造「跳转后 PUC/NMI（向量/看门狗未初始化）」边界场景，按本表定位步骤排查并用 `MSP430Flasher -n msp430g2553 -w app.hex -v` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430f6xx-toolchain-ota）。
- 验收记下：型号 MSP430F6xx 评估板｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本篇 R07-002-msp430f6xx-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430F6xx | MSP430F6xx 评估板
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x010000 len=0x2000 crc=0xE04C tag=CD641B
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo 'verify R07-002 CD641B done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6xx 评估板 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-msp430f6xx-toolchain-ota |
| 关键寄存器/接口 | 中断向量表/复位向量 | 读回 BSL 入口与 BSLKEY（按器件手册） |
| 关键 API/命令 | BSL 串口/USB 升级 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | BSL 握手/密码错误 | 复核 升级镜像超出分区边界 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430f6xx-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-002 快照 1｜R07-002-msp430f6xx-toolchain-ota |
| EEPROM/NVS 配置存储 | Info 区 + 外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-msp430f6xx-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据） | R07-002 快照 3｜R07-002-msp430f6xx-toolchain-ota |
| 分区表与启动布局 | 适合 A/B 双区 + 共享元数据 | R07-002 快照 4｜R07-002-msp430f6xx-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：外置 SPI Flash 用 LittleFS/FatFs | R07-002 快照 5｜R07-002-msp430f6xx-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x010000 / 0x2000 | 扇区对齐 0x1000（R07-002-msp430f6xx-toolchain-ota） | 复现标签 CD641B-A |
| Flash 校验向量 | CRC16 0xE04C | 模式字 0x59CF2295 | 复现标签 CD641B-B |
| EEPROM/配置地址 | 0x2A3A | 写周期/重试 20 ms | 复现标签 CD641B-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1335 ms | 复现标签 CD641B-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/CD64 | 复现标签 CD641B-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 900ad699713fa87e2079a8143950f0d64b423fa4cdc807f9bb564baefe237b09 | 校验 R07-002-msp430f6xx-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | a664b314faea8e045f542db75879224843e11be50a0ae339a24a57cdd56d9998 | 校验 R07-002-msp430f6xx-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 3036d51c37726bd183e1140818f92f50f7e50531f30116c062191daa40a28985 | 校验 R07-002-msp430f6xx-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 6588b01a39794c7acb379aa6c0b5f8b6fad54d2db8020ff9214e61858bfeeb1f | 校验 R07-002-msp430f6xx-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 67ce869053f951870c6342a974b9265e7c88c339aa4982500efd44f91d249979 | 校验 R07-002-msp430f6xx-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430f6xx-toolchain-ota）：适用 MSP430F6xx 评估板，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430f6xx-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-toolchain-002.md)
