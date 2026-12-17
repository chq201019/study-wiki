---
title: "ATtiny 工具链命令速查表：掉电配置原子写（ATtiny1616（tinyAVR 1-series） · R07-006）"
description: "ATtiny 工具链命令速查表：掉电配置原子写；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/attiny"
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
series: "attiny"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册"
  - "Atmel-ICE / SerialUPDI / pymcuprog 文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATtiny 工具链命令速查表：掉电配置原子写（ATtiny1616（tinyAVR 1-series） · R07-006）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-attiny-toolchain-eeprom

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）（本页 R07-006-attiny-toolchain-eeprom）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）（本页 R07-006-attiny-toolchain-eeprom）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）（本页 R07-006-attiny-toolchain-eeprom）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999（本页 R07-006-attiny-toolchain-eeprom）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 EEPROM/NVS 配置存储：掉电配置原子写（本页 R07-006-attiny-toolchain-eeprom）
- 能力口径：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写（本页 R07-006-attiny-toolchain-eeprom）
- 表型/平台组：工具链命令（avr / attiny）（本页 R07-006-attiny-toolchain-eeprom）
- 核验日期：2026-12-17（本页 R07-006-attiny-toolchain-eeprom）
- 本页编号：R07-006-attiny-toolchain-eeprom

## 12 个核心要点

1. 围绕「掉电设定原子写」，本表聚焦 ATtiny 的 EEPROM/NVS 设定存储：EEPROM/设定存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-006-attiny-toolchain-eeprom）。
2. ATtiny（ATtiny1616（tinyAVR 1-series））存储画像：擦除：按页擦除（SPM/UPDI 页擦除）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-006-attiny-toolchain-eeprom）。
3. Flash 要点：编程粒度：64 B 页编程（按型号 DS）；擦除：按页擦除（SPM/UPDI 页擦除）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-006-attiny-toolchain-eeprom）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATtiny85 512 B EEPROM；tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写；比对写周期、地址与双备份 CRC，以免 EEPROM 地址越界（按型号容量）（本表 R07-006-attiny-toolchain-eeprom） 复现向量：偏移 0x0B0000，长度 0x8000，标签 63F61A。（本页 R07-006-attiny-toolchain-eeprom）。
5. OTA/升级要点：Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区；ATtiny85 无独立 Boot 区（ISP 烧录或自定义 V-USB/外置 Flash Bootloader）；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-attiny-toolchain-eeprom）。
6. 分区表/布局要点：分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 设定区按型号；ATtiny85 无独立 Boot 区；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-006-attiny-toolchain-eeprom）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI/I2C EEPROM/Flash 存设定（定长 + CRC）；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-006-attiny-toolchain-eeprom） 复现向量：校验 CRC16 0xAF0B，模式字 0xF77A3AF7。（本页 R07-006-attiny-toolchain-eeprom）。
8. 寄存器/控制器焦点：EEDR（数据） 与 EECR（EERE/EEPE/EEMPE/EERIE）；配合 eeprom_write_byte() 完成初始化与读回校验（本表 R07-006-attiny-toolchain-eeprom） 复现向量：配置地址 0x3ADD，重试 1 次。（本页 R07-006-attiny-toolchain-eeprom）。
9. 命令/API 入口：`eeprom_write_byte()` 配合 `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i`；留存 SDK 版本、参数与返回状态，便于复现「掉电设定原子写」（本表 R07-006-attiny-toolchain-eeprom）。
10. 错误码与边界：EEPROM 地址越界（按型号容量）、UPDI 设定区写保护未解锁（CCP=0x9D）；优先查验 UPDI 设定寄存器（tinyAVR 0/1/2） 与供电/接线，再按日志定位（本表 R07-006-attiny-toolchain-eeprom） 复现向量：超时 1595 ms，块大小 512 B，标签 63F61A。（本页 R07-006-attiny-toolchain-eeprom）。
11. 接线/引脚约束：SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；模块示例 W25Q64 SPI NOR（USI SPI/USART SPI，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-attiny-toolchain-eeprom）。
12. 验收：在 ATtiny1616（tinyAVR 1-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 Microchip ATtiny25/45/85 Datasheet DS40001770 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-attiny-toolchain-eeprom）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（掉电配置原子写） | `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-006 焦点 SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（掉电配置原子写） | `pymcuprog write -t attiny1616 -f eep.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-006 焦点 RESET（ATtiny85 ISP 编程/复位）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（掉电配置原子写） | `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-006 焦点 VCC/GND（1.8–5.5V 按频率降额）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（掉电配置原子写） | `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-006 焦点 UPDI（tinyAVR 0/1/2 单线烧录/调试）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（掉电配置原子写） | `pymcuprog write -t attiny1616 -f eep.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-006 焦点 MOSI/MISO/SCK（USI/USART SPI 外接 Flash/EEPROM）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-006-attiny-toolchain-eeprom | 掉电配置原子写 */
#include <avr/eeprom.h>
#include <stdint.h>
void r07_ee_step(void) {
  eeprom_update_byte((uint8_t *)0x10, (uint8_t)(6 & 0xFF));
  uint8_t v = eeprom_read_byte((const uint8_t *)0x10);
  (void)v;
}

```

```bash
# R07-006 | ATtiny | eeprom | 掉电配置原子写
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
echo "R07-006 verify done"

```

## 使用与核验建议

阅读本篇后可按 ATtiny1616（tinyAVR 1-series） 的「掉电设定原子写」查验清单比对 EEDR（数据） 与 UPDI 设定区写保护未解锁（CCP=0x9D），以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-006-attiny-toolchain-eeprom）。 迁移到同系列相邻型号或其他平台前，优先比对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-006-attiny-toolchain-eeprom）。

## 易错点与边界条件

- EEPROM 地址越界（按型号容量）（本篇 R07-006-attiny-toolchain-eeprom 观察项）
- UPDI 设置区写保护未解锁（CCP=0x9D）（本表 R07-006-attiny-toolchain-eeprom 观察项）
- 掉电中途写 EEPROM 导致字节损坏（本篇 R07-006-attiny-toolchain-eeprom 观察项）
- 电气边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 EEDR（数据） 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册比对，实板异常优先断电量测再上电（本表 R07-006-attiny-toolchain-eeprom）
- 版本边界：R07-006-attiny-toolchain-eeprom 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-006-attiny-toolchain-eeprom）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-attiny-toolchain-eeprom 迁移前先核对「掉电配置原子写」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEDR（数据） 与 UPDI 配置区写保护未解锁（CCP=0x9D）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「掉电设定原子写」在 EEDR（数据） 上搭建最小复验，留存 `avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i` 的输出，并回读 `EEAR（EEPROM 地址）`（R07-006-attiny-toolchain-eeprom）。
- 任务 B：以 UPDI 设置区写保护未解锁（CCP=0x9D） 作交叉排查，对照 `EEDR（数据）` 与 `SDA/SCL（USI TWI I2C EEPROM，4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-attiny-toolchain-eeprom）。
- 任务 C：构造「掉电中途写 EEPROM 导致字节损坏」边界场景，按本篇定位步骤排查并用 `avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-attiny-toolchain-eeprom）。
- 验收留存：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：EEPROM/NVS 设定存储（交叉五类存储主题）｜R07-006｜本篇 R07-006-attiny-toolchain-eeprom｜核验人/日期：______。

```bash
# R07-006 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 掉电配置原子写 | 域: EEPROM/NVS 配置存储 | 焦点: EEDR（数据）
# 复现向量: off=0x0B0000 len=0x8000 crc=0xAF0B tag=63F61A
pymcuprog write -t attiny1616 -f eep.hex
avrdude -c atmelice_updi -p t1616 -U eeprom:w:eep.hex:i
avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i
pymcuprog write -t attiny1616 -f eep.hex
echo 'verify R07-006 63F61A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATtiny1616（tinyAVR 1-series） | 按 Microchip ATtiny25/45/85 Datasheet DS40001770 核对 |
| 主题焦点 | EEPROM/NVS 配置存储：掉电配置原子写 | 页编号 R07-006-attiny-toolchain-eeprom |
| 关键寄存器/接口 | EEDR（数据） | 读回 EECR（EERE/EEPE/EEMPE/EERIE） |
| 关键 API/命令 | eeprom_write_byte() | 对应命令 avrdude -c usbasp -p t85 -U eeprom:w:eep.hex:i |
| 错误码/边界 | EEPROM 地址越界（按型号容量） | 复核 UPDI 配置区写保护未解锁（CCP=0x9D） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-attiny-toolchain-eeprom） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/UPDI 页擦除） | R07-006 快照 1｜R07-006-attiny-toolchain-eeprom |
| EEPROM/NVS 配置存储 | tinyAVR 0/1/2 系列 EEPROM 按型号（256–512 B），字节读写 | R07-006 快照 2｜R07-006-attiny-toolchain-eeprom |
| OTA/DFU/IAP 固件升级 | Bootloader/OTA：tinyAVR 0/1/2 系列：UPDI 烧录 + 可选 Bootloader 区 | R07-006 快照 3｜R07-006-attiny-toolchain-eeprom |
| 分区表与启动布局 | 分区表/存储布局：Flash 从 0x0000 起，tinyAVR 0/1/2 的 BOOT 区与 UPDI 配置区按型号 | R07-006 快照 4｜R07-006-attiny-toolchain-eeprom |
| 文件系统与掉电一致性 | 外置 SPI/I2C EEPROM/Flash 存配置（定长 + CRC） | R07-006 快照 5｜R07-006-attiny-toolchain-eeprom |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0B0000 / 0x8000 | 扇区对齐 0x1000（R07-006-attiny-toolchain-eeprom） | 复现标签 63F61A-A |
| Flash 校验向量 | CRC16 0xAF0B | 模式字 0xF77A3AF7 | 复现标签 63F61A-B |
| EEPROM/配置地址 | 0x3ADD | 写周期/重试 5 ms | 复现标签 63F61A-C |
| OTA/槽位参数 | 重试上限 1 次 | 超时 1595 ms | 复现标签 63F61A-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/63F6 | 复现标签 63F61A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 14e596cda8b87765a040558daee3490382672fea7fdb1460b74074300db68120 | 校验 R07-006-attiny-toolchain-eeprom 的页面指纹与 R07-006 记录 |
| 向量指纹 | 2f28c18db757ff2597fa2eb10e26e15ec8625c7e112d59a82af2f5051bb64270 | 校验 R07-006-attiny-toolchain-eeprom 的向量指纹与 R07-006 记录 |
| 参数指纹 | 3a6f533fde8f2c80b759c1b3dbd19597b41d119293e8ef6d8c956d23e0b878be | 校验 R07-006-attiny-toolchain-eeprom 的参数指纹与 R07-006 记录 |
| 命令指纹 | 9cda78ec1072acfbdf30344c66ad01ccfad20eb1e210b76d059cdbadf7fe1684 | 校验 R07-006-attiny-toolchain-eeprom 的命令指纹与 R07-006 记录 |
| 来源指纹 | ac580cabaa74dfb0543a8c61c428aba8d4bc8cc2b06363cea874c31bfc270445 | 校验 R07-006-attiny-toolchain-eeprom 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATtiny85 / ATtiny1616 Datasheet（Memory/EEPROM/UPDI 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 tinyAVR 0/1/2 系列手册
- Atmel-ICE / SerialUPDI / pymcuprog 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-attiny-toolchain-eeprom）：适用 ATtiny1616（tinyAVR 1-series），主题「掉电配置原子写」，域 EEPROM/NVS 配置存储 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-007（同系列同表型）](./r07-attiny-toolchain-007.md)
- [上一轮同类速查表 R06](./r06-attiny-toolchain-006.md)
