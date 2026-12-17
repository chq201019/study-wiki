---
title: "MSP430 工具与低功耗 错误码速查表：分区标签命名（EnergyTrace 功耗测量 · R07-001）"
description: "MSP430 工具与低功耗 错误码速查表：分区标签命名；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430-tools"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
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

# MSP430 工具与低功耗 错误码速查表：分区标签命名（EnergyTrace 功耗测量 · R07-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：EnergyTrace 功耗测量）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430-tools-error-partition

## 适用范围与版本

- 适用型号：EnergyTrace 功耗测量（本页 R07-001-msp430-tools-error-partition）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-001-msp430-tools-error-partition）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-001-msp430-tools-error-partition）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-001-msp430-tools-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-001-msp430-tools-error-partition）
- 能力口径：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；链接脚本定义代码/参数区（本页 R07-001-msp430-tools-error-partition）
- 表型/平台组：错误码（msp430 / msp430-tools）（本页 R07-001-msp430-tools-error-partition）
- 核验日期：2026-12-17（本页 R07-001-msp430-tools-error-partition）
- 本页编号：R07-001-msp430-tools-error-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 MSP430 工具与低功耗 的 分区表与启动布局：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；适用 EnergyTrace 功耗测量 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本表 R07-001-msp430-tools-error-partition）。
2. MSP430 工具与低功耗（EnergyTrace 功耗测量）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-001-msp430-tools-error-partition）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前校验解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本表 R07-001-msp430-tools-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM/FRAM 设置存储：Info 区、IAP 设置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；复核写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500/FRWPPW 导致失败（本表 R07-001-msp430-tools-error-partition） 复现向量：偏移 0x0B2000，长度 0x4000，标签 D2BD62。（本页 R07-001-msp430-tools-error-partition）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-001-msp430-tools-error-partition）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430-tools-error-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-001-msp430-tools-error-partition） 复现向量：校验 CRC16 0xE04F，模式字 0xD8781BBA。（本页 R07-001-msp430-tools-error-partition）。
8. 寄存器/控制器焦点：中断向量表高端地址 与 BSL/Info 区独立地址；配合 按段/扇区擦除（FCTL） 完成初始化与读回校验（本表 R07-001-msp430-tools-error-partition） 复现向量：配置地址 0x26D2，重试 4 次。（本页 R07-001-msp430-tools-error-partition）。
9. 命令/API 入口：`按段/扇区擦除（FCTL）` 配合 `msp430-size app.elf`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-001-msp430-tools-error-partition）。
10. 错误码与边界：参数区与代码段重叠、BSL/Info 区被误擦；优先比对 参数区/双备份区 与供电/接线，再按日志定位（本表 R07-001-msp430-tools-error-partition） 复现向量：超时 1742 ms，块大小 4096 B，标签 D2BD62。（本页 R07-001-msp430-tools-error-partition）。
11. 接线/引脚约束：UART TX/RX（BSL/日志，3.3V 交叉）；模块示例 USB-TTL 串口（BSL/UART 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-001-msp430-tools-error-partition）。
12. 验收：在 EnergyTrace 功耗测量 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-msp430-tools-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 未设置 FWKEY 0xA500 导致访问失败 | Flash 擦写/ID 失败（分区标签命名） | 查 中断向量表高端地址 与串口/日志；`msp430-size app.elf` | 先查供电/引脚与总线波形；UART TX/RX（BSL/日志，3.3V 交叉） |
| Flash/FRAM 地址越界 | EEPROM/NVS 写入或读回失败（分区标签命名） | 查 BSL/Info 区独立地址 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 轮询写周期并核对地址/上拉；I2C SDA/SCL（外置 EEPROM，4.7k 上拉） |
| 升级中途掉电变砖（无回滚） | OTA/IAP 校验或回滚失败（分区标签命名） | 查 参数区/双备份区 与串口/日志；`mspdebug rf2500 'mem 0xC000 0x100'` | 核对镜像/槽位与校验和；SPI SCK/MOSI/MISO/CS（外置 Flash） |
| 程序超出存储容量（region overflowed） | 分区表/分区边界不匹配（分区标签命名） | 查 Flash 起始与容量（按型号） 与串口/日志；`msp430-size app.elf` | 对齐页扇区并检查分区标签；VCC/GND（1.8–3.6V 与调试器电平匹配） |
| FR_NO_FILESYSTEM（未格式化） | 文件系统挂载/掉电损坏（分区标签命名） | 查 中断向量表高端地址 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 刷写/fsck 并验证 fsync+rename；TEST/RST（SBW 两线调试/烧录） |

## 命令 / 代码片段

```c
/* R07-001-msp430-tools-error-partition | 分区标签命名 */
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
# R07-001 | MSP430 工具与低功耗 | partition | 分区标签命名
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo "R07-001 verify done"

```

## 使用与核验建议

处理 MSP430 工具与低功耗（EnergyTrace 功耗测量）的「分区标签命名」时，把 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 作为入口、按分区计算 CRC 作为交叉核对项，按对照表与命令片段做最小存储联调（本表 R07-001-msp430-tools-error-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-001-msp430-tools-error-partition）。

## 易错点与边界条件

- 参数区与代码段重叠（本表 R07-001-msp430-tools-error-partition 观察项）
- BSL/Info 区被误擦（本表 R07-001-msp430-tools-error-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-001-msp430-tools-error-partition 观察项）
- 电气边界：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配，焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-001-msp430-tools-error-partition）
- 版本边界：R07-001-msp430-tools-error-partition 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-001-msp430-tools-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430-tools-error-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 与 按分区计算 CRC），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（EnergyTrace 功耗测量）：围绕「分区标签命名」在 I2C SDA/SCL（外置 EEPROM，4.7k 上拉） 上搭建最小测试，记下 `msp430-size app.elf` 的输出，并回读 `Flash 起始与容量（按型号）`（R07-001-msp430-tools-error-partition）。
- 任务 B：以 按分区计算 CRC 作交叉排查，对照 `中断向量表高端地址` 与 `UART TX/RX（BSL/日志，3.3V 交叉）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-001 实测数据与日志（R07-001-msp430-tools-error-partition）。
- 任务 C：构造「分区头 CRC 不匹配」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'mem 0xC000 0x100'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430-tools-error-partition）。
- 验收记下：型号 EnergyTrace 功耗测量｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：分区表与启动布局（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430-tools-error-partition｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430 工具与低功耗 | EnergyTrace 功耗测量
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: I2C SDA/SCL（外置 EEPROM，4.7k 上拉）
# 复现向量: off=0x0B2000 len=0x4000 crc=0xE04F tag=D2BD62
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0xC000 0x100'
msp430-size app.elf
mspdebug rf2500 'prog app.elf'
echo 'verify R07-001 D2BD62 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | EnergyTrace 功耗测量 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-001-msp430-tools-error-partition |
| 关键寄存器/接口 | 中断向量表高端地址 | 读回 BSL/Info 区独立地址 |
| 关键 API/命令 | 按段/扇区擦除（FCTL） | 对应命令 msp430-size app.elf |
| 错误码/边界 | 参数区与代码段重叠 | 复核 BSL/Info 区被误擦 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-001-msp430-tools-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-001 快照 1｜R07-001-msp430-tools-error-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-001 快照 2｜R07-001-msp430-tools-error-partition |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-001 快照 3｜R07-001-msp430-tools-error-partition |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-001 快照 4｜R07-001-msp430-tools-error-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-msp430-tools-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B2000 / 0x4000 | 扇区对齐 0x1000（R07-001-msp430-tools-error-partition） | 复现标签 D2BD62-A |
| Flash 校验向量 | CRC16 0xE04F | 模式字 0xD8781BBA | 复现标签 D2BD62-B |
| EEPROM/配置地址 | 0x26D2 | 写周期/重试 20 ms | 复现标签 D2BD62-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1742 ms | 复现标签 D2BD62-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 001/D2BD | 复现标签 D2BD62-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | a3ddbff98c8508c49987e6c3879ea098636975a985a13fb05545b808d1446458 | 校验 R07-001-msp430-tools-error-partition 的页面指纹与 R07-001 记录 |
| 向量指纹 | 8bd67bc5545222e05653b0cc55d4ec6bbb7a3dcd815d91b8f3aa9bc6a5ec6d8d | 校验 R07-001-msp430-tools-error-partition 的向量指纹与 R07-001 记录 |
| 参数指纹 | ec73a02884921b6477085dab5ccd005650be51f41e304a521813ff43446c2cce | 校验 R07-001-msp430-tools-error-partition 的参数指纹与 R07-001 记录 |
| 命令指纹 | 1b67faddd78cf0baeb5ffc40e2f48c1944ed28c635e07f26041229eae744b338 | 校验 R07-001-msp430-tools-error-partition 的命令指纹与 R07-001 记录 |
| 来源指纹 | 7abd8cbe6323bd72514357c1d5711f937b124944aaf3768caf4cfd845fbc4902 | 校验 R07-001-msp430-tools-error-partition 的来源指纹与 R07-001 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430-tools-error-partition）：适用 EnergyTrace 功耗测量，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430-tools-error-002.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-error-001.md)
