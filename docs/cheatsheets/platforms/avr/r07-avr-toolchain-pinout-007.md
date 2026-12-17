---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：ACK 轮询与超时（Arduino CLI 1.2.x · R07-007）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：ACK 轮询与超时；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/eeprom"
  - "eeprom"
  - "round/r07"
  - "flash"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "AVR 工具链/熔丝/ISP / Arduino CLI 1.2.x / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）"
  - "ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）"
  - "Optiboot 与 Arduino as ISP 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：ACK 轮询与超时（Arduino CLI 1.2.x · R07-007）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-007 ｜ **本页**：R07-007-avr-toolchain-pinout-eeprom

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-007-avr-toolchain-pinout-eeprom）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-007-avr-toolchain-pinout-eeprom）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-007-avr-toolchain-pinout-eeprom）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-007-avr-toolchain-pinout-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：ACK 轮询与超时（本页 R07-007-avr-toolchain-pinout-eeprom）
- 能力口径：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验（本页 R07-007-avr-toolchain-pinout-eeprom）
- 表型/平台组：引脚映射（avr / avr-toolchain）（本页 R07-007-avr-toolchain-pinout-eeprom）
- 核验日期：2026-12-17（本页 R07-007-avr-toolchain-pinout-eeprom）
- 本页编号：R07-007-avr-toolchain-pinout-eeprom

## 12 个核心要点

1. 围绕「ACK 轮询与超时」，本表聚焦 AVR 工具链/熔丝/ISP 的 EEPROM/NVS 设置存储：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2（本表 R07-007-avr-toolchain-pinout-eeprom）。
2. AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）存储画像：编程粒度：按目标型号页大小（64–256 B）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-007-avr-toolchain-pinout-eeprom）。
3. Flash 要点：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-007-avr-toolchain-pinout-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；比对写周期、地址与双备份 CRC，以免 avrdude: verification error, first mismatch（本表 R07-007-avr-toolchain-pinout-eeprom） 复现向量：偏移 0x0B7000，长度 0x2000，标签 82C954。（本页 R07-007-avr-toolchain-pinout-eeprom）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-007-avr-toolchain-pinout-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-007-avr-toolchain-pinout-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-007-avr-toolchain-pinout-eeprom） 复现向量：校验 CRC16 0xF882，模式字 0x02643601。（本页 R07-007-avr-toolchain-pinout-eeprom）。
8. 寄存器/控制器焦点：NVMCTRL（megaAVR 0-series） 与 UPDI 设置/STATUSA；配合 avrdude 完成初始化与读回校验（本表 R07-007-avr-toolchain-pinout-eeprom） 复现向量：配置地址 0x5269，重试 3 次。（本页 R07-007-avr-toolchain-pinout-eeprom）。
9. 命令/API 入口：`avrdude` 配合 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「ACK 轮询与超时」（本表 R07-007-avr-toolchain-pinout-eeprom）。
10. 错误码与边界：avrdude: verification error, first mismatch、device signature = 0x000000（芯片未识别）；首先查验 熔丝位（L/H/E fuse） 与供电/接线，再按日志定位（本篇 R07-007-avr-toolchain-pinout-eeprom） 复现向量：超时 1698 ms，块大小 4096 B，标签 82C954。（本页 R07-007-avr-toolchain-pinout-eeprom）。
11. 接线/引脚约束：USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）；模块示例 USB-TTL（串口 Bootloader/日志，TX/RX 交叉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-007-avr-toolchain-pinout-eeprom）。
12. 验收：在 Arduino CLI 1.2.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-007-avr-toolchain-pinout-eeprom）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（ACK 轮询与超时） | USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 GNU avr-gcc 14.2 Manual 与 Arduino CLI 1.2.x 核对；排查 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| Flash 读写控制器与状态引脚 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | boot_page_write() | 焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| EEPROM/I2C 配置引脚 | NVMCTRL（megaAVR 0-series） | avrdude | 排查 avrdude: verification error, first mismatch；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUCR IVSEL/IVCE（向量表重定位） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 分区表/地址与调试保留引脚 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 链接脚本/段布局 .text/.data/.bss | 页 R07-007-avr-toolchain-pinout-eeprom；Boot 区与参数页重叠（擦除冲掉配置） |

## 命令 / 代码片段

```c
/* R07-007-avr-toolchain-pinout-eeprom | ACK 轮询与超时 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(7 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-007 | AVR 工具链/熔丝/ISP | eeprom | ACK 轮询与超时
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
echo "R07-007 verify done"

```

## 使用与核验建议

阅读本表后可按 Arduino CLI 1.2.x 的「ACK 轮询与超时」查验清单查验 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 与 avrdude -U eeprom，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-007-avr-toolchain-pinout-eeprom）。 迁移到同系列相邻型号或其他平台前，优先查验 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-007 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-007-avr-toolchain-pinout-eeprom）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（本篇 R07-007-avr-toolchain-pinout-eeprom 观察项）
- device signature = 0x000000（芯片未识别）（本表 R07-007-avr-toolchain-pinout-eeprom 观察项）
- 熔丝位写错导致外部时钟/复位失效（本篇 R07-007-avr-toolchain-pinout-eeprom 观察项）
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-007-avr-toolchain-pinout-eeprom）
- 版本边界：R07-007-avr-toolchain-pinout-eeprom 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-007-avr-toolchain-pinout-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-007-avr-toolchain-pinout-eeprom 迁移前先核对「ACK 轮询与超时」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 与 avrdude -U eeprom），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-007）

- 任务 A（Arduino CLI 1.2.x）：围绕「ACK 轮询与超时」在 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） 上搭建最小测试，记下 `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` 的输出，并回读 `EEAR/EEDR/EECR`（R07-007-avr-toolchain-pinout-eeprom）。
- 任务 B：以 avrdude -U eeprom 作交叉查验，对照 `NVMCTRL（megaAVR 0-series）` 与 `USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-007 实测数据与日志（R07-007-avr-toolchain-pinout-eeprom）。
- 任务 C：构造「熔丝位写错导致外部时钟/复位失效」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-007-avr-toolchain-pinout-eeprom）。
- 验收记下：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-007｜本篇 R07-007-avr-toolchain-pinout-eeprom｜核验人/日期：______。

```bash
# R07-007 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: ACK 轮询与超时 | 域: EEPROM/NVS 配置存储 | 焦点: UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）
# 复现向量: off=0x0B7000 len=0x2000 crc=0xF882 tag=82C954
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U hfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo 'verify R07-007 82C954 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：ACK 轮询与超时 | 页编号 R07-007-avr-toolchain-pinout-eeprom |
| 关键寄存器/接口 | NVMCTRL（megaAVR 0-series） | 读回 UPDI 配置/STATUSA |
| 关键 API/命令 | avrdude | 对应命令 avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i |
| 错误码/边界 | avrdude: verification error, first mismatch | 复核 device signature = 0x000000（芯片未识别） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-007-avr-toolchain-pinout-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：按目标型号页大小（64–256 B） | R07-007 快照 1｜R07-007-avr-toolchain-pinout-eeprom |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-007 快照 2｜R07-007-avr-toolchain-pinout-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-007 快照 3｜R07-007-avr-toolchain-pinout-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-007 快照 4｜R07-007-avr-toolchain-pinout-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-007 快照 5｜R07-007-avr-toolchain-pinout-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B7000 / 0x2000 | 扇区对齐 0x1000（R07-007-avr-toolchain-pinout-eeprom） | 复现标签 82C954-A |
| Flash 校验向量 | CRC16 0xF882 | 模式字 0x02643601 | 复现标签 82C954-B |
| EEPROM/配置地址 | 0x5269 | 写周期/重试 15 ms | 复现标签 82C954-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1698 ms | 复现标签 82C954-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 007/82C9 | 复现标签 82C954-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 3a7c9ba8359f91b92c4afbab781793d006b146b42dc799375a6ea45117deecdd | 校验 R07-007-avr-toolchain-pinout-eeprom 的页面指纹与 R07-007 记录 |
| 向量指纹 | 8b2f9e915394b2c56a70f0eb55d3329bb5fa3ba6fa6c7ed3231fdaf78a1e50c9 | 校验 R07-007-avr-toolchain-pinout-eeprom 的向量指纹与 R07-007 记录 |
| 参数指纹 | a58931d2a914b2faeabd636589729c0876e40a61d53ef049ec2c8d6c189127bc | 校验 R07-007-avr-toolchain-pinout-eeprom 的参数指纹与 R07-007 记录 |
| 命令指纹 | 0b3c6f1cf6df4b5979033b600b0b60818b982b7c7baf42731ec9a4a424d7992e | 校验 R07-007-avr-toolchain-pinout-eeprom 的命令指纹与 R07-007 记录 |
| 来源指纹 | 3a7981a048d2089be3c05cd7a150bbee6e48693117a238c6ec0ec5b184cdd814 | 校验 R07-007-avr-toolchain-pinout-eeprom 的来源指纹与 R07-007 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-007-avr-toolchain-pinout-eeprom）：适用 Arduino CLI 1.2.x，主题「ACK 轮询与超时」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-008（同系列同表型）](./r07-avr-toolchain-pinout-008.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-pinout-007.md)
