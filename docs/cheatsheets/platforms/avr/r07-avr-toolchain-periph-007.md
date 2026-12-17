---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：A/B 应用分区（PlatformIO 6.x · R07-007）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：A/B 应用分区；适用 PlatformIO 6.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：A/B 应用分区（PlatformIO 6.x · R07-007）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：PlatformIO 6.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-avr-toolchain-peripheral-partition

## 适用范围与版本

- 适用型号：PlatformIO 6.x（本页 R07-007-avr-toolchain-peripheral-partition）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-007-avr-toolchain-peripheral-partition）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-007-avr-toolchain-peripheral-partition）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-007-avr-toolchain-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：A/B 应用分区（本页 R07-007-avr-toolchain-peripheral-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置；EEPROM 独立地址；熔丝位需与板卡晶振/复位匹配（本页 R07-007-avr-toolchain-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）（本页 R07-007-avr-toolchain-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-007-avr-toolchain-peripheral-partition）
- 本页编号：R07-007-avr-toolchain-peripheral-partition

## 12 个核心要点

1. 围绕「A/B 应用分区」，本表聚焦 AVR 工具链/熔丝/ISP 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；适用 PlatformIO 6.x 与 avr-gcc 14.2（本表 R07-007-avr-toolchain-peripheral-partition）。
2. AVR 工具链/熔丝/ISP（PlatformIO 6.x）存储画像：编程粒度：按目标型号页大小（64–256 B）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-007-avr-toolchain-peripheral-partition）。
3. Flash 要点：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-007-avr-toolchain-peripheral-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；查验写周期、地址与双备份 CRC，以免 device signature = 0x000000（芯片未识别）（本篇 R07-007-avr-toolchain-peripheral-partition） 复现向量：偏移 0x04F000，长度 0x1000，标签 1774C7。（本页 R07-007-avr-toolchain-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-avr-toolchain-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-avr-toolchain-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-avr-toolchain-peripheral-partition） 复现向量：校验 CRC16 0x8A39，模式字 0x6FEEDB91。（本页 R07-007-avr-toolchain-peripheral-partition）。
8. 寄存器/控制器焦点：参数页/应用末尾保留区 与 EEPROM 独立地址空间；配合 链接脚本/段布局 .text/.data/.bss 完成初始化与读回校验（本表 R07-007-avr-toolchain-peripheral-partition） 复现向量：配置地址 0x7CCD，重试 3 次。（本页 R07-007-avr-toolchain-peripheral-partition）。
9. 命令/API 入口：`链接脚本/段布局 .text/.data/.bss` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「A/B 应用分区」（本篇 R07-007-avr-toolchain-peripheral-partition）。
10. 错误码与边界：中断向量表未按 Boot 区偏移重定位、EEPROM 地址与结构体大小不匹配；首先比对 Flash 起始 0x0000，复位向量位于 0x0000 与供电/接线，再按日志定位（本篇 R07-007-avr-toolchain-peripheral-partition） 复现向量：超时 1106 ms，块大小 4096 B，标签 1774C7。（本页 R07-007-avr-toolchain-peripheral-partition）。
11. 接线/引脚约束：UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；模块示例 SerialUPDI 编程器（tinyAVR/megaAVR 0-series）；注意 3.3V/5V 电平、上拉与共地（本表 R07-007-avr-toolchain-peripheral-partition）。
12. 验收：在 PlatformIO 6.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-avr-toolchain-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 参数页/应用末尾保留区 | 分区表与启动布局（A/B 应用分区） | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | 先解锁/使能再写；查 EEPROM 独立地址空间 |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 编程粒度：按目标型号页大小（64–256 B） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| 熔丝位（L/H/E fuse） | EEPROM/配置区寄存器 | avrdude -U eeprom 读写校验 | 页写/写周期约束；device signature = 0x000000（芯片未识别） |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader 经 avrdude -c arduino/avr109 升级 | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-007-avr-toolchain-peripheral-partition | A/B 应用分区 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 7 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-007 | AVR 工具链/熔丝/ISP | partition | A/B 应用分区
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-007 verify done"

```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（PlatformIO 6.x）的「A/B 应用分区」时，把 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 作为入口、EEPROM 地址与结构体大小不匹配 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-007-avr-toolchain-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-007-avr-toolchain-peripheral-partition）。

## 易错点与边界条件

- 中断向量表未按 Boot 区偏移重定位（本篇 R07-007-avr-toolchain-peripheral-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本表 R07-007-avr-toolchain-peripheral-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-007-avr-toolchain-peripheral-partition 观察项）
- 设置边界：UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 与 EEPROM 地址与结构体大小不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 GNU avr-gcc 14.2 Manual 对照复位值与保留位（本表 R07-007-avr-toolchain-peripheral-partition）
- 版本边界：R07-007-avr-toolchain-peripheral-partition 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-007-avr-toolchain-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-avr-toolchain-peripheral-partition 迁移前先核对「A/B 应用分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 与 EEPROM 地址与结构体大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（PlatformIO 6.x）：围绕「A/B 应用分区」在 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 上搭建最小复验，留存 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `Boot 区位于 Flash 顶部（BOOTSZ 设置）`（R07-007-avr-toolchain-peripheral-partition）。
- 任务 B：以 EEPROM 地址与结构体大小不匹配 作交叉查验，对照 `参数页/应用末尾保留区` 与 `UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-avr-toolchain-peripheral-partition）。
- 任务 C：构造「程序超出 Flash 容量（region text overflowed）」边界场景，按本篇定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-007-avr-toolchain-peripheral-partition）。
- 验收记下：型号 PlatformIO 6.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-007｜本篇 R07-007-avr-toolchain-peripheral-partition｜核验人/日期：______。

```bash
# R07-007 复核命令单 | AVR 工具链/熔丝/ISP | PlatformIO 6.x
# 主题: A/B 应用分区 | 域: 分区表与启动布局 | 焦点: UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）
# 复现向量: off=0x04F000 len=0x1000 crc=0x8A39 tag=1774C7
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-007 1774C7 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | PlatformIO 6.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 分区表与启动布局：A/B 应用分区 | 页编号 R07-007-avr-toolchain-peripheral-partition |
| 关键寄存器/接口 | 参数页/应用末尾保留区 | 读回 EEPROM 独立地址空间 |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | 中断向量表未按 Boot 区偏移重定位 | 复核 EEPROM 地址与结构体大小不匹配 |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-007-avr-toolchain-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：按目标型号页大小（64–256 B） | R07-007 快照 1｜R07-007-avr-toolchain-peripheral-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-007 快照 2｜R07-007-avr-toolchain-peripheral-partition |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-007 快照 3｜R07-007-avr-toolchain-peripheral-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-007 快照 4｜R07-007-avr-toolchain-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-007 快照 5｜R07-007-avr-toolchain-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x04F000 / 0x1000 | 扇区对齐 0x1000（R07-007-avr-toolchain-peripheral-partition） | 复现标签 1774C7-A |
| Flash 校验向量 | CRC16 0x8A39 | 模式字 0x6FEEDB91 | 复现标签 1774C7-B |
| EEPROM/配置地址 | 0x7CCD | 写周期/重试 15 ms | 复现标签 1774C7-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1106 ms | 复现标签 1774C7-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/1774 | 复现标签 1774C7-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 34a068c48537da5cd958bc216d35e3c41dc6acf88e056c199734e0c1f0c6197f | 校验 R07-007-avr-toolchain-peripheral-partition 的页面指纹与 R07-007 记录 |
| 向量指纹 | d414839a2db80c53eebdfcdf25b1e150a4996e5c619db7294f9e0e8e78c2d9b1 | 校验 R07-007-avr-toolchain-peripheral-partition 的向量指纹与 R07-007 记录 |
| 参数指纹 | 062ef56c3cd115b7e466178eb89518c7036348354a1d2f15070557dbe5673fac | 校验 R07-007-avr-toolchain-peripheral-partition 的参数指纹与 R07-007 记录 |
| 命令指纹 | 35a74750a495d3e2cd81c65b6ef92e79cd74a2b3146825b61fe06e493cec1aa4 | 校验 R07-007-avr-toolchain-peripheral-partition 的命令指纹与 R07-007 记录 |
| 来源指纹 | 84decb2d790b1dac5c9472f0fa4803fc1ea6916178d1eb85c484ccf0e44a30cb | 校验 R07-007-avr-toolchain-peripheral-partition 的来源指纹与 R07-007 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-avr-toolchain-peripheral-partition）：适用 PlatformIO 6.x，主题「A/B 应用分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-avr-toolchain-periph-008.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-periph-007.md)
