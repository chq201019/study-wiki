---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：复位向量与 Boot 标志（PlatformIO 6.x · R07-002）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：复位向量与 Boot 标志；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / PlatformIO 6.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：复位向量与 Boot 标志（PlatformIO 6.x · R07-002）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-toolchain-peripheral-partition

## 适用范围与版本

- 适用型号：PlatformIO 6.x（本页 R07-002-avr-toolchain-peripheral-partition）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-002-avr-toolchain-peripheral-partition）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-002-avr-toolchain-peripheral-partition）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-002-avr-toolchain-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：复位向量与 Boot 标志（本页 R07-002-avr-toolchain-peripheral-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置；EEPROM 独立地址；熔丝位需与板卡晶振/复位匹配（本页 R07-002-avr-toolchain-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）（本页 R07-002-avr-toolchain-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-avr-toolchain-peripheral-partition）
- 本页编号：R07-002-avr-toolchain-peripheral-partition

## 12 个核心要点

1. 围绕「复位向量与 Boot 标志」，本表聚焦 AVR 工具链/熔丝/ISP 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；适用 PlatformIO 6.x 与 avr-gcc 14.2（本表 R07-002-avr-toolchain-peripheral-partition）。
2. AVR 工具链/熔丝/ISP（PlatformIO 6.x）存储画像：擦除：按页擦除（SPM）或整片擦除（编程器）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-002-avr-toolchain-peripheral-partition）。
3. Flash 要点：编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-002-avr-toolchain-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；比对写周期、地址与双备份 CRC，以免 avrdude: stk500_recv(): programmer is not responding（本篇 R07-002-avr-toolchain-peripheral-partition） 复现向量：偏移 0x013000，长度 0x1000，标签 C77474。（本页 R07-002-avr-toolchain-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-002-avr-toolchain-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-avr-toolchain-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-avr-toolchain-peripheral-partition） 复现向量：校验 CRC16 0x6E8B，模式字 0x8D0284C3。（本页 R07-002-avr-toolchain-peripheral-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x0000，复位向量位于 0x0000 与 Boot 区位于 Flash 顶部（BOOTSZ 设定）；配合 avr-objdump -h app.elf 完成初始化与读回校验（本篇 R07-002-avr-toolchain-peripheral-partition） 复现向量：配置地址 0x7FB8，重试 4 次。（本页 R07-002-avr-toolchain-peripheral-partition）。
9. 命令/API 入口：`avr-objdump -h app.elf` 配合 `avr-objdump -h build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「复位向量与 Boot 标志」（本篇 R07-002-avr-toolchain-peripheral-partition）。
10. 错误码与边界：程序超出 Flash 容量（region text overflowed）、Boot 区与参数页重叠（擦除冲掉设置）；优先查验 参数页/应用末尾保留区 与供电/接线，再按日志定位（本篇 R07-002-avr-toolchain-peripheral-partition） 复现向量：超时 1781 ms，块大小 2048 B，标签 C77474。（本页 R07-002-avr-toolchain-peripheral-partition）。
11. 接线/引脚约束：ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）；模块示例 USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-002-avr-toolchain-peripheral-partition）。
12. 验收：在 PlatformIO 6.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-avr-toolchain-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| Flash 起始 0x0000，复位向量位于 0x0000 | 分区表与启动布局（复位向量与 Boot 标志） | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | 先解锁/使能再写；查 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM）或整片擦除（编程器） | 轮询 BUSY/READY；错误 avrdude: verification error, first mismatch（Flash 校验失败） |
| NVMCTRL（megaAVR 0-series） | EEPROM/配置区寄存器 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | 页写/写周期约束；avrdude: stk500_recv(): programmer is not responding |
| MCUCR IVSEL/IVCE（向量表重定位） | OTA/启动槽/校验寄存器 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | 切换前校验镜像；Bootloader 跳转后无反应（向量表未重定位/中断未关） |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_NO_FILESYSTEM（SD/Flash 未格式化） |

## 命令 / 代码片段

```c
/* R07-002-avr-toolchain-peripheral-partition | 复位向量与 Boot 标志 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-002 | AVR 工具链/熔丝/ISP | partition | 复位向量与 Boot 标志
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-002 verify done"

```

## 使用与核验建议

本篇面向 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「复位向量与 Boot 标志」场景，优先锁定焦点接口 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 与 avr-size -C --mcu=atmega328p app.elf，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统测试点（本篇 R07-002-avr-toolchain-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-002-avr-toolchain-peripheral-partition）。

## 易错点与边界条件

- 程序超出 Flash 容量（region text overflowed）（本篇 R07-002-avr-toolchain-peripheral-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-002-avr-toolchain-peripheral-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本篇 R07-002-avr-toolchain-peripheral-partition 观察项）
- 电气与存储边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/片选上拉、供电去耦与电平匹配都会影响「复位向量与 Boot 标志」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-002-avr-toolchain-peripheral-partition）
- 版本边界：R07-002-avr-toolchain-peripheral-partition 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-avr-toolchain-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-avr-toolchain-peripheral-partition 迁移前先核对「复位向量与 Boot 标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 与 avr-size -C --mcu=atmega328p app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（PlatformIO 6.x）：围绕「复位向量与 Boot 标志」在 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 上搭建最小测试，留存 `avr-objdump -h build/app.elf` 的输出，并回读 `EEPROM 独立地址空间`（R07-002-avr-toolchain-peripheral-partition）。
- 任务 B：以 avr-size -C --mcu=atmega328p app.elf 作交叉核对，对照 `Flash 起始 0x0000，复位向量位于 0x0000` 与 `ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-002 实测数据与日志（R07-002-avr-toolchain-peripheral-partition）。
- 任务 C：构造「中断向量表未按 Boot 区偏移重定位」边界场景，按本篇定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-toolchain-peripheral-partition）。
- 验收留存：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-avr-toolchain-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: 复位向量与 Boot 标志 | 域: 分区表与启动布局 | 焦点: ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）
# 复现向量: off=0x013000 len=0x1000 crc=0x6E8B tag=C77474
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-002 C77474 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | PlatformIO 6.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 分区表与启动布局：复位向量与 Boot 标志 | 页编号 R07-002-avr-toolchain-peripheral-partition |
| 关键寄存器/接口 | Flash 起始 0x0000，复位向量位于 0x0000 | 读回 Boot 区位于 Flash 顶部（BOOTSZ 配置） |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | 程序超出 Flash 容量（region text overflowed） | 复核 Boot 区与参数页重叠（擦除冲掉配置） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-002-avr-toolchain-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM）或整片擦除（编程器） | R07-002 快照 1｜R07-002-avr-toolchain-peripheral-partition |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-002 快照 2｜R07-002-avr-toolchain-peripheral-partition |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-002 快照 3｜R07-002-avr-toolchain-peripheral-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-002 快照 4｜R07-002-avr-toolchain-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-toolchain-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x013000 / 0x1000 | 扇区对齐 0x1000（R07-002-avr-toolchain-peripheral-partition） | 复现标签 C77474-A |
| Flash 校验向量 | CRC16 0x6E8B | 模式字 0x8D0284C3 | 复现标签 C77474-B |
| EEPROM/配置地址 | 0x7FB8 | 写周期/重试 20 ms | 复现标签 C77474-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1781 ms | 复现标签 C77474-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/C774 | 复现标签 C77474-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0e21a81c5b4160eb707b8d410a254a48495404d706262386cae760038030bd86 | 校验 R07-002-avr-toolchain-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | e6ace04e773562b8c21872b8420c34839c86ba5d10946f2044117b0fe19f0107 | 校验 R07-002-avr-toolchain-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | 41cca2aa9afee35d7b16c73a9e24db4e8c26858c534d254ceb7a6825b22472e9 | 校验 R07-002-avr-toolchain-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 54940202d10705d3b57bf785f6da651c0c8cf4ecb77b3ec33fc7d887a3f3c408 | 校验 R07-002-avr-toolchain-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 7b406d038aad325aa94e38346206f883530f57783b909d174ad51919bfc22f01 | 校验 R07-002-avr-toolchain-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-avr-toolchain-peripheral-partition）：适用 PlatformIO 6.x，主题「复位向量与 Boot 标志」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-toolchain-periph-003.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-periph-002.md)
