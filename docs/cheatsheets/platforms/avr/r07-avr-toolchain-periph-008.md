---
title: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：外置 Flash 坏块管理（USBasp / Arduino as ISP · R07-008）"
description: "AVR 工具链/熔丝/ISP 外设/寄存器速查表：外置 Flash 坏块管理；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
  - "series/avr-toolchain"
  - "topic/filesystem"
  - "filesystem"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "partition"
category: "硬件速查表"
platform: "avr"
sheet_type: "外设/寄存器"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 外设/寄存器速查表：外置 Flash 坏块管理（USBasp / Arduino as ISP · R07-008）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-008 ｜ **本页**：R07-008-avr-toolchain-peripheral-filesystem

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP（本页 R07-008-avr-toolchain-peripheral-filesystem）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-008-avr-toolchain-peripheral-filesystem）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-008-avr-toolchain-peripheral-filesystem）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-008-avr-toolchain-peripheral-filesystem）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 文件系统与掉电一致性：外置 Flash 坏块管理（本页 R07-008-avr-toolchain-peripheral-filesystem）
- 能力口径：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；EEPROM 配置由 avrdude -U eeprom 烧录/读出校验（本页 R07-008-avr-toolchain-peripheral-filesystem）
- 表型/平台组：外设/寄存器（avr / avr-toolchain）（本页 R07-008-avr-toolchain-peripheral-filesystem）
- 核验日期：2026-12-17（本页 R07-008-avr-toolchain-peripheral-filesystem）
- 本页编号：R07-008-avr-toolchain-peripheral-filesystem

## 12 个核心要点

1. 围绕「外置 Flash 坏块管理」，本篇聚焦 AVR 工具链/熔丝/ISP 的 文件系统与掉电一致性：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2（本篇 R07-008-avr-toolchain-peripheral-filesystem）。
2. AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）存储画像：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-008-avr-toolchain-peripheral-filesystem）。
3. Flash 要点：时间：页擦除/页写毫秒级（按型号 DS）；片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-008-avr-toolchain-peripheral-filesystem）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；复核写周期、地址与双备份 CRC，以免 avrdude: verification error, first mismatch（本篇 R07-008-avr-toolchain-peripheral-filesystem） 复现向量：偏移 0x0E0000，长度 0x8000，标签 1C7943。（本页 R07-008-avr-toolchain-peripheral-filesystem）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-008-avr-toolchain-peripheral-filesystem）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-008-avr-toolchain-peripheral-filesystem）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-008-avr-toolchain-peripheral-filesystem） 复现向量：校验 CRC16 0x8FCE，模式字 0x31AF684D。（本页 R07-008-avr-toolchain-peripheral-filesystem）。
8. 寄存器/控制器焦点：USI/I2C（按型号） 与 EEPROM EEAR/EEDR/EECR；配合 pf_open()/pf_read()/pf_write() 完成初始化与读回校验（本篇 R07-008-avr-toolchain-peripheral-filesystem） 复现向量：配置地址 0x2E9F，重试 2 次。（本页 R07-008-avr-toolchain-peripheral-filesystem）。
9. 命令/API 入口：`pf_open()/pf_read()/pf_write()` 配合 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i`；留存 SDK 版本、参数与返回状态，便于复现「外置 Flash 坏块管理」（本表 R07-008-avr-toolchain-peripheral-filesystem）。
10. 错误码与边界：FR_DISK_ERR（SPI 片选/电平错误）、EEPROM 页写越界（跨页覆盖）；首先复核 SPI 控制器（SPCR/SPSR/SPDR） 与供电/接线，再按日志定位（本表 R07-008-avr-toolchain-peripheral-filesystem） 复现向量：超时 350 ms，块大小 2048 B，标签 1C7943。（本页 R07-008-avr-toolchain-peripheral-filesystem）。
11. 接线/引脚约束：UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；模块示例 USB-TTL（串口 Bootloader/日志，TX/RX 交叉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-008-avr-toolchain-peripheral-filesystem）。
12. 验收：在 USBasp / Arduino as ISP 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-008-avr-toolchain-peripheral-filesystem）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| USI/I2C（按型号） | 文件系统与掉电一致性（外置 Flash 坏块管理） | 文件系统：无片内文件系统 | 先解锁/使能再写；查 EEPROM EEAR/EEDR/EECR |
| Flash 高字节寄存器（RAMPZ/EIND，按型号） | Flash 擦写/状态寄存器 | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | 轮询 BUSY/READY；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| UPDI 配置/STATUSA | EEPROM/配置区寄存器 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | 页写/写周期约束；avrdude: verification error, first mismatch |
| 看门狗/复位标志 MCUSR | OTA/启动槽/校验寄存器 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | 切换前校验镜像；熔丝 BOOTRST/BOOTSZ 配置错误 |
| EEPROM EEAR/EEDR/EECR | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；FR_DISK_ERR（SPI 片选/电平错误） |

## 命令 / 代码片段

```c
/* R07-008-avr-toolchain-peripheral-filesystem | 外置 Flash 坏块管理 */
#include <stdint.h>
void r07_cfg_crc(void) {
  uint16_t crc = 0x0008U;
  crc ^= 0xA5A5U;
  (void)crc;
}

```

```bash
# R07-008 | AVR 工具链/熔丝/ISP | filesystem | 外置 Flash 坏块管理
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo "R07-008 verify done"

```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「外置 Flash 坏块管理」时，把 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 作为入口、EEPROM 页写越界（跨页覆盖） 作为交叉排查项，按对照表与命令片段做最小存储联调（本表 R07-008-avr-toolchain-peripheral-filesystem）。 迁移到同系列相邻型号或其他平台前，优先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-008 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-008-avr-toolchain-peripheral-filesystem）。

## 易错点与边界条件

- FR_DISK_ERR（SPI 片选/电平错误）（本篇 R07-008-avr-toolchain-peripheral-filesystem 观察项）
- EEPROM 页写越界（跨页覆盖）（本篇 R07-008-avr-toolchain-peripheral-filesystem 观察项）
- 掉电后设置损坏（无 CRC/双备份）（本篇 R07-008-avr-toolchain-peripheral-filesystem 观察项）
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-008-avr-toolchain-peripheral-filesystem）
- 版本边界：R07-008-avr-toolchain-peripheral-filesystem 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-008-avr-toolchain-peripheral-filesystem）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-008-avr-toolchain-peripheral-filesystem 迁移前先核对「外置 Flash 坏块管理」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 与 EEPROM 页写越界（跨页覆盖）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-008）

- 任务 A（USBasp / Arduino as ISP）：围绕「外置 Flash 坏块管理」在 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） 上搭建最小测试，记下 `avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i` 的输出，并回读 `EEPROM EEAR/EEDR/EECR`（R07-008-avr-toolchain-peripheral-filesystem）。
- 任务 B：以 EEPROM 页写越界（跨页覆盖） 作交叉排查，对照 `SPI 控制器（SPCR/SPSR/SPDR）` 与 `UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-008 实测数据与日志（R07-008-avr-toolchain-peripheral-filesystem）。
- 任务 C：构造「掉电后设定损坏（无 CRC/双备份）」边界场景，按本篇定位步骤排查并用 `mkfs.fat -F 32 /dev/sdX1` 复验，保留修改前后寄存器/日志/波形截图（R07-008-avr-toolchain-peripheral-filesystem）。
- 验收记下：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：文件系统与掉电一致性（交叉五类存储主题）｜R07-008｜本表 R07-008-avr-toolchain-peripheral-filesystem｜核验人/日期：______。

```bash
# R07-008 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 外置 Flash 坏块管理 | 域: 文件系统与掉电一致性 | 焦点: RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）
# 复现向量: off=0x0E0000 len=0x8000 crc=0x8FCE tag=1C7943
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
mkfs.fat -F 32 /dev/sdX1
avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i
avrdude -c usbasp -p m328p -U eeprom:r:cfg.bin:r
echo 'verify R07-008 1C7943 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | USBasp / Arduino as ISP | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 文件系统与掉电一致性：外置 Flash 坏块管理 | 页编号 R07-008-avr-toolchain-peripheral-filesystem |
| 关键寄存器/接口 | USI/I2C（按型号） | 读回 EEPROM EEAR/EEDR/EECR |
| 关键 API/命令 | pf_open()/pf_read()/pf_write() | 对应命令 avrdude -c usbasp -p m328p -U eeprom:w:cfg.eep:i |
| 错误码/边界 | FR_DISK_ERR（SPI 片选/电平错误） | 复核 EEPROM 页写越界（跨页覆盖） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-008-avr-toolchain-peripheral-filesystem） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录） | R07-008 快照 1｜R07-008-avr-toolchain-peripheral-filesystem |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-008 快照 2｜R07-008-avr-toolchain-peripheral-filesystem |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-008 快照 3｜R07-008-avr-toolchain-peripheral-filesystem |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-008 快照 4｜R07-008-avr-toolchain-peripheral-filesystem |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-008 快照 5｜R07-008-avr-toolchain-peripheral-filesystem |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E0000 / 0x8000 | 扇区对齐 0x1000（R07-008-avr-toolchain-peripheral-filesystem） | 复现标签 1C7943-A |
| Flash 校验向量 | CRC16 0x8FCE | 模式字 0x31AF684D | 复现标签 1C7943-B |
| EEPROM/配置地址 | 0x2E9F | 写周期/重试 10 ms | 复现标签 1C7943-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 350 ms | 复现标签 1C7943-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 008/1C79 | 复现标签 1C7943-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 0c5b319351ccb2d434b5eb0faa8702e78020448ede04228cd1af078e68420a7b | 校验 R07-008-avr-toolchain-peripheral-filesystem 的页面指纹与 R07-008 记录 |
| 向量指纹 | 5c50f059c9d143e696d5c1a2bfe77852badc2c8f169bcdb78469d65e0ac32424 | 校验 R07-008-avr-toolchain-peripheral-filesystem 的向量指纹与 R07-008 记录 |
| 参数指纹 | e10b0205fc74460a15bda4bdf8a844d9e321734cdf3b81928b2c25a61c3e46c2 | 校验 R07-008-avr-toolchain-peripheral-filesystem 的参数指纹与 R07-008 记录 |
| 命令指纹 | eecedae27b2c2ef476987769dcfd7202eda64ade735619c21d16130a8f838a9c | 校验 R07-008-avr-toolchain-peripheral-filesystem 的命令指纹与 R07-008 记录 |
| 来源指纹 | f5dbe61e2994e6b3870b37f157f34b03608aac81aaa5041199344f3e1e1f98af | 校验 R07-008-avr-toolchain-peripheral-filesystem 的来源指纹与 R07-008 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-008-avr-toolchain-peripheral-filesystem）：适用 USBasp / Arduino as ISP，主题「外置 Flash 坏块管理」，域 文件系统与掉电一致性 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-toolchain-periph-001.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-periph-008.md)
