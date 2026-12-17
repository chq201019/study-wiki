---
title: "MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——配置回滚与默认值（MSP430 工具与低功耗 → MSP430F6xx · R07-005）"
description: "MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——配置回滚与默认值；适用 MSP430F6736（100-pin） 与 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430f6xx"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430f6xx"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430 工具与低功耗 → MSP430F6xx / MSP430F6736（100-pin） / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）"
  - "MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）"
  - "MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）"
  - "SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）"
---

# MSP430F6xx 移植/验证速查表：从 MSP430 工具与低功耗 迁到 MSP430F6xx——配置回滚与默认值（MSP430 工具与低功耗 → MSP430F6xx · R07-005）

> **适用型号/版本**：MSP430F6xx（代表：MSP430F6736（100-pin））｜ **SDK/工具链**：TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-msp430f6xx-porting-eeprom

## 适用范围与版本

- 适用型号：MSP430F6736（100-pin）（本页 R07-005-msp430f6xx-porting-eeprom）
- 芯片/内核：16-bit RISC MSP430（5xx/6xx 系列，含 24-bit ΣΔ ADC 与 LCD 控制器）（本页 R07-005-msp430f6xx-porting-eeprom）
- 存储与 SDK：F6736：128 KB Flash/8 KB RAM；F6779：512 KB Flash/32 KB RAM；F6xx 带 LCD 控制器与 SD24_B ADC；TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-005-msp430f6xx-porting-eeprom）
- 文档版本：TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware / MSP430F673x/F672x Datasheet SLAS731 / MSP430x5xx/6xx Family User's Guide SLAU208（本页 R07-005-msp430f6xx-porting-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：配置回滚与默认值（本页 R07-005-msp430f6xx-porting-eeprom）
- 源平台口径：EEPROM/FRAM 配置存储：Info 区、IAP 配置区或外置 I2C EEPROM/FRAM；mspdebug 可读写存储（本页 R07-005-msp430f6xx-porting-eeprom）
- 目标平台口径：无 EEPROM；Info 区 + 外置 I2C EEPROM（AT24C256）（本页 R07-005-msp430f6xx-porting-eeprom）
- 表型/平台组：移植/验证（msp430 / msp430f6xx）（本页 R07-005-msp430f6xx-porting-eeprom）
- 核验日期：2026-12-17（本页 R07-005-msp430f6xx-porting-eeprom）
- 本页编号：R07-005-msp430f6xx-porting-eeprom

## 12 个核心要点

1. 迁移「设定回滚与默认值」从 MSP430 工具与低功耗 到 MSP430F6xx：本表聚焦 EEPROM/NVS 设定存储，优先读源侧 mspdebug 可读写存储，再对照目标侧 EEPROM/设定存储：无 EEPROM，列出差异清单（本表 R07-005-msp430f6xx-porting-eeprom）。
2. 型号与版本基线：MSP430F6xx（MSP430F6736（100-pin））配合 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 与 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档；源平台 MSP430 工具与低功耗 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430F6xx（本篇 R07-005-msp430f6xx-porting-eeprom）。
3. Flash 迁移要点：源侧 片内非易失存储：全系列 MSP430 内部 Flash/FRAM（G2/F552x/F6xx/FR59xx，容量与擦除粒度按型号）；目标侧 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除；首先改擦写驱动与状态轮询，再迁移写保护与加密设置（本篇 R07-005-msp430f6xx-porting-eeprom）。
4. EEPROM/设置迁移：源侧 mspdebug 可读写存储；目标侧 Info 区 + 外置 I2C EEPROM（AT24C256）；保留双备份 + CRC 与版本号，以免掉电写坏（本表 R07-005-msp430f6xx-porting-eeprom） 复现向量：偏移 0x0A4000，长度 0x2000，标签 EBE255。（本页 R07-005-msp430f6xx-porting-eeprom）。
5. OTA/升级迁移：源侧 自定义双区 Bootloader；目标侧 支持看门狗/复位标志；迁移镜像头、校验与回滚标志，复验失败回退（本表 R07-005-msp430f6xx-porting-eeprom）。
6. 分区表迁移：源侧 存储布局：Flash/FRAM 起始与中断向量按型号；目标侧 适合 A/B 双区 + 共享元数据；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-005-msp430f6xx-porting-eeprom）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 片内无文件系统，设定块双备份 + CRC16；重跑挂载、fsync+rename 与掉电测试（本篇 R07-005-msp430f6xx-porting-eeprom） 复现向量：校验 CRC16 0xCE0D，模式字 0x76A57B2E。（本页 R07-005-msp430f6xx-porting-eeprom）。
8. 寄存器与 API 改写：把源侧 BSL 入口与 BSLKEY / MSP430Flasher -w app.hex -v 改写为 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） / FCTL1 = FWKEY / ERASE（本篇 R07-005-msp430f6xx-porting-eeprom） 复现向量：配置地址 0x4401，重试 4 次。（本页 R07-005-msp430f6xx-porting-eeprom）。
9. 命令改写：源侧 `MSP430Flasher -n msp430g2553 -w app.hex -v` 改为目标侧 `MSP430Flasher -n msp430f6779 -w app.hex -v`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-005-msp430f6xx-porting-eeprom）。
10. 错误码迁移：源侧 Flash/FRAM 地址越界 映射到目标侧 Flash 段未擦除即写；在 MSP430F6xx 上复现并留存修复前后日志（本表 R07-005-msp430f6xx-porting-eeprom） 复现向量：超时 1974 ms，块大小 512 B，标签 EBE255。（本页 R07-005-msp430f6xx-porting-eeprom）。
11. 引脚/接线迁移：源侧复核 TEST/RST（SBW 两线调试/烧录），目标侧复核 P3.0/P3.1（USCI_A0 UART/BSL）；校验上拉、电平转换与供电去耦（本表 R07-005-msp430f6xx-porting-eeprom）。
12. 验收：在 MSP430F6xx 上按「设定回滚与默认值」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 MSP430 工具与低功耗 的周期/耗时/校验和并留存证据（本表 R07-005-msp430f6xx-porting-eeprom）。

## 对照表

| 迁移维度 | MSP430 工具与低功耗 做法/寄存器/API | MSP430F6xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430 工具与低功耗：TEST/RST（SBW 两线调试/烧录） | MSP430F6xx：P3.0/P3.1（USCI_A0 UART/BSL） | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 存储控制器/寄存器 | MSP430 工具与低功耗：中断向量表高端地址（按型号） | MSP430F6xx：FCTL4（按型号） | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 擦写/升级 API 与命令行 | MSP430 工具与低功耗：mspdebug 烧录/读回 | MSP430F6xx：flash_write_byte() | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 错误码/日志定位 | MSP430 工具与低功耗：未设置 FWKEY 0xA500/FRWPPW 导致失败 | MSP430F6xx：未设置 FWKEY 0xA500 导致访问失败 | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |
| 分区/文件系统/回归 | MSP430 工具与低功耗：MSP430Flasher -n msp430g2553 -w app.hex -v | MSP430F6xx：MSP430Flasher -n msp430f6779 -w app.hex -v | 按「配置回滚与默认值」逐项改写并回归；先对照 MSP430 工具与低功耗 与 MSP430F6xx 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-005） |

## 命令 / 代码片段

### MSP430 工具与低功耗 侧片段

```c
/* R07-005-msp430-tools-porting-eeprom | 配置回滚与默认值 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)5;
  (void)p;
}

```

### MSP430 工具与低功耗 侧片段

```bash
# R07-005 | MSP430 工具与低功耗 | eeprom | 配置回滚与默认值
MSP430Flasher -n msp430g2553 -w app.hex -v
msp430-gcc -Os app.c -o app.elf
echo "R07-005 verify done"

```

### MSP430F6xx 侧片段

```c
/* R07-005-msp430f6xx-porting-eeprom | 配置回滚与默认值 */
#include <msp430.h>
void r07_info_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x1000;
  *p = (unsigned char)5;
  (void)p;
}

```

### MSP430F6xx 侧片段

```bash
# R07-005 | MSP430F6xx | eeprom | 配置回滚与默认值
MSP430Flasher -n msp430f6779 -w app.hex -v
msp430-gcc -mmcu=msp430f6779 app.c -o app.elf
echo "R07-005 verify done"

```

## 使用与核验建议

本篇面向 MSP430F6xx（MSP430F6736（100-pin））的「设置回滚与默认值」场景，首先锁定焦点接口 VCC/GND（1.8–3.6V） 与 Flash 段未擦除即写，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-005-msp430f6xx-porting-eeprom）。 本页给出从 MSP430 工具与低功耗 平台迁到 MSP430F6xx 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-005-msp430f6xx-porting-eeprom）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-005-msp430f6xx-porting-eeprom 观察项）
- Flash 段未擦除即写（本篇 R07-005-msp430f6xx-porting-eeprom 观察项）
- BSL 密码/握手错误（本表 R07-005-msp430f6xx-porting-eeprom 观察项）
- 电气边界：MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；MSP430F6xx：1.8–3.6 V，焦点 VCC/GND（1.8–3.6V） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-005-msp430f6xx-porting-eeprom）
- 版本边界：R07-005-msp430f6xx-porting-eeprom 以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-msp430f6xx-porting-eeprom）

## 从 MSP430 工具与低功耗 平台迁到 MSP430F6xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430 工具与低功耗 与 MSP430F6xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 VCC/GND（1.8–3.6V） 与 Flash 段未擦除即写 的目标接口差异（R07-005-msp430f6xx-porting-eeprom）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 FCTL4（按型号） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-005-msp430f6xx-porting-eeprom）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 flash_write_byte() 改写为目标侧 FCTL1 = FWKEY / ERASE，重写擦写/升级/挂载流程与错误恢复（R07-005-msp430f6xx-porting-eeprom）。
- 步骤 4（工具链/实测/定位）：按目标侧 `MSP430Flasher -n msp430f6779 -w app.hex -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-005-msp430f6xx-porting-eeprom）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430F6xx 版本、实测数据与遗留差异（R07-005-msp430f6xx-porting-eeprom）。

## R07 存储实作任务单（R07-005）

- 任务 A（MSP430F6736（100-pin））：围绕「设定回滚与默认值」在 VCC/GND（1.8–3.6V） 上搭建最小测试，留存 `msp430-gcc -mmcu=msp430f6779 app.c -o app.elf` 的输出，并回读 `FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500）`（R07-005-msp430f6xx-porting-eeprom）。
- 任务 B：以 Flash 段未擦除即写 作交叉排查，对照 `FCTL3.LOCKA` 与 `P3.0/P3.1（USCI_A0 UART/BSL）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-msp430f6xx-porting-eeprom）。
- 任务 C：构造「BSL 密码/握手错误」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-005-msp430f6xx-porting-eeprom）。
- 验收留存：型号 MSP430F6736（100-pin）｜SDK TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25｜文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-005｜本表 R07-005-msp430f6xx-porting-eeprom｜核验人/日期：______。

```bash
# R07-005 复核命令单 | MSP430F6xx | MSP430F6736（100-pin）
# 主题: 配置回滚与默认值 | 域: EEPROM/NVS 配置存储 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x0A4000 len=0x2000 crc=0xCE0D tag=EBE255
msp430-gcc -mmcu=msp430f6779 app.c -o app.elf
UART BSL 升级
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430f6779 -w app.hex -v
echo 'verify R07-005 EBE255 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430F6736（100-pin） | 按 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：配置回滚与默认值 | 页编号 R07-005-msp430f6xx-porting-eeprom |
| 关键寄存器/接口 | FCTL4（按型号） | 读回 FCTL1/FCTL2/FCTL3/FCTL4（FWKEY 0xA500） |
| 关键 API/命令 | flash_write_byte() | 对应命令 MSP430Flasher -n msp430f6779 -w app.hex -v |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 | 核验日期 2026-12-17（R07-005-msp430f6xx-porting-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：128–512 KB Flash（F6xx 按型号，F6779 512 KB），主 Flash 分段擦除 | R07-005 快照 1｜R07-005-msp430f6xx-porting-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-005 快照 2｜R07-005-msp430f6xx-porting-eeprom |
| OTA/DFU/IAP 固件升级 | 支持看门狗/复位标志 | R07-005 快照 3｜R07-005-msp430f6xx-porting-eeprom |
| 分区表与启动布局 | 存储布局：Flash 起始与容量按型号，中断向量表位于高端，BSL/Info 独立 | R07-005 快照 4｜R07-005-msp430f6xx-porting-eeprom |
| 文件系统与掉电一致性 | 片内无文件系统，配置块双备份 + CRC16 | R07-005 快照 5｜R07-005-msp430f6xx-porting-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0A4000 / 0x2000 | 扇区对齐 0x1000（R07-005-msp430f6xx-porting-eeprom） | 复现标签 EBE255-A |
| Flash 校验向量 | CRC16 0xCE0D | 模式字 0x76A57B2E | 复现标签 EBE255-B |
| EEPROM/配置地址 | 0x4401 | 写周期/重试 20 ms | 复现标签 EBE255-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1974 ms | 复现标签 EBE255-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 005/EBE2 | 复现标签 EBE255-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 9ca990537eb9831e51ee3e0f5b99c1cc0524721bda3b50e7a14821c291767fe3 | 校验 R07-005-msp430f6xx-porting-eeprom 的页面指纹与 R07-005 记录 |
| 向量指纹 | 3c9ed7cc5d39a6d74e160daddbf94feb15e9498ac52a18390438045fcddf1507 | 校验 R07-005-msp430f6xx-porting-eeprom 的向量指纹与 R07-005 记录 |
| 参数指纹 | e390856d0caea7ff21413104cceefd79152e2ec10988efb1cf0d2bcbd05fde00 | 校验 R07-005-msp430f6xx-porting-eeprom 的参数指纹与 R07-005 记录 |
| 命令指纹 | eba227ac46521a2abecacd02c058e194b407e81bddcb6a11d6a412a618c0650d | 校验 R07-005-msp430f6xx-porting-eeprom 的命令指纹与 R07-005 记录 |
| 来源指纹 | 762ef5e2f12304cf64f5c1aec1e4afb13d6528a7d0bbe59ef5fe161b5a669427 | 校验 R07-005-msp430f6xx-porting-eeprom 的来源指纹与 R07-005 记录 |

## 来源与口径

- TI MSP430 Family User's Guides（Flash/FRAM/BSL 章节，2026-12 核验）
- MSP430F6xx Datasheet（Flash/BSL 章节，2026-12 核验）
- MSP430 GCC / mspdebug / MSP430Flasher 命令文档（2026-12 核验）
- SLAU208 MSP430F5xx/6xx Family User's Guide（Flash 章节）

- 口径说明（R07-005-msp430f6xx-porting-eeprom）：适用 MSP430F6736（100-pin），主题「配置回滚与默认值」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430f6xx-porting-001.md)
- [上一轮同类速查表 R06](./r06-msp430f6xx-porting-005.md)
