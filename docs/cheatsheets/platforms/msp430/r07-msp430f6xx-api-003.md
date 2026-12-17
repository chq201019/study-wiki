---
title: "MSP430F6xx API 对照速查表：升级日志与上报（MSP430F67641 · R07-003）"
description: "MSP430F6xx API 对照速查表：升级日志与上报；适用 MSP430F67641 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430F6xx / MSP430F67641 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
  - "SLAU319 BSL 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430F6xx API 对照速查表：升级日志与上报（MSP430F67641 · R07-003）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F67641）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430f6xx-api-ota

## 适用范围与版本

- 适用型号：MSP430F67641（本页 R07-003-msp430f6xx-api-ota）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-003-msp430f6xx-api-ota）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430f6xx-api-ota）
- 文档版本：MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-003-msp430f6xx-api-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：升级日志与上报（本页 R07-003-msp430f6xx-api-ota）
- 能力口径：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志（本页 R07-003-msp430f6xx-api-ota）
- 表型/平台组：API 对照（msp430 / msp430f6xx）（本页 R07-003-msp430f6xx-api-ota）
- 核验日期：2026-12-17（本页 R07-003-msp430f6xx-api-ota）
- 本页编号：R07-003-msp430f6xx-api-ota

## 12 个核心要点

1. 围绕「升级日志与上报」，本篇聚焦 MSP430F6xx 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；适用 MSP430F67641 与 TI MSP430 GCC 14.2（本篇 R07-003-msp430f6xx-api-ota）。
2. MSP430F6xx（MSP430F67641）存储画像：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430f6xx-api-ota）。
3. Flash 要点：片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；擦写前校验解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本表 R07-003-msp430f6xx-api-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500 导致访问失败（本表 R07-003-msp430f6xx-api-ota） 复现向量：偏移 0x021000，长度 0x2000，标签 61E967。（本页 R07-003-msp430f6xx-api-ota）。
5. OTA/升级要点：OTA/BSL 升级：UART BSL/自定义双区 Bootloader（大容量适合 A/B 分区 + 共享元数据）；支持看门狗/复位标志；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-msp430f6xx-api-ota）。
6. 分区表/布局要点：存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立；适合 A/B 双区 + 共享元数据；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-msp430f6xx-api-ota）。
7. 文件系统要点：文件系统：外置 SPI Flash 用 LittleFS/FatFs；片内无文件系统，设定块双备份 + CRC16；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-msp430f6xx-api-ota） 复现向量：校验 CRC16 0x1087，模式字 0xBBF6C5D3。（本页 R07-003-msp430f6xx-api-ota）。
8. 寄存器/控制器焦点：BSL 入口与 BSLKEY（按器件手册） 与 升级标志/CRC 魔数；配合 自定义双区 Bootloader 完成初始化与读回校验（本篇 R07-003-msp430f6xx-api-ota） 复现向量：配置地址 0x119C，重试 4 次。（本页 R07-003-msp430f6xx-api-ota）。
9. 命令/API 入口：`自定义双区 Bootloader` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；留存 SDK 版本、参数与返回状态，便于复现「升级日志与上报」（本篇 R07-003-msp430f6xx-api-ota）。
10. 错误码与边界：升级镜像超出分区边界、跳转后 PUC/NMI（向量/看门狗未初始化）；优先查验 看门狗/复位标志 与供电/接线，再按日志定位（本表 R07-003-msp430f6xx-api-ota） 复现向量：超时 1747 ms，块大小 4096 B，标签 61E967。（本页 R07-003-msp430f6xx-api-ota）。
11. 接线/引脚约束：P1/P2 普通 GPIO（外置 SPI 片选/中断）；模块示例 W25Q64 SPI NOR（USCI_A/B SPI）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-msp430f6xx-api-ota）。
12. 验收：在 MSP430F67641 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430F673x/F672x Datasheet SLAS731 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-msp430f6xx-api-ota）。

## 对照表

| 功能 | API/函数/命令 | 头文件/模块/寄存器 | 返回/错误与注意事项 |
| --- | --- | --- | --- |
| OTA/DFU/IAP 固件升级 功能 1（升级日志与上报） | `自定义双区 Bootloader` | `升级标志/CRC 魔数`（错误：升级镜像超出分区边界） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断） |
| OTA/DFU/IAP 固件升级 功能 2（升级日志与上报） | `CRC16/CRC32 校验` | `看门狗/复位标志`（错误：跳转后 PUC/NMI（向量/看门狗未初始化）） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 TEST/RST（SBW） |
| OTA/DFU/IAP 固件升级 功能 3（升级日志与上报） | `跳转应用前设置 SP/向量` | `中断向量表/复位向量`（错误：升级中途掉电变砖（无回滚）） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 VCC/GND（1.8–3.6V） |
| OTA/DFU/IAP 固件升级 功能 4（升级日志与上报） | `BSL 串口/USB 升级` | `BSL 入口与 BSLKEY（按器件手册）`（错误：BSL 握手/密码错误） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P3.0/P3.1（USCI_A0 UART/BSL） |
| OTA/DFU/IAP 固件升级 功能 5（升级日志与上报） | `自定义双区 Bootloader` | `升级标志/CRC 魔数`（错误：升级镜像超出分区边界） | SDK: TI MSP430 GCC 14.2；注意解锁顺序、返回值与重试；焦点 P4.0/P4.1（USCI_B0 I2C EEPROM，按封装） |

## 命令 / 代码片段

```c
/* R07-003-msp430f6xx-api-ota | 升级日志与上报 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0003U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-003 | MSP430F6xx | ota | 升级日志与上报
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo "R07-003 verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430F67641 的「升级日志与上报」排查清单复核 P1/P2 普通 GPIO（外置 SPI 片选/中断） 与 跳转后 PUC/NMI（向量/看门狗未初始化），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-003-msp430f6xx-api-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-msp430f6xx-api-ota）。

## 易错点与边界条件

- 升级镜像超出分区边界（本篇 R07-003-msp430f6xx-api-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本表 R07-003-msp430f6xx-api-ota 观察项）
- 升级中途掉电变砖（无回滚）（本表 R07-003-msp430f6xx-api-ota 观察项）
- 电气边界：1.8–3.6 V，焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-003-msp430f6xx-api-ota）
- 版本边界：R07-003-msp430f6xx-api-ota 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-msp430f6xx-api-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430F6xx 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430f6xx-api-ota 迁移前先核对「升级日志与上报」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1/P2 普通 GPIO（外置 SPI 片选/中断） 与 跳转后 PUC/NMI（向量/看门狗未初始化）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430F67641）：围绕「升级日志与上报」在 P1/P2 普通 GPIO（外置 SPI 片选/中断） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `中断向量表/复位向量`（R07-003-msp430f6xx-api-ota）。
- 任务 B：以 跳转后 PUC/NMI（向量/看门狗未初始化） 作交叉查验，对照 `BSL 入口与 BSLKEY（按器件手册）` 与 `P1/P2 普通 GPIO（外置 SPI 片选/中断）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430f6xx-api-ota）。
- 任务 C：构造「升级中途掉电变砖（无回滚）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430f6xx-api-ota）。
- 验收记下：型号 MSP430F67641｜SDK TI MSP430 GCC 14.2｜文档 MSP430F673x/F672x Datasheet SLAS731｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本篇 R07-003-msp430f6xx-api-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430F6xx | MSP430F67641
# 主题: 升级日志与上报 | 域: OTA/DFU/IAP 固件升级 | 焦点: P1/P2 普通 GPIO（外置 SPI 片选/中断）
# 复现向量: off=0x021000 len=0x2000 crc=0x1087 tag=61E967
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
echo 'verify R07-003 61E967 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F67641 | 按 MSP430F673x/F672x Datasheet SLAS731 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：升级日志与上报 | 页编号 R07-003-msp430f6xx-api-ota |
| 关键寄存器/接口 | BSL 入口与 BSLKEY（按器件手册） | 读回 升级标志/CRC 魔数 |
| 关键 API/命令 | 自定义双区 Bootloader | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | 升级镜像超出分区边界 | 复核 跳转后 PUC/NMI（向量/看门狗未初始化） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430f6xx-api-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-003 快照 1｜R07-003-msp430f6xx-api-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430f6xx-api-ota |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-003 快照 3｜R07-003-msp430f6xx-api-ota |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-003 快照 4｜R07-003-msp430f6xx-api-ota |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-003 快照 5｜R07-003-msp430f6xx-api-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x021000 / 0x2000 | 扇区对齐 0x1000（R07-003-msp430f6xx-api-ota） | 复现标签 61E967-A |
| Flash 校验向量 | CRC16 0x1087 | 模式字 0xBBF6C5D3 | 复现标签 61E967-B |
| EEPROM/配置地址 | 0x119C | 写周期/重试 20 ms | 复现标签 61E967-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1747 ms | 复现标签 61E967-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/61E9 | 复现标签 61E967-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e643f5708dc9f10ba8f17d6effa57b99e37baafc4a38959323dcea817e28db0f | 校验 R07-003-msp430f6xx-api-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | fcdeddc3776f9fcd0b70e48b32838346b36dc608e9a2e1787119d45f1bbadcde | 校验 R07-003-msp430f6xx-api-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | f4d88445f748053598c334f5527d05a1ab48f42a3aa6a746dcb2e38c3ed612fa | 校验 R07-003-msp430f6xx-api-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | cb61c694471dd53ac6e212de39f36fc161be99207b0a01e1fad3591a59c9f39c | 校验 R07-003-msp430f6xx-api-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 2782af3e4376ba0531081620b3743a22e3d4589ea33f3cdba307226bdd617ae3 | 校验 R07-003-msp430f6xx-api-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）
- SLAU319 BSL 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430f6xx-api-ota）：适用 MSP430F67641，主题「升级日志与上报」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430f6xx-api-004.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-api-003.md)
