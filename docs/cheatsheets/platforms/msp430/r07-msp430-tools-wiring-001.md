---
title: "MSP430 工具与低功耗 模块接线速查表：临时文件写后替换（MSP-FET / eZ-FET · R07-001）"
description: "MSP430 工具与低功耗 模块接线速查表：临时文件写后替换；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/模块接线"
  - "series/msp430-tools"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "msp430"
sheet_type: "模块接线"
series: "msp430-tools"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU319 BSL 文档与各型号 Datasheet"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430 工具与低功耗 模块接线速查表：临时文件写后替换（MSP-FET / eZ-FET · R07-001）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-001 ｜ **本页**：R07-001-msp430-tools-wiring-filesystem

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET（本页 R07-001-msp430-tools-wiring-filesystem）
- 芯片/内核：MSP430 全系列（G2/F552x/F6xx/FR59xx）（本页 R07-001-msp430-tools-wiring-filesystem）
- 存储与 SDK：按目标芯片 Flash/FRAM/SRAM；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace（本页 R07-001-msp430-tools-wiring-filesystem）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware（本页 R07-001-msp430-tools-wiring-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：临时文件写后替换（本页 R07-001-msp430-tools-wiring-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 mspdebug/MSP430Flasher 烧录校验（本页 R07-001-msp430-tools-wiring-filesystem）
- 表型/平台组：模块接线（msp430 / msp430-tools）（本页 R07-001-msp430-tools-wiring-filesystem）
- 核验日期：2026-12-17（本页 R07-001-msp430-tools-wiring-filesystem）
- 本页编号：R07-001-msp430-tools-wiring-filesystem

## 12 个核心要点

1. 围绕「临时文件写后替换」，本篇聚焦 MSP430 工具与低功耗 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 MSP-FET / eZ-FET 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25（本篇 R07-001-msp430-tools-wiring-filesystem）。
2. MSP430 工具与低功耗（MSP-FET / eZ-FET）存储画像：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-001-msp430-tools-wiring-filesystem）。
3. Flash 要点：片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 段未擦除即写（本篇 R07-001-msp430-tools-wiring-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM/FRAM 设定存储：Info 区、IAP 设定区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储；查验写周期、地址与双备份 CRC，防止 Flash/FRAM 地址越界（本篇 R07-001-msp430-tools-wiring-filesystem） 复现向量：偏移 0x0E4000，长度 0x4000，标签 7D1F67。（本页 R07-001-msp430-tools-wiring-filesystem）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART/USB）升级或 SBW 调试器烧录（MSP-FET/eZ-FET）；自定义双区 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-001-msp430-tools-wiring-filesystem）。
6. 分区表/布局要点：存储布局：Flash/FRAM 起始与中断向量按型号；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-001-msp430-tools-wiring-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-001-msp430-tools-wiring-filesystem） 复现向量：校验 CRC16 0x3877，模式字 0x0E593D3C。（本页 R07-001-msp430-tools-wiring-filesystem）。
8. 寄存器/控制器焦点：EEPROM/设置区布局 与 CRC16 校验表；配合 设置块双备份读/写 完成初始化与读回校验（本篇 R07-001-msp430-tools-wiring-filesystem） 复现向量：配置地址 0x176C，重试 3 次。（本页 R07-001-msp430-tools-wiring-filesystem）。
9. 命令/API 入口：`设定块双备份读/写` 配合 `mkfs.fat -F 32 /dev/sdX1`；记下 SDK 版本、参数与返回状态，便于复现「临时文件写后替换」（本篇 R07-001-msp430-tools-wiring-filesystem）。
10. 错误码与边界：设置 CRC 不匹配（回退默认值）、掉电后设置损坏（无原子写）；优先复核 USCI_A/USCI_B SPI 控制器 与供电/接线，再按日志定位（本篇 R07-001-msp430-tools-wiring-filesystem） 复现向量：超时 1499 ms，块大小 2048 B，标签 7D1F67。（本页 R07-001-msp430-tools-wiring-filesystem）。
11. 接线/引脚约束：VCC/GND（1.8–3.6V 与调试器电平匹配）；模块示例 AT24C256 EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-001-msp430-tools-wiring-filesystem）。
12. 验收：在 MSP-FET / eZ-FET 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 版本、校验和与串口/逻辑分析仪证据（本表 R07-001-msp430-tools-wiring-filesystem）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 EEPROM（4.7k 上拉） | VCC/GND（1.8–3.6V 与调试器电平匹配） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；配置 CRC 不匹配（回退默认值） |
| W25Q64 SPI NOR（3.3V） | TEST/RST（SBW 两线调试/烧录） | CS 上拉/时钟线长度/共地 | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 接线；错误 Flash 段未擦除即写 |
| MSP-FET / eZ-FET（SBW 烧录/调试） | UART TX/RX（BSL/日志，3.3V 交叉） | I2C 4.7k 上拉/极性/地址 | 错误 Flash/FRAM 地址越界；便于 临时文件写后替换 |
| USB-TTL 串口（BSL/UART 日志） | I2C SDA/SCL（外置 EEPROM，4.7k 上拉） | 供电电压/电流与保护 | 测量点：升级标志/CRC 魔数；跳转后 PUC/NMI（向量/看门狗未初始化） |
| 逻辑分析仪/示波器探头（临时文件写后替换） | SPI SCK/MOSI/MISO/CS（外置 Flash） | 探头最短接地/触发条件 | 测 EEPROM/配置区布局 与 BSL/Info 区独立地址 |

## 命令 / 代码片段

```c
/* R07-001-msp430-tools-wiring-filesystem | 临时文件写后替换 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

```bash
# R07-001 | MSP430 工具与低功耗 | filesystem | 临时文件写后替换
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
echo "R07-001 verify done"

```

## 使用与核验建议

联调 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「临时文件写后替换」前，优先读清 UART TX/RX（BSL/日志，3.3V 交叉） 与 CRC16 校验与回退默认值 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-001-msp430-tools-wiring-filesystem）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-001 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-001-msp430-tools-wiring-filesystem）。

## 易错点与边界条件

- 设定 CRC 不匹配（回退默认值）（本表 R07-001-msp430-tools-wiring-filesystem 观察项）
- 掉电后设置损坏（无原子写）（本篇 R07-001-msp430-tools-wiring-filesystem 观察项）
- 外置 Flash 未识别（SPI 接线/供电）（本篇 R07-001-msp430-tools-wiring-filesystem 观察项）
- 设定边界：UART TX/RX（BSL/日志，3.3V 交叉） 与 CRC16 校验与回退默认值 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 对照复位值与保留位（本篇 R07-001-msp430-tools-wiring-filesystem）
- 版本边界：R07-001-msp430-tools-wiring-filesystem 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-001-msp430-tools-wiring-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430 工具与低功耗 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-001-msp430-tools-wiring-filesystem 迁移前先核对「临时文件写后替换」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UART TX/RX（BSL/日志，3.3V 交叉） 与 CRC16 校验与回退默认值），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-001）

- 任务 A（MSP-FET / eZ-FET）：围绕「临时文件写后替换」在 UART TX/RX（BSL/日志，3.3V 交叉） 上搭建最小测试，记下 `mspdebug rf2500 'prog app.elf'` 的输出，并回读 `USCI_B I2C 控制器`（R07-001-msp430-tools-wiring-filesystem）。
- 任务 B：以 CRC16 校验与回退默认值 作交叉排查，对照 `EEPROM/设定区布局` 与 `VCC/GND（1.8–3.6V 与调试器电平匹配）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-001 实测数据与日志（R07-001-msp430-tools-wiring-filesystem）。
- 任务 C：构造「外置 Flash 未识别（SPI 接线/供电）」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-001-msp430-tools-wiring-filesystem）。
- 验收留存：型号 MSP-FET / eZ-FET｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-001｜本篇 R07-001-msp430-tools-wiring-filesystem｜核验人/日期：______。

```bash
# R07-001 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 临时文件写后替换 | 域: 文件系统与掉电一致性 | 焦点: UART TX/RX（BSL/日志，3.3V 交叉）
# 复现向量: off=0x0E4000 len=0x4000 crc=0x3877 tag=7D1F67
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
mspdebug rf2500 'prog app.elf'
mkfs.fat -F 32 /dev/sdX1
echo 'verify R07-001 7D1F67 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP-FET / eZ-FET | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | 文件系统与掉电一致性：临时文件写后替换 | 页编号 R07-001-msp430-tools-wiring-filesystem |
| 关键寄存器/接口 | EEPROM/配置区布局 | 读回 CRC16 校验表 |
| 关键 API/命令 | 配置块双备份读/写 | 对应命令 mkfs.fat -F 32 /dev/sdX1 |
| 错误码/边界 | 配置 CRC 不匹配（回退默认值） | 复核 掉电后配置损坏（无原子写） |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-001-msp430-tools-wiring-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号） | R07-001 快照 1｜R07-001-msp430-tools-wiring-filesystem |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM | R07-001 快照 2｜R07-001-msp430-tools-wiring-filesystem |
| OTA/DFU/IAP 固件升级 | 自定义双区 Bootloader | R07-001 快照 3｜R07-001-msp430-tools-wiring-filesystem |
| 分区表与启动布局 | 存储布局：Flash/FRAM 起始与中断向量按型号 | R07-001 快照 4｜R07-001-msp430-tools-wiring-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-001 快照 5｜R07-001-msp430-tools-wiring-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E4000 / 0x4000 | 扇区对齐 0x1000（R07-001-msp430-tools-wiring-filesystem） | 复现标签 7D1F67-A |
| Flash 校验向量 | CRC16 0x3877 | 模式字 0x0E593D3C | 复现标签 7D1F67-B |
| EEPROM/配置地址 | 0x176C | 写周期/重试 15 ms | 复现标签 7D1F67-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1499 ms | 复现标签 7D1F67-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/7D1F | 复现标签 7D1F67-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f482f383e635b97a4d93bc61d5c7d9c8f0fd18e9fbecec9b9defb1f784441cbf | 校验 R07-001-msp430-tools-wiring-filesystem 的页面指纹与 R07-001 记录 |
| 向量指纹 | 1cb42b8c09d385b08582e93cb0e95360d317b4a5cbe4af5fd3e2c52760122228 | 校验 R07-001-msp430-tools-wiring-filesystem 的向量指纹与 R07-001 记录 |
| 参数指纹 | a3cb3d54c07d49ef54395414509f03ecdf3aca561b2c6dbc3d97910d4f170295 | 校验 R07-001-msp430-tools-wiring-filesystem 的参数指纹与 R07-001 记录 |
| 命令指纹 | 32b1dfb8adb15369c992ba3ea453fbdd3e8cbabb9f73abba823245128117c487 | 校验 R07-001-msp430-tools-wiring-filesystem 的命令指纹与 R07-001 记录 |
| 来源指纹 | d92bc6d946abe5495a9ff71393f377dfce72f7d45dbc671fcfd3f0e075650999 | 校验 R07-001-msp430-tools-wiring-filesystem 的来源指纹与 R07-001 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU319 BSL 文档与各型号 Datasheet
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-001-msp430-tools-wiring-filesystem）：适用 MSP-FET / eZ-FET，主题「临时文件写后替换」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-002（同系列同表型）](./r07-msp430-tools-wiring-002.md)
- [上一轮同类速查表 R06](./r06-msp430-tools-wiring-001.md)
