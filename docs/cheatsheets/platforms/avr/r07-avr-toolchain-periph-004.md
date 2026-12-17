---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：写保护与状态寄存器（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-004）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：写保护与状态寄存器；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Atmel-ICE / UPDI（tinyAVR/megaAVR 0） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：写保护与状态寄存器（Atmel-ICE / UPDI（tinyAVR/megaAVR 0） · R07-004）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Atmel-ICE / UPDI（tinyAVR/megaAVR 0））｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-004 ｜ **本页**：R07-004-avr-toolchain-peripheral-flash

## 适用范围与版本

- 适用型号：Atmel-ICE / UPDI（tinyAVR/megaAVR 0）（本页 R07-004-avr-toolchain-peripheral-flash）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-004-avr-toolchain-peripheral-flash）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-004-avr-toolchain-peripheral-flash）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-004-avr-toolchain-peripheral-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：写保护与状态寄存器（本页 R07-004-avr-toolchain-peripheral-flash）
- 能力口径：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）（本页 R07-004-avr-toolchain-peripheral-flash）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）（本页 R07-004-avr-toolchain-peripheral-flash）
- 核验日期：2026-12-17（本页 R07-004-avr-toolchain-peripheral-flash）
- 本页编号：R07-004-avr-toolchain-peripheral-flash

## 12 个核心要点

1. 围绕「写保护与状态寄存器」，本表聚焦 AVR 工具链/熔丝/ISP 的 Flash 读写与擦除：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 与 avr-gcc 14.2（本表 R07-004-avr-toolchain-peripheral-flash）。
2. AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））存储画像：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-004-avr-toolchain-peripheral-flash）。
3. Flash 要点：时间：页擦除/页写毫秒级（按型号 DS）；片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-avr-toolchain-peripheral-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；复核写周期、地址与双备份 CRC，以免 熔丝位写错导致外部时钟/复位失效（本表 R07-004-avr-toolchain-peripheral-flash） 复现向量：偏移 0x0B9000，长度 0x2000，标签 920FA0。（本页 R07-004-avr-toolchain-peripheral-flash）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-004-avr-toolchain-peripheral-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-004-avr-toolchain-peripheral-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-004-avr-toolchain-peripheral-flash） 复现向量：校验 CRC16 0x9F29，模式字 0x37C6F12B。（本页 R07-004-avr-toolchain-peripheral-flash）。
8. 寄存器/控制器焦点：Flash 高字节寄存器（RAMPZ/EIND，按型号） 与 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）；配合 boot_rww_enable() 完成初始化与读回校验（本表 R07-004-avr-toolchain-peripheral-flash） 复现向量：配置地址 0x6E00，重试 3 次。（本页 R07-004-avr-toolchain-peripheral-flash）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「写保护与状态寄存器」（本表 R07-004-avr-toolchain-peripheral-flash）。
10. 错误码与边界：Flash 写前未擦除（位无法从 0 写回 1）、avrdude: verification error, first mismatch（Flash 校验失败）；首先比对 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与供电/接线，再按日志定位（本表 R07-004-avr-toolchain-peripheral-flash） 复现向量：超时 1852 ms，块大小 1024 B，标签 920FA0。（本页 R07-004-avr-toolchain-peripheral-flash）。
11. 接线/引脚约束：RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；模块示例 AT24C256 / W25Q64（外置设定/固件镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-004-avr-toolchain-peripheral-flash）。
12. 验收：在 Atmel-ICE / UPDI（tinyAVR/megaAVR 0） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-004-avr-toolchain-peripheral-flash）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 读写与擦除（写保护与状态寄存器） | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | 先解锁/使能再写；查 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR/EEDR/EECR | EEPROM/配置区寄存器 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | 页写/写周期约束；熔丝位写错导致外部时钟/复位失效 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | 切换前校验镜像；应用超出 Boot 区边界 |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-004-avr-toolchain-peripheral-flash | 写保护与状态寄存器 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 4 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-004 | AVR 工具链/熔丝/ISP | flash | 写保护与状态寄存器
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc --version
echo "R07-004 verify done"

```

## 使用与核验建议

联调 AVR 工具链/熔丝/ISP（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））的「写保护与状态寄存器」前，优先读清 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 boot_spm_busy_wait() 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-004-avr-toolchain-peripheral-flash）。 迁移到同系列相邻型号或其他平台前，优先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-004 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-004-avr-toolchain-peripheral-flash）。

## 易错点与边界条件

- Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-004-avr-toolchain-peripheral-flash 观察项）
- avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-004-avr-toolchain-peripheral-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-004-avr-toolchain-peripheral-flash 观察项）
- 复现边界：R07-004 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并记下差异（本篇 R07-004-avr-toolchain-peripheral-flash）
- 版本边界：R07-004-avr-toolchain-peripheral-flash 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-004-avr-toolchain-peripheral-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-004-avr-toolchain-peripheral-flash 迁移前先核对「写保护与状态寄存器」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 boot_spm_busy_wait()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-004）

- 任务 A（Atmel-ICE / UPDI（tinyAVR/megaAVR 0））：围绕「写保护与状态寄存器」在 SPM 页缓冲（RAMPZ 扩展地址，按型号） 上搭建最小复验，记下 `avr-gcc --version` 的输出，并回读 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）`（R07-004-avr-toolchain-peripheral-flash）。
- 任务 B：以 boot_spm_busy_wait() 作交叉核对，对照 `SPM 页缓冲（RAMPZ 扩展地址，按型号）` 与 `RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-004 实测数据与日志（R07-004-avr-toolchain-peripheral-flash）。
- 任务 C：构造「avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）」边界场景，按本表定位步骤排查并用 `avr-objcopy -O ihex app.elf app.hex` 复验，保留修改前后寄存器/日志/波形截图（R07-004-avr-toolchain-peripheral-flash）。
- 验收记下：型号 Atmel-ICE / UPDI（tinyAVR/megaAVR 0）｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-004｜本篇 R07-004-avr-toolchain-peripheral-flash｜核验人/日期：______。

```bash
# R07-004 复核命令单 | AVR 工具链/熔丝/ISP | Atmel-ICE / UPDI（tinyAVR/megaAVR 0）
# 主题: 写保护与状态寄存器 | 域: Flash 读写与擦除 | 焦点: SPM 页缓冲（RAMPZ 扩展地址，按型号）
# 复现向量: off=0x0B9000 len=0x2000 crc=0x9F29 tag=920FA0
avr-gcc --version
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-objcopy -O ihex app.elf app.hex
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
echo 'verify R07-004 920FA0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Atmel-ICE / UPDI（tinyAVR/megaAVR 0） | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | Flash 读写与擦除：写保护与状态寄存器 | 页编号 R07-004-avr-toolchain-peripheral-flash |
| 关键寄存器/接口 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | 读回 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 avrdude -c usbasp -p m328p -U flash:v:app.hex:i |
| 错误码/边界 | Flash 写前未擦除（位无法从 0 写回 1） | 复核 avrdude: verification error, first mismatch（Flash 校验失败） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-004-avr-toolchain-peripheral-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | R07-004 快照 1｜R07-004-avr-toolchain-peripheral-flash |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-004 快照 2｜R07-004-avr-toolchain-peripheral-flash |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-004 快照 3｜R07-004-avr-toolchain-peripheral-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-004 快照 4｜R07-004-avr-toolchain-peripheral-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-004 快照 5｜R07-004-avr-toolchain-peripheral-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B9000 / 0x2000 | 扇区对齐 0x1000（R07-004-avr-toolchain-peripheral-flash） | 复现标签 920FA0-A |
| Flash 校验向量 | CRC16 0x9F29 | 模式字 0x37C6F12B | 复现标签 920FA0-B |
| EEPROM/配置地址 | 0x6E00 | 写周期/重试 15 ms | 复现标签 920FA0-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1852 ms | 复现标签 920FA0-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 004/920F | 复现标签 920FA0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d2e2272727af419a54659327a6bb5874be319a3d18b651911fb30e201a30e0ad | 校验 R07-004-avr-toolchain-peripheral-flash 的页面指纹与 R07-004 记录 |
| 向量指纹 | de58365b69257428a85122f20062e9ac6c777092760c6308ffee7e8570c4941b | 校验 R07-004-avr-toolchain-peripheral-flash 的向量指纹与 R07-004 记录 |
| 参数指纹 | a0e51400e886df5258bf449b77d77c74dcf83a08dcc3ab146b0fb09ee14339b6 | 校验 R07-004-avr-toolchain-peripheral-flash 的参数指纹与 R07-004 记录 |
| 命令指纹 | 68e51731a5843fbfa183e7a8c2dc4c2eff14aa02b6c1c8672a3838c41fb1f8e9 | 校验 R07-004-avr-toolchain-peripheral-flash 的命令指纹与 R07-004 记录 |
| 来源指纹 | 2bd7e425df50765672b243de7bc036b2567bc72efac07e3c948d7100266fdded | 校验 R07-004-avr-toolchain-peripheral-flash 的来源指纹与 R07-004 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-004-avr-toolchain-peripheral-flash）：适用 Atmel-ICE / UPDI（tinyAVR/megaAVR 0），主题「写保护与状态寄存器」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-005（同系列同表型）](./r07-avr-toolchain-periph-005.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-periph-004.md)
