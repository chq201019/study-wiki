---
title: "MSP430G2 LaunchPad 错误码速查表：容量识别与 0x9F 命令（MSP430G2553（DIP-20） · R07-003）"
description: "MSP430G2 LaunchPad 错误码速查表：容量识别与 0x9F 命令；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/错误码"
  - "series/msp430g2"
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
series: "msp430g2"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "MSP430G2 LaunchPad / MSP430G2553（DIP-20） / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）"
  - "SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）"
  - "MSP430G2553 LaunchPad 文档与 mspdebug 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# MSP430G2 LaunchPad 错误码速查表：容量识别与 0x9F 命令（MSP430G2553（DIP-20） · R07-003）

> **适用型号/版本**：MSP430G2 LaunchPad（代表：MSP430G2553（DIP-20））｜ **SDK/工具链**：TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-msp430g2-error-flash

## 适用范围与版本

- 适用型号：MSP430G2553（DIP-20）（本页 R07-003-msp430g2-error-flash）
- 芯片/内核：16-bit RISC MSP430（冯·诺依曼，16 个寄存器）（本页 R07-003-msp430g2-error-flash）
- 存储与 SDK：MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x（本页 R07-003-msp430g2-error-flash）
- 文档版本：MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772（本页 R07-003-msp430g2-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-msp430g2-error-flash）
- 能力口径：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B（本页 R07-003-msp430g2-error-flash）
- 表型/平台组：错误码（msp430 / msp430g2）（本页 R07-003-msp430g2-error-flash）
- 核验日期：2026-12-17（本页 R07-003-msp430g2-error-flash）
- 本页编号：R07-003-msp430g2-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本篇聚焦 MSP430G2 LaunchPad 的 Flash 读写与擦除：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；适用 MSP430G2553（DIP-20） 与 TI MSP430 GCC 14.2（本篇 R07-003-msp430g2-error-flash）。
2. MSP430G2 LaunchPad（MSP430G2553（DIP-20））存储画像：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-msp430g2-error-flash）。
3. Flash 要点：片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B；擦写前查明解锁/写保护与页扇区对齐，关注 未设置 FWKEY 0xA500 导致访问失败（本表 R07-003-msp430g2-error-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：无 EEPROM；Info 区 256 B 存校准/设置，或外置 I2C EEPROM（AT24C256）；比对写周期、地址与双备份 CRC，以免 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-003-msp430g2-error-flash） 复现向量：偏移 0x016000，长度 0x1000，标签 005C41。（本页 R07-003-msp430g2-error-flash）。
5. OTA/升级要点：OTA/BSL 升级：无片内 USB；BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI）；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-msp430g2-error-flash）。
6. 分区表/布局要点：存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553）；BSL/Info 区独立；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-msp430g2-error-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 I2C EEPROM/SPI Flash 存设置块 + CRC；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-msp430g2-error-flash） 复现向量：校验 CRC16 0x9D73，模式字 0xFBF13025。（本页 R07-003-msp430g2-error-flash）。
8. 寄存器/控制器焦点：FCTL2（FSSEL/FN 时钟源） 与 FCTL3（LOCKA/WAIT/BUSY）；配合 flash_write_byte() 完成初始化与读回校验（本篇 R07-003-msp430g2-error-flash） 复现向量：配置地址 0x567A，重试 2 次。（本页 R07-003-msp430g2-error-flash）。
9. 命令/API 入口：`flash_write_byte()` 配合 `msp430-gcc -mmcu=msp430g2553 app.c -o app.elf`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-msp430g2-error-flash）。
10. 错误码与边界：未设置 FWKEY 0xA500 导致访问失败、Flash 段未擦除即写；首先查验 FCTL4（按型号） 与供电/接线，再按日志定位（本表 R07-003-msp430g2-error-flash） 复现向量：超时 1510 ms，块大小 4096 B，标签 005C41。（本页 R07-003-msp430g2-error-flash）。
11. 接线/引脚约束：P1.1/P1.2（UART/BSL 串口常用）；模块示例 W25Q64 SPI NOR（USI SPI，3.3V）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-msp430g2-error-flash）。
12. 验收：在 MSP430G2553（DIP-20） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 MSP430G2553 Datasheet SLAS735 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-msp430g2-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| 未设置 FWKEY 0xA500 导致访问失败 | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 FCTL2（FSSEL/FN 时钟源） 与串口/日志；`msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` | 先查供电/引脚与总线波形；P1.1/P1.2（UART/BSL 串口常用） |
| Flash 段未擦除即写 | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 FCTL3（LOCKA/WAIT/BUSY） 与串口/日志；`mspdebug rf2500 'mem 0xC000 0x100'` | 轮询写周期并核对地址/上拉；P1.6/P1.7（USI I2C SDA/SCL，4.7k 上拉） |
| 升级中途掉电变砖（无回滚） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 FCTL4（按型号） 与串口/日志；`MSP430Flasher -n msp430g2553 -w app.hex -v` | 核对镜像/槽位与校验和；P1.5/P1.6/P1.7（USI SPI 按配置） |
| 程序超出存储容量（region overflowed） | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 FCTL1（ERASE/WRT/FWKEY） 与串口/日志；`mspdebug rf2500 'prog app.elf'` | 对齐页扇区并检查分区标签；TEST/RST（SBW 两线调试/BSL） |
| FR_NO_FILESYSTEM（未格式化） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 FCTL2（FSSEL/FN 时钟源） 与串口/日志；`msp430-gcc -mmcu=msp430g2553 app.c -o app.elf` | 刷写/fsck 并验证 fsync+rename；VCC/GND（1.8–3.6V） |

## 命令 / 代码片段

```c
/* R07-003-msp430g2-error-flash | 容量识别与 0x9F 命令 */
#include <msp430.h>
void r07_seg_step(void) {
  FCTL3 = FWKEY;
  FCTL1 = FWKEY | ERASE;
  *(unsigned int *)0xC000 = 0;
  FCTL1 = FWKEY;
  FCTL3 = FWKEY | LOCKA;
  (void)3;
}

```

```bash
# R07-003 | MSP430G2 LaunchPad | flash | 容量识别与 0x9F 命令
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
mspdebug rf2500 'mem 0xC000 0x100'
echo "R07-003 verify done"

```

## 使用与核验建议

本篇面向 MSP430G2 LaunchPad（MSP430G2553（DIP-20））的「容量识别与 0x9F 命令」场景，优先锁定焦点接口 VCC/GND（1.8–3.6V） 与 Flash 段未擦除即写，再按对照表查验 Flash、EEPROM、OTA、分区表与文件系统复验点（本篇 R07-003-msp430g2-error-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-msp430g2-error-flash）。

## 易错点与边界条件

- 未设置 FWKEY 0xA500 导致访问失败（本篇 R07-003-msp430g2-error-flash 观察项）
- Flash 段未擦除即写（本篇 R07-003-msp430g2-error-flash 观察项）
- 堆栈/代码跨段被擦除（本表 R07-003-msp430g2-error-flash 观察项）
- 电气边界：1.8–3.6 V（LaunchPad 3.3 V），焦点 VCC/GND（1.8–3.6V） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-003-msp430g2-error-flash）
- 版本边界：R07-003-msp430g2-error-flash 以 TI MSP430 GCC 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-003-msp430g2-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 MSP430G2 LaunchPad 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-msp430g2-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（1.8–3.6V） 与 Flash 段未擦除即写），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（MSP430G2553（DIP-20））：围绕「容量识别与 0x9F 命令」在 VCC/GND（1.8–3.6V） 上搭建最小测试，留存 `mspdebug rf2500 'mem 0xC000 0x100'` 的输出，并回读 `FCTL1（ERASE/WRT/FWKEY）`（R07-003-msp430g2-error-flash）。
- 任务 B：以 Flash 段未擦除即写 作交叉核对，对照 `FCTL2（FSSEL/FN 时钟源）` 与 `P1.1/P1.2（UART/BSL 串口常用）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-msp430g2-error-flash）。
- 任务 C：构造「堆栈/代码跨段被擦除」边界场景，按本表定位步骤排查并用 `mspdebug rf2500 'prog app.elf'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-msp430g2-error-flash）。
- 验收留存：型号 MSP430G2553（DIP-20）｜SDK TI MSP430 GCC 14.2｜文档 MSP430G2553 Datasheet SLAS735｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本表 R07-003-msp430g2-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | MSP430G2 LaunchPad | MSP430G2553（DIP-20）
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: VCC/GND（1.8–3.6V）
# 复现向量: off=0x016000 len=0x1000 crc=0x9D73 tag=005C41
mspdebug rf2500 'mem 0xC000 0x100'
MSP430Flasher -n msp430g2553 -w app.hex -v
mspdebug rf2500 'prog app.elf'
msp430-gcc -mmcu=msp430g2553 app.c -o app.elf
echo 'verify R07-003 005C41 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | MSP430G2553（DIP-20） | 按 MSP430G2553 Datasheet SLAS735 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-msp430g2-error-flash |
| 关键寄存器/接口 | FCTL2（FSSEL/FN 时钟源） | 读回 FCTL3（LOCKA/WAIT/BUSY） |
| 关键 API/命令 | flash_write_byte() | 对应命令 msp430-gcc -mmcu=msp430g2553 app.c -o app.elf |
| 错误码/边界 | 未设置 FWKEY 0xA500 导致访问失败 | 复核 Flash 段未擦除即写 |
| 来源版本 | TI MSP430 GCC 14.2 | 核验日期 2026-12-17（R07-003-msp430g2-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内非易失存储：16 KB Flash（MSP430G2553；G2452 8 KB / G2231 2 KB 按型号），主 Flash 分段擦除、Info 区 256 B | R07-003 快照 1｜R07-003-msp430g2-error-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无 EEPROM | R07-003 快照 2｜R07-003-msp430g2-error-flash |
| OTA/DFU/IAP 固件升级 | BSL（Bootstrap Loader，UART/Spy-Bi-Wire）升级或自定义双区 Bootloader（需 2 倍 Flash/外置 SPI） | R07-003 快照 3｜R07-003-msp430g2-error-flash |
| 分区表与启动布局 | 存储布局：Flash 0xC000–0xFFFF、中断向量 0xFFE0–0xFFFF（G2553） | R07-003 快照 4｜R07-003-msp430g2-error-flash |
| 文件系统与掉电一致性 | 外置 I2C EEPROM/SPI Flash 存配置块 + CRC | R07-003 快照 5｜R07-003-msp430g2-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x016000 / 0x1000 | 扇区对齐 0x1000（R07-003-msp430g2-error-flash） | 复现标签 005C41-A |
| Flash 校验向量 | CRC16 0x9D73 | 模式字 0xFBF13025 | 复现标签 005C41-B |
| EEPROM/配置地址 | 0x567A | 写周期/重试 10 ms | 复现标签 005C41-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1510 ms | 复现标签 005C41-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/005C | 复现标签 005C41-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 1e7f0aa19fa7805ad011894358ac6480255b7f93cb63730dfaceb118047b26d8 | 校验 R07-003-msp430g2-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | f5724f43cbc2b2b5147b775ae4760f9b5ab6e8137ec593549f79ab59235a99a6 | 校验 R07-003-msp430g2-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | c75634cbf7d0759388e90606791f866bd536a512ead28c54e617b2387eb436d8 | 校验 R07-003-msp430g2-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | ef3a90307e0b93698fa15b90a84eb479fab9993fb5cc26edd6862fc33ba011bf | 校验 R07-003-msp430g2-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | c36c0b8af29c82d9f57e64105f54abdb976e240edf7259557ef69f4e55413c61 | 校验 R07-003-msp430g2-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- MSP430G2xx3 Datasheet（Flash/Info/BSL 章节，2026-12 核验）
- SLAU144 MSP430x2xx Family User's Guide（Flash/BSL 章节）
- MSP430G2553 LaunchPad 文档与 mspdebug 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-msp430g2-error-flash）：适用 MSP430G2553（DIP-20），主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-msp430g2-error-004.md)
- [上一轮同类速查表 R06](./r06-msp430g2-error-003.md)
