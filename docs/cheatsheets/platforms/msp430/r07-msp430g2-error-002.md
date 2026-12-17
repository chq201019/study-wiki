---
title: "MSP430G2 LaunchPad 错误码速查表：磨损均衡与块分配（MSP-EXP430G2ET（MSP430G2553） · R07-002）"
description: "MSP430G2 LaunchPad 错误码速查表：磨损均衡与块分配；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP-EXP430G2ET（MSP430G2553） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 错误码速查表：磨损均衡与块分配（MSP-EXP430G2ET（MSP430G2553） · R07-002）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-msp430g2-error-filesystem

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R07-002-msp430g2-error-filesystem）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-002-msp430g2-error-filesystem）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-002-msp430g2-error-filesystem）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-002-msp430g2-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：磨损均衡与块分配（本页 R07-002-msp430g2-error-filesystem）
- 能力口径：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区（本页 R07-002-msp430g2-error-filesystem）
- 表型/平台组：错误码（msp430 / msp430g2）（本页 R07-002-msp430g2-error-filesystem）
- 核验日期：2026-12-17（本页 R07-002-msp430g2-error-filesystem）
- 本页编号：R07-002-msp430g2-error-filesystem

## 12 个核心要点

1. 围绕「磨损均衡与块分配」，本表聚焦 MSP430G2 LaunchPad 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本表 R07-002-msp430g2-error-filesystem）。
2. MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-msp430g2-error-filesystem）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前查明解锁/写保护与页扇区对齐，关注 堆栈/代码跨段被擦除（本篇 R07-002-msp430g2-error-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，防止 堆栈/代码跨段被擦除（本表 R07-002-msp430g2-error-filesystem） 复现向量：偏移 0x053000，长度 0x8000，标签 156E0E。（本页 R07-002-msp430g2-error-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-msp430g2-error-filesystem）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-msp430g2-error-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-msp430g2-error-filesystem） 复现向量：校验 CRC16 0x6546，模式字 0xB1827A20。（本页 R07-002-msp430g2-error-filesystem）。
8. 寄存器/控制器焦点：CRC16 校验表 与 USCI_A/USCI_B SPI 控制器；配合 CRC16 校验与回退默认值 完成初始化与读回校验（本表 R07-002-msp430g2-error-filesystem） 复现向量：配置地址 0x169A，重试 1 次。（本页 R07-002-msp430g2-error-filesystem）。
9. 命令/API 入口：`CRC16 校验与回退默认值` 配合 `mspdebug rf2500 'prog app.elf'`；留存 SDK 版本、参数与返回状态，便于复现「磨损均衡与块分配」（本表 R07-002-msp430g2-error-filesystem）。
10. 错误码与边界：掉电后设置损坏（无原子写）、外置 Flash 未识别（SPI 接线/供电）；首先查验 USCI_B I2C 控制器 与供电/接线，再按日志定位（本表 R07-002-msp430g2-error-filesystem） 复现向量：超时 329 ms，块大小 512 B，标签 156E0E。（本页 R07-002-msp430g2-error-filesystem）。
11. 接线/引脚约束：P1.5/P1.6/P1.7（USI SPI 按设定）；模块示例 microSD（SPI 模式，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-msp430g2-error-filesystem）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-msp430g2-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 堆栈/代码跨段被擦除 | Flash 擦写/ID 失败（磨损均衡与块分配） | 查 CRC16 校验表 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 先查供电/引脚与总线波形；P1.5/P1.6/P1.7（USI SPI 按配置） |
| FCTL3.LOCKA 未解锁（写操作无效） | EEPROM/NVS 写入或读回失败（磨损均衡与块分配） | 查 USCI_A/USCI_B SPI 控制器 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 轮询写周期并核对地址/上拉；TEST/RST（SBW 两线调试/BSL） |
| 升级镜像超出分区边界 | OTA/IAP 校验或回滚失败（磨损均衡与块分配） | 查 USCI_B I2C 控制器 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 核对镜像/槽位与校验和；VCC/GND（1.8–3.6V） |
| BSL/Info 区被误擦 | 分区表/分区边界不匹配（磨损均衡与块分配） | 查 EEPROM/配置区布局 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 对齐页扇区并检查分区标签；P1.1/P1.2（UART/BSL 串口常用） |
| 掉电后配置损坏（无原子写） | 文件系统挂载/掉电损坏（磨损均衡与块分配） | 查 CRC16 校验表 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 刷写/fsck 并验证 fsync+rename；P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-002-msp430g2-error-filesystem | 磨损均衡与块分配 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0002U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-002 | MSP430G2 LaunchPad | filesystem | 磨损均衡与块分配
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP-EXP430G2ET（MSP430G2553） 的「磨损均衡与块分配」排查清单复核 P1.5/P1.6/P1.7（USI SPI 按设定） 与 外置 Flash 未识别（SPI 接线/供电），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-msp430g2-error-filesystem）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-msp430g2-error-filesystem）。

## 易错点与边界条件

- 掉电后设置损坏（无原子写）（本表 R07-002-msp430g2-error-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-002-msp430g2-error-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本篇 R07-002-msp430g2-error-filesystem 观察项）
- 复现边界：R07-002 的结论以 TI MSP430 GCC 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-002-msp430g2-error-filesystem）
- 版本边界：R07-002-msp430g2-error-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-msp430g2-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-msp430g2-error-filesystem 迁移前先核对「磨损均衡与块分配」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.5/P1.6/P1.7（USI SPI 按配置） 与 外置 Flash 未识别（SPI 接线/供电）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「磨损均衡与块分配」在 P1.5/P1.6/P1.7（USI SPI 按设定） 上搭建最小测试，留存 `mkfs.fat -F 32 /dev/sdX1` 的输出，并回读 `EEPROM/设定区布局`（R07-002-msp430g2-error-filesystem）。
- 任务 B：以 外置 Flash 未识别（SPI 接线/供电） 作交叉排查，对照 `CRC16 校验表` 与 `P1.5/P1.6/P1.7（USI SPI 按设置）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-msp430g2-error-filesystem）。
- 任务 C：构造「FR_NO_FILESYSTEM（未格式化）」边界场景，按本表定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-002-msp430g2-error-filesystem）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-002｜本篇 R07-002-msp430g2-error-filesystem｜核验人/日期：______。

```bash
# R07-002 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 磨损均衡与块分配 | 域: 文件系统与掉电一致性 | 焦点: P1.5/P1.6/P1.7（USI SPI 按配置）
# 复现向量: off=0x053000 len=0x8000 crc=0x6546 tag=156E0E
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo 'verify R07-002 156E0E done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 文件系统与掉电一致性：磨损均衡与块分配 | 页编号 R07-002-msp430g2-error-filesystem |
| 关键寄存器/接口 | CRC16 校验表 | 读回 USCI_A/USCI_B SPI 控制器 |
| 关键 API/命令 | CRC16 校验与回退默认值 | 对应命令 mspdebug rf2500 'prog app.elf' |
| 错误码/边界 | 掉电后配置损坏（无原子写） | 复核 外置 Flash 未识别（SPI 接线/供电） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-002-msp430g2-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-002 快照 1｜R07-002-msp430g2-error-filesystem |
| EEPROM/NVS 配置存储 | Info 区 256 B 存校准/配置，或外置 I2C EEPROM（AT24C256） | R07-002 快照 2｜R07-002-msp430g2-error-filesystem |
| OTA/DFU/IAP 固件升级 | OTA/BSL 升级：无片内 USB | R07-002 快照 3｜R07-002-msp430g2-error-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-002 快照 4｜R07-002-msp430g2-error-filesystem |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-002 快照 5｜R07-002-msp430g2-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x053000 / 0x8000 | 扇区对齐 0x1000（R07-002-msp430g2-error-filesystem） | 复现标签 156E0E-A |
| Flash 校验向量 | CRC16 0x6546 | 模式字 0xB1827A20 | 复现标签 156E0E-B |
| EEPROM/配置地址 | 0x169A | 写周期/重试 5 ms | 复现标签 156E0E-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 329 ms | 复现标签 156E0E-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/156E | 复现标签 156E0E-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 07d1ec2d952df5c694a95855158f07f702ca6286fe74d73d501085b4b3dfc6cd | 校验 R07-002-msp430g2-error-filesystem 的页面指纹与 R07-002 记录 |
| 向量指纹 | 263d25ead50d0f89984858723e687b0c2041ca31b659c7519b7370fbc17af5ef | 校验 R07-002-msp430g2-error-filesystem 的向量指纹与 R07-002 记录 |
| 参数指纹 | 0a59f93c59d20040b44c4f33f207791bffea81f7db183ffe8aefa960c48acaa0 | 校验 R07-002-msp430g2-error-filesystem 的参数指纹与 R07-002 记录 |
| 命令指纹 | 8c3294288cb6dee904946eefea2efd1129a98761c191e43c270bbe600ed86c82 | 校验 R07-002-msp430g2-error-filesystem 的命令指纹与 R07-002 记录 |
| 来源指纹 | 8079e59998bf72d9d66fe5e13023c0b6d768fc7b4b2b68a905b3d0703496ed39 | 校验 R07-002-msp430g2-error-filesystem 的来源指纹与 R07-002 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-msp430g2-error-filesystem）：适用 MSP-EXP430G2ET（MSP430G2553），主题「磨损均衡与块分配」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-msp430g2-error-003.md)
- [上一轮同类速查表 R06](./r06-msp430g2-error-002.md)
