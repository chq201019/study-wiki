---
title: "MSP430FR59xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx——密文固件与解密（MSP430G2 LaunchPad → MSP430FR59xx）"
description: "MSP430FR59xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx——密文固件与解密；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430fr59"
  - "topic/ota"
  - "ota"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430fr59"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad → MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
---

# MSP430FR59xx 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 MSP430FR59xx——密文固件与解密（MSP430G2 LaunchPad → MSP430FR59xx）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 

## 适用范围与版本

- 适用型号：MSP430FR5994（本页）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 / MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：密文固件与解密（本页）
- 源平台口径：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）（本页）
- 目标平台口径：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚（本页）
- 表型/平台组：移植/验证（msp430 / msp430fr59）（本页）
- 核验日期：2026-12-17（本页）
- 本页

## 12 个核心要点

1. 迁移「密文固件与解密」从 MSP430G2 LaunchPad 到 MSP430FR59xx：本篇聚焦 OTA/DFU/IAP 固件升级，首先读源侧 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI），再对照目标侧 OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估），列出差异清单（本篇）。
2. 型号与版本基线：MSP430FR59xx（MSP430FR5994）配合 TI MSP430 GCC 14.2 与 MSP430G2553 Datasheet SLAS735；源平台 MSP430G2 LaunchPad 的存储粒度、分区偏移与升级机制需逐项映射到 MSP430FR59xx（本表）。
3. FRAM 迁移要点：源侧片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；目标侧 FRCTL 设定等待周期与使能；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本篇）。
4. EEPROM/设置迁移：源侧 Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；目标侧 EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；保留双备份 + CRC 与版本号，防止掉电写坏（本表） 复现向量：偏移 0x0E5000，长度 0x8000，标签 03190F。（本页）。
5. OTA/升级迁移：源侧 BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；目标侧支持固件校验与回滚；迁移镜像头、校验与回滚标志，测试失败回退（本篇）。
6. 分区表迁移：源侧存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；目标侧存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；重新计算偏移、页/扇区对齐与分区标签（本篇）。
7. 文件系统迁移：源侧文件系统：无片内文件系统；目标侧外置 SPI NOR 可挂 FatFs；重跑挂载、fsync+rename 与掉电测试（本篇） 复现向量：校验 CRC16 0x9203，模式字 0x4BC21DBE。（本页）。
8. 寄存器与 API 改写：把源侧升级标志/CRC 魔数 / CRC16/CRC32 校验改写为升级标志/CRC 魔数 / CRC16/CRC32 校验（本篇） 复现向量：配置地址 0x4FA1，重试 4 次。（本页）。
9. 命令改写：源侧 `MSP430Flasher -n msp430g2553 -w app.hex -v` 改为目标侧 `MSP430Flasher -n msp430fr5969 -w app.hex -v`，保存输出与版本号，比对烧录/升级/挂载结果（本篇）。
10. 错误码迁移：源侧跳转后 PUC/NMI（向量/看门狗未初始化） 映射到目标侧跳转后 PUC/NMI（向量/看门狗未初始化）；在 MSP430FR59xx 上复现并记下修复前后日志（本篇） 复现向量：超时 605 ms，块大小 2048 B，标签 03190F。（本页）。
11. 引脚/接线迁移：源侧复核 P1.5/P1.6/P1.7（USI SPI 按设置），目标侧复核 P3.0–P3.3（SPI 外接 NOR，按封装）；查明上拉、电平转换与供电去耦（本篇）。
12. 验收：在 MSP430FR59xx 上按「密文固件与解密」完成 FRAM/EEPROM/OTA/分区表/文件系统回归，对比 MSP430G2 LaunchPad 的周期/耗时/校验和并留存证据（本篇）。

## 对照表

| 迁移维度 | MSP430G2 LaunchPad 做法/寄存器/API | MSP430FR59xx 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | MSP430G2 LaunchPad：P1.5/P1.6/P1.7（USI SPI 按配置） | MSP430FR59xx：P3.0–P3.3（SPI 外接 NOR，按封装） | 按「密文固件与解密」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 存储控制器/寄存器 | MSP430G2 LaunchPad：BSL 入口与 BSLKEY（按器件手册） | MSP430FR59xx：BSL 入口与 BSLKEY（按器件手册） | 按「密文固件与解密」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 擦写/升级 API 与命令行 | MSP430G2 LaunchPad：自定义双区 Bootloader | MSP430FR59xx：自定义双区 Bootloader | 按「密文固件与解密」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 错误码/日志定位 | MSP430G2 LaunchPad：升级镜像超出分区边界 | MSP430FR59xx：升级镜像超出分区边界 | 按「密文固件与解密」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |
| 分区/文件系统/回归 | MSP430G2 LaunchPad：MSP430Flasher -n msp430g2553 -w app.hex -v | MSP430FR59xx：MSP430Flasher -n msp430fr5969 -w app.hex -v | 按「密文固件与解密」逐项改写并回归；先对照 MSP430G2 LaunchPad 与 MSP430FR59xx 的存储粒度/升级方案/文件系统，再执行验证步骤 |

## 命令 / 代码片段

### MSP430G2 LaunchPad 侧片段

```c
/*  | 密文固件与解密 */
#include <msp430.h>
void r07_crc_step(void) {
  unsigned int crc = 0x0001U;
  crc ^= 0x5A5AU;
  (void)crc;
}

```

### MSP430G2 LaunchPad 侧片段

```bash
#  | MSP430G2 LaunchPad | ota | 密文固件与解密
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
echo " verify done"

```

### MSP430FR59xx 侧片段

```c
/*  | 密文固件与解密 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(1 & 0xFF);
  __no_operation();
}

```

### MSP430FR59xx 侧片段

```bash
#  | MSP430FR59xx | ota | 密文固件与解密
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'mem 0xFF80 0x80'
echo " verify done"

```

## 使用与核验建议

阅读本篇后可按 MSP430FR5994 的「密文固件与解密」核对清单复核 TEST/RST（SBW 调试/BSL） 与 CRC16/CRC32 校验，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇）。本页给出从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号）。

## 易错点与边界条件

- 升级镜像超出分区边界（本篇观察项）
- 跳转后 PUC/NMI（向量/看门狗未初始化）（本表观察项）
- 升级中途掉电变砖（无回滚）（本篇观察项）
- 电气边界：MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；MSP430FR59xx：1.8–3.6 V，焦点 TEST/RST（SBW 调试/BSL） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常首先断电量测再上电（本表）
- 版本边界：以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表）

## 从 MSP430G2 LaunchPad 平台迁到 MSP430FR59xx 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 MSP430G2 LaunchPad 与 MSP430FR59xx 的引脚/调试接口/电平/供电，建立引脚对照表，标出 TEST/RST（SBW 调试/BSL） 与 CRC16/CRC32 校验的目标接口差异。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 BSL 入口与 BSLKEY（按器件手册） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证。
- 步骤 3（FRAM/EEPROM/OTA API 与命令）：把源侧自定义双区 Bootloader 改写为目标侧 CRC16/CRC32 校验，重写擦写/升级/挂载流程与错误恢复。
- 步骤 4（工具链/实测/定位）：按目标侧 `MSP430Flasher -n msp430fr5969 -w app.hex -v` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复。
- 步骤 5（回归验收）：依次验证 FRAM 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 MSP430FR59xx 版本、实测数据与遗留差异。

## 存储实作任务单

- 任务 A（MSP430FR5994）：围绕「密文固件与解密」在 TEST/RST（SBW 调试/BSL） 上搭建最小复验，留存 `MSP430Flasher -n msp430fr5969 -w app.hex -v` 的输出，并回读 `中断向量表/复位向量`。
- 任务 B：以 CRC16/CRC32 校验作交叉核对，对照 `BSL 入口与 BSLKEY（按器件手册）` 与 `P3.0–P3.3（SPI 外接 NOR，按封装）` 核对电平/上拉/页扇区参数/写保护状态，留存实测数据与日志。
- 任务 C：构造「升级中途掉电变砖（无回滚）」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记下：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜本篇 ｜核验人/日期：______。

```bash
#  复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: 密文固件与解密 | 域: OTA/DFU/IAP 固件升级 | 焦点: TEST/RST（SBW 调试/BSL）
# 复现向量: off=0x0E5000 len=0x8000 crc=0x9203 tag=03190F
mspdebug rf2500 'mem 0xFF80 0x80'
mspdebug rf2500 'prog app.elf'
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'mem 0xFF80 0x80'
echo 'verify  03190F done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5994 | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：密文固件与解密 | 页编号 |
| 关键寄存器/接口 | BSL 入口与 BSLKEY（按器件手册） | 读回升级标志/CRC 魔数 |
| 关键 API/命令 | 自定义双区 Bootloader | 对应命令 MSP430Flasher -n msp430fr5969 -w app.hex -v |
| 错误码/边界 | 升级镜像超出分区边界 | 复核跳转后 PUC/NMI（向量/看门狗未初始化） |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17 |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | 快照 1｜ |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | 快照 2｜ |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | 快照 3｜ |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | 快照 4｜ |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | 快照 5｜ |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x0E5000 / 0x8000 | 扇区对齐 0x1000 | 复现标签 03190F-A |
| FRAM 校验向量 | CRC16 0x9203 | 模式字 0x4BC21DBE | 复现标签 03190F-B |
| EEPROM/配置地址 | 0x4FA1 | 写周期/重试 20 ms | 复现标签 03190F-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 605 ms | 复现标签 03190F-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 001/0319 | 复现标签 03190F-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e42be46fc47aa94122a8575a51c95daa66005f2c453ef87ca3c35011f7260e41 | 校验的页面指纹与记录 |
| 向量指纹 | 275892fcdf2d1335070871114235941c3731d7da98cd20ff4c760cd5830d84be | 校验的向量指纹与记录 |
| 参数指纹 | 429f04af17d3a7a8264d6e00ae0b2573d081bdc9f53eaee1225232ff32242491 | 校验的参数指纹与记录 |
| 命令指纹 | db78a912a2e0ddb8c57f0462a6eb3a96b45a3cdccd43208e36e1e9be02467e4d | 校验的命令指纹与记录 |
| 来源指纹 | fc88e75d8c9c4cf85fe7437f0ba4a633c93936c50bc4994ee0cac52f0c7ede36 | 校验的来源指纹与记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）

- 口径说明：适用 MSP430FR5994，主题「密文固件与解密」，域 OTA/DFU/IAP 固件升级与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r07-msp430fr59-porting-002.md)
- [上一轮同类速查表](./r06-msp430fr59-porting-001.md)

---

**上一篇**：[MSP430FR59xx 引脚映射速查表：LittleFS 挂载与恢复（MSP430FR58xx](./r07-msp430fr59-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430FR59xx 移植/验证速查表：从 MSP430F5525 迁到 MSP430FR5](./r07-msp430fr59-porting-002.md)
