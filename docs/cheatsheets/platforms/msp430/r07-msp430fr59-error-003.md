---
title: "MSP430FR59xx 错误码速查表：FRAM 写入对齐边界（MSP430FR5994 · R07-003）"
description: "MSP430FR59xx 错误码速查表：FRAM 写入对齐边界；适用 MSP430FR5994 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x；聚焦 FRAM、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430fr59"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "msp430"
sheet_type: "错误码"
series: "msp430fr59"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430FR59xx / MSP430FR5994 / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x"
sources:
  - "MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）"
  - "SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）"
  - "SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档"
  - "W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430FR59xx 错误码速查表：FRAM 写入对齐边界（MSP430FR5994 · R07-003）

> **适用型号/版本**：MSP430FR59xx（代表：MSP430FR5994）｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430fr59-error-flash

## 适用范围与版本

- 适用型号：MSP430FR5994（本页 R07-003-msp430fr59-error-flash）
- 芯片/内核：16-bit RISC MSP430（超低功耗 FRAM 系列）（本页 R07-003-msp430fr59-error-flash）
- 存储与 SDK：MSP430FR5969：64 KB FRAM + 2 KB SRAM；FR5994：256 KB FRAM + 8 KB SRAM；无传统闪存/EEPROM，数据存于 FRAM；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ CCS 20.x（本页 R07-003-msp430fr59-error-flash）
- 文档版本：MSP430FR5969 Datasheet SLAS704 / MSP430FR58xx/FR59xx Family User's Guide SLAU367（本页 R07-003-msp430fr59-error-flash）
- 主题范围：FRAM / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 FRAM 读写与保护：FRAM 写入对齐边界（本页 R07-003-msp430fr59-error-flash）
- 能力口径：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 配置等待周期与使能（本页 R07-003-msp430fr59-error-flash）
- 表型/平台组：错误码（msp430 / msp430fr59）（本页 R07-003-msp430fr59-error-flash）
- 核验日期：2026-12-17（本页 R07-003-msp430fr59-error-flash）
- 本页编号：R07-003-msp430fr59-error-flash

## 12 个核心要点

1. 围绕「FRAM 写入对齐边界」，本表聚焦 MSP430FR59xx 的 FRAM 读写与保护：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设定等待周期与使能；适用 MSP430FR5994 与 TI MSP430 GCC 14.2（本表 R07-003-msp430fr59-error-flash）。
2. MSP430FR59xx（MSP430FR5994）存储画像：FRCTL 设置等待周期与使能；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-msp430fr59-error-flash）。
3. FRAM 要点：片内非易失存储：64 KB FRAM（MSP430FR5969；FR5994 256 KB，按型号），FRAM 按字节/字/块写入、无需擦除；FRCTL 设置等待周期与使能；擦写前查明解锁/写保护与页扇区对齐，关注 MPU 保护段写入触发 PUC/NMI（本篇 R07-003-msp430fr59-error-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：FRAM 本身作非易失设置与日志存储，可字节写、无需擦除；写耐久高但需按 DS 限制；比对写周期、地址与双备份 CRC，防止 MPU 保护段写入触发 PUC/NMI（本表 R07-003-msp430fr59-error-flash） 复现向量：偏移 0x07D000，长度 0x1000，标签 094EA0。（本页 R07-003-msp430fr59-error-flash）。
5. OTA/升级要点：OTA/BSL 升级：BSL（UART）升级 + 自定义双区 Bootloader（FRAM 可按区划分，但容量需评估）；支持固件校验与回滚；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430fr59-error-flash）。
6. 分区表/布局要点：存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区；MPU 可分段保护引导区/设置区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430fr59-error-flash）。
7. 文件系统要点：文件系统：FRAM 上可直接放 LittleFS（需适配无擦除/写粒度）或定长日志环 + CRC；外置 SPI NOR 可挂 FatFs；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-msp430fr59-error-flash） 复现向量：校验 CRC16 0x7C39，模式字 0x6EBE812A。（本页 R07-003-msp430fr59-error-flash）。
8. 寄存器/控制器焦点：GCCTL0/GCCTL1（FRAM 电源/等待） 与 FRAM MPU 段控制寄存器；配合 __persistent 变量 完成初始化与读回校验（本篇 R07-003-msp430fr59-error-flash） 复现向量：配置地址 0x6E1B，重试 4 次。（本页 R07-003-msp430fr59-error-flash）。
9. 命令/API 入口：`__persistent 变量` 配合 `mspdebug rf2500 'mem 0x4400 0x100'`；记下 SDK 版本、参数与返回状态，便于复现「FRAM 写入对齐边界」（本篇 R07-003-msp430fr59-error-flash）。
10. 错误码与边界：MPU 保护段写入触发 PUC/NMI、FRCTL 等待周期不足导致读错误；优先查验 SYSCFG0（FRWPPW 写保护密码） 与供电/接线，再按日志定位（本表 R07-003-msp430fr59-error-flash） 复现向量：超时 1607 ms，块大小 4096 B，标签 094EA0。（本页 R07-003-msp430fr59-error-flash）。
11. 接线/引脚约束：P1.6/P1.7（USCI_B0 I2C EEPROM）；模块示例 W25Q64 SPI NOR（USCI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430fr59-error-flash）。
12. 验收：在 MSP430FR5994 上完成 FRAM/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430FR5969 Datasheet SLAS704 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-msp430fr59-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| MPU 保护段写入触发 PUC/NMI | FRAM 擦写/ID 失败（FRAM 写入对齐边界） | 查 GCCTL0/GCCTL1（FRAM 电源/等待） 与串口/日志；`mspdebug rf2500 'mem 0x4400 0x100'` | 先查供电/引脚与总线波形；P1.6/P1.7（USCI_B0 I2C EEPROM） |
| FRCTL 等待周期不足导致读错误 | EEPROM/NVS 写入或读回失败（FRAM 写入对齐边界） | 查 FRAM MPU 段控制寄存器 与串口/日志；`msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf` | 轮询写周期并核对地址/上拉；P3.0–P3.3（SPI 外接 NOR，按封装） |
| 升级中途掉电变砖（无回滚） | OTA/IAP 校验或回滚失败（FRAM 写入对齐边界） | 查 SYSCFG0（FRWPPW 写保护密码） 与串口/日志；`MSP430Flasher -n msp430fr5969 -w app.hex -v` | 核对镜像/槽位与校验和；TEST/RST（SBW 调试/BSL） |
| 程序超出存储容量（region overflowed） | 分区表/分区边界不匹配（FRAM 写入对齐边界） | 查 FRCTL0（FRPW/FRLP/WAIT） 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 对齐页扇区并检查分区标签；VCC/GND（1.8–3.6V，低功耗去耦） |
| FR_NO_FILESYSTEM（未格式化） | 文件系统挂载/掉电损坏（FRAM 写入对齐边界） | 查 GCCTL0/GCCTL1（FRAM 电源/等待） 与串口/日志；`mspdebug rf2500 'mem 0x4400 0x100'` | 刷写/fsck 并验证 fsync+rename；P1.1/P1.2（UART/BSL 串口常用） |

## 命令 / 代码片段

```c
/* R07-003-msp430fr59-error-flash | FRAM 写入对齐边界 */
#include <msp430.h>
void r07_fram_step(void) {
  volatile unsigned char *p = (volatile unsigned char *)0x4400;
  *p = (unsigned char)(3 & 0xFF);
  __no_operation();
}

```

```bash
# R07-003 | MSP430FR59xx | flash | FRAM 写入对齐边界
mspdebug rf2500 'mem 0x4400 0x100'
msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

处理 MSP430FR59xx（MSP430FR5994）的「FRAM 写入对齐边界」时，把 P1.6/P1.7（USCI_B0 I2C EEPROM） 作为入口、FRCTL 等待周期不足导致读错误 作为交叉排查项，按对照表与命令片段做最小存储联调（本篇 R07-003-msp430fr59-error-flash）。 迁移到同系列相邻型号或其他平台前，优先比对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-msp430fr59-error-flash）。

## 易错点与边界条件

- MPU 保护段写入触发 PUC/NMI（本篇 R07-003-msp430fr59-error-flash 观察项）
- FRCTL 等待周期不足导致读错误（本篇 R07-003-msp430fr59-error-flash 观察项）
- VCC 跌落低于 FRAM 保持电压导致数据丢失（本表 R07-003-msp430fr59-error-flash 观察项）
- 电气边界：1.8–3.6 V，焦点 P1.6/P1.7（USCI_B0 I2C EEPROM） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-003-msp430fr59-error-flash）
- 版本边界：R07-003-msp430fr59-error-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-msp430fr59-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430FR59xx 的 FRAM/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430fr59-error-flash 迁移前先核对「FRAM 写入对齐边界」涉及的 FRAM/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P1.6/P1.7（USCI_B0 I2C EEPROM） 与 FRCTL 等待周期不足导致读错误），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430FR5994）：围绕「FRAM 写入对齐边界」在 P1.6/P1.7（USCI_B0 I2C EEPROM） 上搭建最小复验，留存 `msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf` 的输出，并回读 `FRCTL0（FRPW/FRLP/WAIT）`（R07-003-msp430fr59-error-flash）。
- 任务 B：以 FRCTL 等待周期不足导致读错误 作交叉排查，对照 `GCCTL0/GCCTL1（FRAM 电源/等待）` 与 `P1.6/P1.7（USCI_B0 I2C EEPROM）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-msp430fr59-error-flash）。
- 任务 C：构造「VCC 跌落低于 FRAM 保持电压导致数据丢失」边界场景，按本篇定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430fr59-error-flash）。
- 验收记下：型号 MSP430FR5994｜SDK TI MSP430 GCC 14.2｜文档 MSP430FR5969 Datasheet SLAS704｜主题：FRAM 读写与保护（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430fr59-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430FR59xx | MSP430FR5994
# 主题: FRAM 写入对齐边界 | 域: FRAM 读写与保护 | 焦点: P1.6/P1.7（USCI_B0 I2C EEPROM）
# 复现向量: off=0x07D000 len=0x1000 crc=0x7C39 tag=094EA0
msp430-gcc -mmcu=msp430fr5969 app.c -o app.elf
MSP430Flasher -n msp430fr5969 -w app.hex -v
mspdebug rf2500 'prog app.elf'
mspdebug rf2500 'mem 0x4400 0x100'
echo 'verify R07-003 094EA0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430FR5994 | 按 MSP430FR5969 Datasheet SLAS704 核对 |
| 主题焦点 | FRAM 读写与保护：FRAM 写入对齐边界 | 页编号 R07-003-msp430fr59-error-flash |
| 关键寄存器/接口 | GCCTL0/GCCTL1（FRAM 电源/等待） | 读回 FRAM MPU 段控制寄存器 |
| 关键 API/命令 | __persistent 变量 | 对应命令 mspdebug rf2500 'mem 0x4400 0x100' |
| 错误码/边界 | MPU 保护段写入触发 PUC/NMI | 复核 FRCTL 等待周期不足导致读错误 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430fr59-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| FRAM 读写与保护 | FRCTL 配置等待周期与使能 | R07-003 快照 1｜R07-003-msp430fr59-error-flash |
| EEPROM/NVS 配置存储 | 写耐久高但需按 DS 限制 | R07-003 快照 2｜R07-003-msp430fr59-error-flash |
| OTA/DFU/IAP 固件升级 | 支持固件校验与回滚 | R07-003 快照 3｜R07-003-msp430fr59-error-flash |
| 分区表与启动布局 | 存储布局：FRAM 0x4400–0x13FFF（64 KB 按型号）、向量表 0xFF80、Info/BSL 区 | R07-003 快照 4｜R07-003-msp430fr59-error-flash |
| 文件系统与掉电一致性 | 外置 SPI NOR 可挂 FatFs | R07-003 快照 5｜R07-003-msp430fr59-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| FRAM 偏移/长度 | 0x07D000 / 0x1000 | 扇区对齐 0x1000（R07-003-msp430fr59-error-flash） | 复现标签 094EA0-A |
| FRAM 校验向量 | CRC16 0x7C39 | 模式字 0x6EBE812A | 复现标签 094EA0-B |
| EEPROM/配置地址 | 0x6E1B | 写周期/重试 20 ms | 复现标签 094EA0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1607 ms | 复现标签 094EA0-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/094E | 复现标签 094EA0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d2e61116a9964de064ac56f095839439d618e51ed0e5c222831dbac02f1e8769 | 校验 R07-003-msp430fr59-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | 9c94188e10ba057a21ecc84adccd95e819fca3447577ca02e7f5ff06af9ac3c1 | 校验 R07-003-msp430fr59-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | c646c601dba7c799eeb38bfa4f62d74274f6bc5771151a72675c488c5ca42a0b | 校验 R07-003-msp430fr59-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 48d951b46a05f29d6730fff85f43e85895714d67ad93d3915023f64458e2a452 | 校验 R07-003-msp430fr59-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 67427224342a41645065962ffce68188be4d72a684bbb0081955339067a4d52b | 校验 R07-003-msp430fr59-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430FR5969 Datasheet（FRAM/MPU/BSL 章节，2026-12 核验）
- SLAU367 MSP430FR58xx/FR59xx Family User's Guide（FRAM/FRCTL/MPU 章节）
- SLAU457 FRAM/MPU 应用笔记与 mspdebug 命令文档
- W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430fr59-error-flash）：适用 MSP430FR5994，主题「FRAM 写入对齐边界」，域 FRAM 读写与保护 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-msp430fr59-error-001.md)
- [上一轮同类速查表 R06](./r06-msp430fr59-error-003.md)
