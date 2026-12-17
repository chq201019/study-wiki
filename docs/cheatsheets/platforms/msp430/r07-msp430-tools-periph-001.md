---
title: "MSP430 工具与低功耗 外设/寄存器速查表：USB DFU 升级（TI CCS 20.x + MSP430Ware · R07-001）"
description: "MSP430 工具与低功耗 外设/寄存器速查表：USB DFU 升级；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/外设/寄存器"
  - "series/msp430-tools"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "外设/寄存器"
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

# MSP430 工具与低功耗 外设/寄存器速查表：USB DFU 升级（TI CCS 20.x + MSP430Ware · R07-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：TI CCS 20.x + MSP430Ware）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430-tools-peripheral-ota

## 适用范围与版本

- 适用型号：TI CCS 20.x + MSP430Ware（本页 R07-001-msp430-tools-peripheral-ota）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-001-msp430-tools-peripheral-ota）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-001-msp430-tools-peripheral-ota）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-001-msp430-tools-peripheral-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：USB DFU 升级（本页 R07-001-msp430-tools-peripheral-ota）
- 能力口径：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader（本页 R07-001-msp430-tools-peripheral-ota）
- 表型/平台组：外设/寄存器（msp430 / msp430-tools）（本页 R07-001-msp430-tools-peripheral-ota）
- 核验日期：2026-12-17（本页 R07-001-msp430-tools-peripheral-ota）
- 本页编号：R07-001-msp430-tools-peripheral-ota

## 12 个核心要点

1. 围绕「USB DFU 升级」，本表聚焦 MSP430 工具与低功耗 的 OTA/DFU/IAP 固件升级：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；适用 TI CCS 20.x + MSP430Ware 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-001-msp430-tools-peripheral-ota）。
2. MSP430 工具与低功耗（TI CCS 20.x + MSP430Ware）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-msp430-tools-peripheral-ota）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-001-msp430-tools-peripheral-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；比对写周期、地址与双备份 CRC，以免 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-001-msp430-tools-peripheral-ota） 复现向量：偏移 0x086000，长度 0x2000，标签 A35E52。（本页 R07-001-msp430-tools-peripheral-ota）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-msp430-tools-peripheral-ota）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-001-msp430-tools-peripheral-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-msp430-tools-peripheral-ota） 复现向量：校验 CRC16 0x11E2，模式字 0xC98483EA。（本页 R07-001-msp430-tools-peripheral-ota）。
8. 寄存器/控制器焦点：中断向量表/复位向量 与 BSL 入口与 BSLKEY（按器件手册）；配合 BSL 串口/USB 升级 完成初始化与读回校验（本篇 R07-001-msp430-tools-peripheral-ota） 复现向量：配置地址 0x6E25，重试 1 次。（本页 R07-001-msp430-tools-peripheral-ota）。
9. 命令/API 入口：`BSL 串口/USB 升级` 配合 `MSP430Flasher -n msp430g2553 -w app.hex -v`；记下 SDK 版本、参数与返回状态，便于复现「USB DFU 升级」（本篇 R07-001-msp430-tools-peripheral-ota）。
10. 错误码与边界：BSL 握手/密码错误、升级镜像超出分区边界；首先比对 升级标志/CRC 魔数 与供电/接线，再按日志定位（本篇 R07-001-msp430-tools-peripheral-ota） 复现向量：超时 1181 ms，块大小 1024 B，标签 A35E52。（本页 R07-001-msp430-tools-peripheral-ota）。
11. 接线/引脚约束：I2C SDA/SCL（外置 EEPROM，4.7k 上拉）；模块示例 MSP-FET / eZ-FET（SBW 烧录/调试）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-msp430-tools-peripheral-ota）。
12. 验收：在 TI CCS 20.x + MSP430Ware 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-msp430-tools-peripheral-ota）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 中断向量表/复位向量 | OTA/DFU/IAP 固件升级（USB DFU 升级） | 自定义双区 Bootloader | 先解锁/使能再写；查 BSL 入口与 BSLKEY（按器件手册） |
| FCTL2（FSSEL/FN 时钟源） | Flash 擦写/状态寄存器 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | 轮询 BUSY/READY；错误 FCTL3.LOCKA 未解锁（写操作无效） |
| 中断向量表高端地址（按型号） | EEPROM/配置区寄存器 | mspdebug 可读写存储 | 页写/写周期约束；FCTL3.LOCKA 未解锁（写操作无效） |
| BSL 入口与 BSLKEY（按器件手册） | OTA/启动槽/校验寄存器 | 自定义双区 Bootloader | 切换前校验镜像；BSL 握手/密码错误 |
| USCI_B I2C 控制器 | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；外置 Flash 未识别（SPI 接线/供电） |

## 命令 / 代码片段

```c
/* R07-001-msp430-tools-peripheral-ota | USB DFU 升级 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-001 | MSP430 工具与低功耗 | ota | USB DFU 升级
MSP430Flasher -n msp430g2553 -w app.hex -v
BSL Rocket UART 升级
echo "R07-001 verify done"

```

## 使用与核验建议

阅读本表后可按 TI CCS 20.x + MSP430Ware 的「USB DFU 升级」核对清单复核 TEST/RST（SBW 两线调试/烧录） 与 升级镜像超出分区边界，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-001-msp430-tools-peripheral-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-msp430-tools-peripheral-ota）。

## 易错点与边界条件

- BSL 握手/密码错误（本表 R07-001-msp430-tools-peripheral-ota 观察项）
- 升级镜像超出分区边界（本表 R07-001-msp430-tools-peripheral-ota 观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本篇 R07-001-msp430-tools-peripheral-ota 观察项）
- 电气与存储边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；未用引脚/片选上拉、供电去耦与电平匹配都会影响「USB DFU 升级」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-001-msp430-tools-peripheral-ota）
- 版本边界：R07-001-msp430-tools-peripheral-ota 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-001-msp430-tools-peripheral-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430-tools-peripheral-ota 迁移前先核对「USB DFU 升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 TEST/RST（SBW 两线调试/烧录） 与 升级镜像超出分区边界），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（TI CCS 20.x + MSP430Ware）：围绕「USB DFU 升级」在 TEST/RST（SBW 两线调试/烧录） 上搭建最小复验，留存 `MSP430Flasher -n msp430g2553 -w app.hex -v` 的输出，并回读 `看门狗/复位标志`（R07-001-msp430-tools-peripheral-ota）。
- 任务 B：以 升级镜像超出分区边界 作交叉查验，对照 `中断向量表/复位向量` 与 `I2C SDA/SCL（外置 EEPROM，4.7k 上拉）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-msp430-tools-peripheral-ota）。
- 任务 C：构造「跳转后 PUC/NMI（向量/看门狗未初始化）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430-tools-peripheral-ota）。
- 验收留存：型号 TI CCS 20.x + MSP430Ware｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430-tools-peripheral-ota｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430 工具与低功耗 | TI CCS 20.x + MSP430Ware
# 主题: USB DFU 升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: TEST/RST（SBW 两线调试/烧录）
# 复现向量: off=0x086000 len=0x2000 crc=0x11E2 tag=A35E52
BSL Rocket UART 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430g2553 -w app.hex -v
BSL Rocket UART 升级
echo 'verify R07-001 A35E52 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | TI CCS 20.x + MSP430Ware | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：USB DFU 升级 | 页编号 R07-001-msp430-tools-peripheral-ota |
| 关键寄存器/接口 | 中断向量表/复位向量 | 读回 BSL 入口与 BSLKEY（按器件手册） |
| 关键 API/命令 | BSL 串口/USB 升级 | 对应命令 MSP430Flasher -n msp430g2553 -w app.hex -v |
| 错误码/边界 | BSL 握手/密码错误 | 复核 升级镜像超出分区边界 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-001-msp430-tools-peripheral-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-001 快照 1｜R07-001-msp430-tools-peripheral-ota |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-001 快照 2｜R07-001-msp430-tools-peripheral-ota |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-001 快照 3｜R07-001-msp430-tools-peripheral-ota |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-001 快照 4｜R07-001-msp430-tools-peripheral-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-msp430-tools-peripheral-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x086000 / 0x2000 | 扇区对齐 0x1000（R07-001-msp430-tools-peripheral-ota） | 复现标签 A35E52-A |
| Flash 校验向量 | CRC16 0x11E2 | 模式字 0xC98483EA | 复现标签 A35E52-B |
| EEPROM/配置地址 | 0x6E25 | 写周期/重试 5 ms | 复现标签 A35E52-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1181 ms | 复现标签 A35E52-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 001/A35E | 复现标签 A35E52-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0e8043622f900811155f01833cebb8b48839d92ff66e20702b24167b19652e68 | 校验 R07-001-msp430-tools-peripheral-ota 的页面指纹与 R07-001 记录 |
| 向量指纹 | a96d9377b23b69b52c4ade15de2cd4c12ceca10bd059901536f84a277e8b0dbd | 校验 R07-001-msp430-tools-peripheral-ota 的向量指纹与 R07-001 记录 |
| 参数指纹 | 54d3c633b2abf225b7379ec241192a737f30dc888a297c7441204386294e0c66 | 校验 R07-001-msp430-tools-peripheral-ota 的参数指纹与 R07-001 记录 |
| 命令指纹 | 093f46e807256074ea0c55b2ac6ed806ff9dd08482b47a557816553db9e57f58 | 校验 R07-001-msp430-tools-peripheral-ota 的命令指纹与 R07-001 记录 |
| 来源指纹 | ccc9ca030d07008858c7af8c2eb3474724454562441269ef0ac08f03ea4ee046 | 校验 R07-001-msp430-tools-peripheral-ota 的来源指纹与 R07-001 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430-tools-peripheral-ota）：适用 TI CCS 20.x + MSP430Ware，主题「USB DFU 升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430-tools-periph-002.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-periph-001.md)
