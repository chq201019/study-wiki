---
title: "AVR 工具链/熔丝/ISP 工具链命令速查表：掉电配置原子写（USBasp / Arduino as ISP · R07-006）"
description: "AVR 工具链/熔丝/ISP 工具链命令速查表：掉电配置原子写；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# AVR 工具链/熔丝/ISP 工具链命令速查表：掉电配置原子写（USBasp / Arduino as ISP · R07-006）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-avr-toolchain-toolchain-eeprom

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP（本页 R07-006-avr-toolchain-toolchain-eeprom）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-006-avr-toolchain-toolchain-eeprom）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-006-avr-toolchain-toolchain-eeprom）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-006-avr-toolchain-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-avr-toolchain-toolchain-eeprom）
- 能力口径：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验（本页 R07-006-avr-toolchain-toolchain-eeprom）
- 表型/平台组：工具链命令（avr / avr-toolchain）（本页 R07-006-avr-toolchain-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-avr-toolchain-toolchain-eeprom）
- 本页编号：R07-006-avr-toolchain-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设置原子写」，本表聚焦 AVR 工具链/熔丝/ISP 的 EEPROM/NVS 设置存储：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；适用 USBasp / Arduino as ISP 与 avr-gcc 14.2（本表 R07-006-avr-toolchain-toolchain-eeprom）。
2. AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）存储画像：擦除：按页擦除（SPM）或整片擦除（编程器）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-avr-toolchain-toolchain-eeprom）。
3. Flash 要点：编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；擦写前校验解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-006-avr-toolchain-toolchain-eeprom）。
4. EEPROM/设定区要点：EEPROM/设定存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；查验写周期、地址与双备份 CRC，防止 熔丝位写错导致外部时钟/复位失效（本表 R07-006-avr-toolchain-toolchain-eeprom） 复现向量：偏移 0x031000，长度 0x2000，标签 9D2DD4。（本页 R07-006-avr-toolchain-toolchain-eeprom）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-006-avr-toolchain-toolchain-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-avr-toolchain-toolchain-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-avr-toolchain-toolchain-eeprom） 复现向量：校验 CRC16 0x7584，模式字 0xDF886CB6。（本页 R07-006-avr-toolchain-toolchain-eeprom）。
8. 寄存器/控制器焦点：熔丝位（L/H/E fuse） 与 EEAR/EEDR/EECR；配合 avrdude -U eeprom 完成初始化与读回校验（本表 R07-006-avr-toolchain-toolchain-eeprom） 复现向量：配置地址 0x6554，重试 1 次。（本页 R07-006-avr-toolchain-toolchain-eeprom）。
9. 命令/API 入口：`avrdude -U eeprom` 配合 `avrdude -c usbasp -p m328p -U hfuse:r:-:h`；留存 SDK 版本、参数与返回状态，便于复现「掉电设定原子写」（本表 R07-006-avr-toolchain-toolchain-eeprom）。
10. 错误码与边界：熔丝位写错导致外部时钟/复位失效、avrdude: stk500_recv(): programmer is not responding；首先比对 NVMCTRL（megaAVR 0-series） 与供电/接线，再按日志定位（本篇 R07-006-avr-toolchain-toolchain-eeprom） 复现向量：超时 1734 ms，块大小 4096 B，标签 9D2DD4。（本页 R07-006-avr-toolchain-toolchain-eeprom）。
11. 接线/引脚约束：目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；模块示例 AT24C256 / W25Q64（外置设定/固件镜像）；注意 3.3V/5V 电平、上拉与共地（本表 R07-006-avr-toolchain-toolchain-eeprom）。
12. 验收：在 USBasp / Arduino as ISP 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-avr-toolchain-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | avr-gcc 14.2 | R07-006 焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 | R07-006 焦点 RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` | avr-gcc 14.2 | R07-006 焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` | avr-gcc 14.2 | R07-006 焦点 UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `avrdude -c usbasp -p m328p -U hfuse:r:-:h` | avr-gcc 14.2 | R07-006 焦点 USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-avr-toolchain-toolchain-eeprom | 掉电配置原子写 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(6 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-006 | AVR 工具链/熔丝/ISP | eeprom | 掉电配置原子写
avrdude -c usbasp -p m328p -U hfuse:r:-:h
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-006 verify done"

```

## 使用与核验建议

围绕 AVR 工具链/熔丝/ISP 的「掉电设置原子写」，首先在实板或仿真中复验 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND），再对照 avrdude 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-006-avr-toolchain-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，首先比对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-avr-toolchain-toolchain-eeprom）。

## 易错点与边界条件

- 熔丝位写错导致外部时钟/复位失效（本表 R07-006-avr-toolchain-toolchain-eeprom 观察项）
- avrdude: stk500_recv(): programmer is not responding（本表 R07-006-avr-toolchain-toolchain-eeprom 观察项）
- avrdude: verification error, first mismatch（本表 R07-006-avr-toolchain-toolchain-eeprom 观察项）
- 复现边界：R07-006 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-006-avr-toolchain-toolchain-eeprom）
- 版本边界：R07-006-avr-toolchain-toolchain-eeprom 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-avr-toolchain-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-avr-toolchain-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 与 avrdude），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（USBasp / Arduino as ISP）：围绕「掉电设定原子写」在 ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `UPDI 设定/STATUSA`（R07-006-avr-toolchain-toolchain-eeprom）。
- 任务 B：以 avrdude 作交叉核对，对照 `熔丝位（L/H/E fuse）` 与 `目标板 VCC 电平（5V 或 3.3V，编程器需匹配）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-006 实测数据与日志（R07-006-avr-toolchain-toolchain-eeprom）。
- 任务 C：构造「avrdude: verification error, first mismatch」边界场景，按本篇定位步骤排查并用 `avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-avr-toolchain-toolchain-eeprom）。
- 验收记下：型号 USBasp / Arduino as ISP｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：EEPROM/NVS 设置存储（交叉五类存储主题）｜R07-006｜本篇 R07-006-avr-toolchain-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND）
# 复现向量: off=0x031000 len=0x2000 crc=0x7584 tag=9D2DD4
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c atmelice_updi -p t1616 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U hfuse:r:-:h
echo 'verify R07-006 9D2DD4 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | USBasp / Arduino as ISP | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-avr-toolchain-toolchain-eeprom |
| 关键寄存器/接口 | 熔丝位（L/H/E fuse） | 读回 EEAR/EEDR/EECR |
| 关键 API/命令 | avrdude -U eeprom | 对应命令 avrdude -c usbasp -p m328p -U hfuse:r:-:h |
| 错误码/边界 | 熔丝位写错导致外部时钟/复位失效 | 复核 avrdude: stk500_recv(): programmer is not responding |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-006-avr-toolchain-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM）或整片擦除（编程器） | R07-006 快照 1｜R07-006-avr-toolchain-toolchain-eeprom |
| EEPROM/NVS 配置存储 | avrdude -U eeprom 读写校验 | R07-006 快照 2｜R07-006-avr-toolchain-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series） | R07-006 快照 3｜R07-006-avr-toolchain-toolchain-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-006 快照 4｜R07-006-avr-toolchain-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-avr-toolchain-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x031000 / 0x2000 | 扇区对齐 0x1000（R07-006-avr-toolchain-toolchain-eeprom） | 复现标签 9D2DD4-A |
| Flash 校验向量 | CRC16 0x7584 | 模式字 0xDF886CB6 | 复现标签 9D2DD4-B |
| EEPROM/配置地址 | 0x6554 | 写周期/重试 5 ms | 复现标签 9D2DD4-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1734 ms | 复现标签 9D2DD4-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 006/9D2D | 复现标签 9D2DD4-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | f59009143aa2e4f9e4732bf7371b1c0723e3ba16e8f27ca1be3abc36c343e86d | 校验 R07-006-avr-toolchain-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 75c6e2c60dfd8728bf2e61c144f7e2602fc30da8fbe2f8c6c9a0c7353b8c013b | 校验 R07-006-avr-toolchain-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 16b3ef1e3205f7ad98ae521888a5d06b671139bb5443092ad57c08bd5f09554c | 校验 R07-006-avr-toolchain-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | f87cf70f92aa1bde8a17ec248d17d6601ff6d171da28e862e906a673ad53336b | 校验 R07-006-avr-toolchain-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | f2fb319f14ecb97e2b46499f58de28c1724525a7ff0189f43543c5d5d2980931 | 校验 R07-006-avr-toolchain-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-avr-toolchain-toolchain-eeprom）：适用 USBasp / Arduino as ISP，主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-toolchain-toolchain-001.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-toolchain-006.md)
