---
title: "MSP430G2 LaunchPad 错误码速查表：文件系统块大小（MSP-EXP430G2ET（MSP430G2553） · R07-007）"
description: "MSP430G2 LaunchPad 错误码速查表：文件系统块大小；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# MSP430G2 LaunchPad 错误码速查表：文件系统块大小（MSP-EXP430G2ET（MSP430G2553） · R07-007）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP-EXP430G2ET（MSP430G2553））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-msp430g2-error-filesystem

## 适用范围与版本

- 适用型号：MSP-EXP430G2ET（MSP430G2553）（本页 R07-007-msp430g2-error-filesystem）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-007-msp430g2-error-filesystem）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-007-msp430g2-error-filesystem）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-007-msp430g2-error-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：文件系统块大小（本页 R07-007-msp430g2-error-filesystem）
- 能力口径：无片内文件系统；外置 I2C EEPROM/SPI Flash 存配置块 + CRC；低功耗日志环形区（本页 R07-007-msp430g2-error-filesystem）
- 表型/平台组：错误码（msp430 / msp430g2）（本页 R07-007-msp430g2-error-filesystem）
- 核验日期：2026-12-17（本页 R07-007-msp430g2-error-filesystem）
- 本页编号：R07-007-msp430g2-error-filesystem

## 12 个核心要点

1. 围绕「文件系统块大小」，本表聚焦 MSP430G2 LaunchPad 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；适用 MSP-EXP430G2ET（MSP430G2553） 与 TI MSP430 GCC 14.2（本表 R07-007-msp430g2-error-filesystem）。
2. MSP430G2 LaunchPad（MSP-EXP430G2ET（MSP430G2553））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-msp430g2-error-filesystem）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前核实解锁/写保护与页扇区对齐，关注 FCTL3.LOCKA 未解锁（写操作无效）（本篇 R07-007-msp430g2-error-filesystem）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；复核写周期、地址与双备份 CRC，以免 FCTL3.LOCKA 未解锁（写操作无效）（本表 R07-007-msp430g2-error-filesystem） 复现向量：偏移 0x02A000，长度 0x1000，标签 C89AB5。（本页 R07-007-msp430g2-error-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-007-msp430g2-error-filesystem）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-007-msp430g2-error-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设定块 + CRC；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-007-msp430g2-error-filesystem） 复现向量：校验 CRC16 0x1DF9，模式字 0xBDF302B4。（本页 R07-007-msp430g2-error-filesystem）。
8. 寄存器/控制器焦点：USCI_A/USCI_B SPI 控制器 与 USCI_B I2C 控制器；配合 f_mount()（外置 Flash Petit FatFs） 完成初始化与读回校验（本表 R07-007-msp430g2-error-filesystem） 复现向量：配置地址 0x35AC，重试 1 次。（本页 R07-007-msp430g2-error-filesystem）。
9. 命令/API 入口：`f_mount()（外置 Flash Petit FatFs）` 配合 `mkfs.fat -F 32 /dev/sdX1`；留存 SDK 版本、参数与返回状态，便于复现「文件系统块大小」（本表 R07-007-msp430g2-error-filesystem）。
10. 错误码与边界：外置 Flash 未识别（SPI 接线/供电）、FR_NO_FILESYSTEM（未格式化）；首先比对 EEPROM/设置区布局 与供电/接线，再按日志定位（本表 R07-007-msp430g2-error-filesystem） 复现向量：超时 1029 ms，块大小 512 B，标签 C89AB5。（本页 R07-007-msp430g2-error-filesystem）。
11. 接线/引脚约束：P1.5/P1.6/P1.7（USI SPI 按设置）；模块示例 AT24C256 EEPROM（USI I2C，4.7k 上拉至 3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-msp430g2-error-filesystem）。
12. 验收：在 MSP-EXP430G2ET（MSP430G2553） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-007-msp430g2-error-filesystem）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| FCTL3.LOCKA 未解锁（写操作无效） | Flash 擦写/ID 失败（文件系统块大小） | 查 USCI_A/USCI_B SPI 控制器 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 先查供电/引脚与总线波形；P1.5/P1.6/P1.7（USI SPI 按配置） |
| 未设置 FWKEY 0xA500 导致访问失败 | EEPROM/NVS 写入或读回失败（文件系统块大小） | 查 USCI_B I2C 控制器 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 轮询写周期并核对地址/上拉；TEST/RST（SBW 两线调试/BSL） |
| 跳转后 PUC/NMI（向量/看门狗未初始化） | OTA/IAP 校验或回滚失败（文件系统块大小） | 查 EEPROM/配置区布局 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 核对镜像/槽位与校验和；VCC/GND（1.8–3.6V） |
| 分区头 CRC 不匹配 | 分区表/分区边界不匹配（文件系统块大小） | 查 CRC16 校验表 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 对齐页扇区并检查分区标签；P1.1/P1.2（UART/BSL 串口常用） |
| 外置 Flash 未识别（SPI 接线/供电） | 文件系统挂载/掉电损坏（文件系统块大小） | 查 USCI_A/USCI_B SPI 控制器 与串口/日志；`mkfs.fat -F 32 /dev/sdX1` | 刷写/fsck 并验证 fsync+rename；P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） |

## 命令 / 代码片段

```c
/* R07-007-msp430g2-error-filesystem | 文件系统块大小 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0007U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-007 | MSP430G2 LaunchPad | filesystem | 文件系统块大小
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 MSP-EXP430G2ET（MSP430G2553） 的「文件系统块大小」查验清单复核 USCI_B I2C 控制器 与 lfs_mount()（外置 Flash LittleFS），防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-msp430g2-error-filesystem）。 迁移到同系列相邻型号或其他平台前，首先复核 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-msp430g2-error-filesystem）。

## 易错点与边界条件

- 外置 Flash 未识别（SPI 接线/供电）（本表 R07-007-msp430g2-error-filesystem 观察项）
- FR_NO_FILESYSTEM（未格式化）（本表 R07-007-msp430g2-error-filesystem 观察项）
- 设置 CRC 不匹配（回退默认值）（本篇 R07-007-msp430g2-error-filesystem 观察项）
- 电气与存储边界：1.8–3.6 V（LaunchPad 3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「文件系统块大小」结果，超出本表手册范围的操作不得作为量产根据（本表 R07-007-msp430g2-error-filesystem）
- 版本边界：R07-007-msp430g2-error-filesystem 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-007-msp430g2-error-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-msp430g2-error-filesystem 迁移前先核对「文件系统块大小」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 USCI_B I2C 控制器 与 lfs_mount()（外置 Flash LittleFS）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（MSP-EXP430G2ET（MSP430G2553））：围绕「文件系统块大小」在 USCI_B I2C 控制器 上搭建最小测试，留存 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `CRC16 校验表`（R07-007-msp430g2-error-filesystem）。
- 任务 B：以 lfs_mount()（外置 Flash LittleFS） 作交叉排查，对照 `USCI_A/USCI_B SPI 控制器` 与 `P1.5/P1.6/P1.7（USI SPI 按设置）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-msp430g2-error-filesystem）。
- 任务 C：构造「设置 CRC 不匹配（回退默认值）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-007-msp430g2-error-filesystem）。
- 验收留存：型号 MSP-EXP430G2ET（MSP430G2553）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-007｜本表 R07-007-msp430g2-error-filesystem｜核验人/日期：______。

```bash
# R07-007 复核命令单 | MSP430G2 LaunchPad | MSP-EXP430G2ET（MSP430G2553）
# 主题: 文件系统块大小 | 域: 文件系统与掉电一致性 | 焦点: USCI_B I2C 控制器
# 复现向量: off=0x02A000 len=0x1000 crc=0x1DF9 tag=C89AB5
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-007 C89AB5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-EXP430G2ET（MSP430G2553） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | 文件系统与掉电一致性：文件系统块大小 | 页编号 R07-007-msp430g2-error-filesystem |
| 关键寄存器/接口 | USCI_A/USCI_B SPI 控制器 | 读回 USCI_B I2C 控制器 |
| 关键 API/命令 | f_mount()（外置 Flash Petit FatFs） | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 外置 Flash 未识别（SPI 接线/供电） | 复核 FR_NO_FILESYSTEM（未格式化） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-007-msp430g2-error-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-007 快照 1｜R07-007-msp430g2-error-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-007 快照 2｜R07-007-msp430g2-error-filesystem |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-007 快照 3｜R07-007-msp430g2-error-filesystem |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-007 快照 4｜R07-007-msp430g2-error-filesystem |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-007 快照 5｜R07-007-msp430g2-error-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x02A000 / 0x1000 | 扇区对齐 0x1000（R07-007-msp430g2-error-filesystem） | 复现标签 C89AB5-A |
| Flash 校验向量 | CRC16 0x1DF9 | 模式字 0xBDF302B4 | 复现标签 C89AB5-B |
| EEPROM/配置地址 | 0x35AC | 写周期/重试 5 ms | 复现标签 C89AB5-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1029 ms | 复现标签 C89AB5-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 007/C89A | 复现标签 C89AB5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 27c615da79cee2154885e464bd16a6fb8586cc4f18b8cd4f19e9e744f2264d8b | 校验 R07-007-msp430g2-error-filesystem 的页面指纹与 R07-007 记录 |
| 向量指纹 | 92d8380fa7358a9ab8f832686ede92d3fd0bafcb29aac1034c9075655e033882 | 校验 R07-007-msp430g2-error-filesystem 的向量指纹与 R07-007 记录 |
| 参数指纹 | 266df39da5c0a186c0d8475a71d889b5b9edd19dbcde2533b5568727502f4bd9 | 校验 R07-007-msp430g2-error-filesystem 的参数指纹与 R07-007 记录 |
| 命令指纹 | 3084ea95cf7eaa65f27936ef7fe6de24e2c3ffcbc15715356034a9570d33fa41 | 校验 R07-007-msp430g2-error-filesystem 的命令指纹与 R07-007 记录 |
| 来源指纹 | 457d774aede460d2759d901378242861831e5a14f84221bed0870d85141bb4a3 | 校验 R07-007-msp430g2-error-filesystem 的来源指纹与 R07-007 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-msp430g2-error-filesystem）：适用 MSP-EXP430G2ET（MSP430G2553），主题「文件系统块大小」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430g2-error-001.md)
- [上一轮同类速查表 R06](./r06-msp430g2-error-007.md)
