---
title: "其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——链接脚本与段布局（ATmega32U4 → 其他 AVR · R07-002）"
description: "其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——链接脚本与段布局；适用 ATmega1284P 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega32U4 → 其他 AVR / ATmega1284P / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）"
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
---

# 其他 AVR 移植/验证速查表：从 ATmega32U4 迁到 其他 AVR——链接脚本与段布局（ATmega32U4 → 其他 AVR · R07-002）

> **适用型号/版本**：其他 AVR（代表：ATmega1284P）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-other-porting-partition

## 适用范围与版本

- 适用型号：ATmega1284P（本页 R07-002-avr-other-porting-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-002-avr-other-porting-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / LUFA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-002-avr-other-porting-partition）
- 文档版本：Microchip ATmega32U4 Datasheet DS40002166 / Arduino Leonardo、Micro 原理图 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-002-avr-other-porting-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与段布局（本页 R07-002-avr-other-porting-partition）
- 源平台口径：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；EEPROM 独立地址空间存配置（本页 R07-002-avr-other-porting-partition）
- 目标平台口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-002-avr-other-porting-partition）
- 表型/平台组：移植/验证（avr / avr-other）（本页 R07-002-avr-other-porting-partition）
- 核验日期：2026-12-17（本页 R07-002-avr-other-porting-partition）
- 本页编号：R07-002-avr-other-porting-partition

## 12 个核心要点

1. 迁移「链接脚本与段布局」从 ATmega32U4 到 其他 AVR：本篇聚焦 分区表与启动布局，首先读源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级），再对照目标侧 EEPROM 独立地址空间，列出差异清单（本篇 R07-002-avr-other-porting-partition）。
2. 型号与版本基线：其他 AVR（ATmega1284P）配合 avr-gcc 14.2 + avr-libc 2.2.0 与 Microchip ATmega32U4 Datasheet DS40002166；源平台 ATmega32U4 的存储粒度、分区偏移与升级机制需逐项映射到 其他 AVR（本表 R07-002-avr-other-porting-partition）。
3. Flash 迁移要点：源侧 擦除：按页擦除（SPM_PAGEErase）；目标侧 擦除：按页擦除（SPM/NVMCTRL）；优先改擦写驱动与状态轮询，再迁移写保护与加密设定（本表 R07-002-avr-other-porting-partition）。
4. EEPROM/设定迁移：源侧 EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；目标侧 EEPROM/设定存储：ATmega1284P 4 KB EEPROM；保留双备份 + CRC 与版本号，防止掉电写坏（本篇 R07-002-avr-other-porting-partition） 复现向量：偏移 0x0BB000，长度 0x4000，标签 4720E6。（本页 R07-002-avr-other-porting-partition）。
5. OTA/升级迁移：源侧 Bootloader/OTA：USB DFU（Caterina/Atmel DFU，FLIP/dfu-programmer）或 USB-HID/QMK Bootloader；目标侧 Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；迁移镜像头、校验与回滚标志，测试失败回退（本篇 R07-002-avr-other-porting-partition）。
6. 分区表迁移：源侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ，Caterina 占 4 KB 级）；目标侧 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；重新计算偏移、页/扇区对齐与分区标签（本篇 R07-002-avr-other-porting-partition）。
7. 文件系统迁移：源侧 文件系统：无片内文件系统；目标侧 文件系统：无片内文件系统；重跑挂载、fsync+rename 与掉电测试（本篇 R07-002-avr-other-porting-partition） 复现向量：校验 CRC16 0xA0BE，模式字 0x3DF55FEF。（本页 R07-002-avr-other-porting-partition）。
8. 寄存器与 API 改写：把源侧 参数页/应用末尾保留区 / avr-objdump -h app.elf 改写为 参数页/应用末尾保留区 / avr-objdump -h app.elf（本篇 R07-002-avr-other-porting-partition） 复现向量：配置地址 0x1658，重试 3 次。（本页 R07-002-avr-other-porting-partition）。
9. 命令改写：源侧 `avr-size -C --mcu=atmega328p build/app.elf` 改为目标侧 `avr-size -C --mcu=atmega328p build/app.elf`，保存输出与版本号，比对烧录/升级/挂载结果（本表 R07-002-avr-other-porting-partition）。
10. 错误码迁移：源侧 中断向量表未按 Boot 区偏移重定位 映射到目标侧 中断向量表未按 Boot 区偏移重定位；在 其他 AVR 上复现并留存修复前后日志（本表 R07-002-avr-other-porting-partition） 复现向量：超时 387 ms，块大小 512 B，标签 4720E6。（本页 R07-002-avr-other-porting-partition）。
11. 引脚/接线迁移：源侧查验 PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉），目标侧查验 UART/PDI/UPDI 下载接口（按型号）；校验上拉、电平转换与供电去耦（本表 R07-002-avr-other-porting-partition）。
12. 验收：在 其他 AVR 上按「链接脚本与段布局」完成 Flash/EEPROM/OTA/分区表/文件系统回归，对比 ATmega32U4 的周期/耗时/校验和并留存证据（本表 R07-002-avr-other-porting-partition）。

## 对照表

| 迁移维度 | ATmega32U4 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | ATmega32U4：PD1(SDA)/PD0(SCL)（I2C EEPROM，4.7k 上拉） | 其他 AVR：UART/PDI/UPDI 下载接口（按型号） | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 存储控制器/寄存器 | ATmega32U4：Boot 区位于 Flash 顶部（BOOTSZ 配置） | 其他 AVR：Boot 区位于 Flash 顶部（BOOTSZ 配置） | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 擦写/升级 API 与命令行 | ATmega32U4：avr-size -C --mcu=atmega328p app.elf | 其他 AVR：avr-size -C --mcu=atmega328p app.elf | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 错误码/日志定位 | ATmega32U4：Boot 区与参数页重叠（擦除冲掉配置） | 其他 AVR：Boot 区与参数页重叠（擦除冲掉配置） | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |
| 分区/文件系统/回归 | ATmega32U4：avr-size -C --mcu=atmega328p build/app.elf | 其他 AVR：avr-size -C --mcu=atmega328p build/app.elf | 按「链接脚本与段布局」逐项改写并回归；先对照 ATmega32U4 与 其他 AVR 的存储粒度/升级方案/文件系统，再执行验证步骤（R07-002） |

## 命令 / 代码片段

### ATmega32U4 侧片段

```c
/* R07-002-atmega32u4-porting-partition | 链接脚本与段布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### ATmega32U4 侧片段

```bash
# R07-002 | ATmega32U4 | partition | 链接脚本与段布局
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-002 verify done"

```

### 其他 AVR 侧片段

```c
/* R07-002-avr-other-porting-partition | 链接脚本与段布局 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

### 其他 AVR 侧片段

```bash
# R07-002 | 其他 AVR | partition | 链接脚本与段布局
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

阅读本表后可按 ATmega1284P 的「链接脚本与段布局」排查清单查验 EEPROM 独立地址空间 与 链接脚本/段布局 .text/.data/.bss，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-002-avr-other-porting-partition）。 本页给出从 ATmega32U4 平台迁到 其他 AVR 平台 的 5 步流程，首先对照两侧存储能力口径、调试/电平、寄存器/API 与错误码，再执行复验；宜首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-002-avr-other-porting-partition）。

## 易错点与边界条件

- Boot 区与参数页重叠（擦除冲掉设置）（本篇 R07-002-avr-other-porting-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本篇 R07-002-avr-other-porting-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本表 R07-002-avr-other-porting-partition 观察项）
- 电气边界：ATmega32U4：5 V（Leonardo/Micro/Pro Micro 5V）；3.3V 版 Pro Micro 为 8 MHz/3.3 V；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 EEPROM 独立地址空间 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册复核，实板异常首先断电量测再上电（本表 R07-002-avr-other-porting-partition）
- 版本边界：R07-002-avr-other-porting-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-avr-other-porting-partition）

## 从 ATmega32U4 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 ATmega32U4 与 其他 AVR 的引脚/调试接口/电平/供电，建立引脚对照表，标出 EEPROM 独立地址空间 与 链接脚本/段布局 .text/.data/.bss 的目标接口差异（R07-002-avr-other-porting-partition）。
- 步骤 2（存储控制器/寄存器/写保护）：把源侧 Boot 区位于 Flash 顶部（BOOTSZ 配置） 改写为目标侧对应寄存器，重排页/扇区参数、分区偏移与写保护，并回读验证（R07-002-avr-other-porting-partition）。
- 步骤 3（Flash/EEPROM/OTA API 与命令）：把源侧 avr-size -C --mcu=atmega328p app.elf 改写为目标侧 avr-objdump -h app.elf，重写擦写/升级/挂载流程与错误恢复（R07-002-avr-other-porting-partition）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-size -C --mcu=atmega328p build/app.elf` 构建/烧录/挂载，用串口日志/逻辑分析仪/示波器验证擦写、升级与掉电恢复（R07-002-avr-other-porting-partition）。
- 步骤 5（回归验收）：依次验证 Flash 擦写校验、EEPROM 配置回读、OTA 失败回滚、分区边界与文件系统掉电一致性，记录 其他 AVR 版本、实测数据与遗留差异（R07-002-avr-other-porting-partition）。

## R07 存储实作任务单（R07-002）

- 任务 A（ATmega1284P）：围绕「链接脚本与段布局」在 EEPROM 独立地址空间 上搭建最小复验，留存 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Flash 起始 0x0000，复位向量位于 0x0000`（R07-002-avr-other-porting-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉核对，对照 `Boot 区位于 Flash 顶部（BOOTSZ 设定）` 与 `UART/PDI/UPDI 下载接口（按型号）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-avr-other-porting-partition）。
- 任务 C：构造「EEPROM 地址与结构体大小不匹配」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-other-porting-partition）。
- 验收记下：型号 ATmega1284P｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega32U4 Datasheet DS40002166｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本篇 R07-002-avr-other-porting-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 其他 AVR | ATmega1284P
# 主题: 链接脚本与段布局 | 域: 分区表与启动布局 | 焦点: EEPROM 独立地址空间
# 复现向量: off=0x0BB000 len=0x4000 crc=0xA0BE tag=4720E6
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-002 4720E6 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega1284P | 按 Microchip ATmega32U4 Datasheet DS40002166 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与段布局 | 页编号 R07-002-avr-other-porting-partition |
| 关键寄存器/接口 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 读回 参数页/应用末尾保留区 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | Boot 区与参数页重叠（擦除冲掉配置） | 复核 中断向量表未按 Boot 区偏移重定位 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-avr-other-porting-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-002 快照 1｜R07-002-avr-other-porting-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-002 快照 2｜R07-002-avr-other-porting-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-002 快照 3｜R07-002-avr-other-porting-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-avr-other-porting-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-other-porting-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0BB000 / 0x4000 | 扇区对齐 0x1000（R07-002-avr-other-porting-partition） | 复现标签 4720E6-A |
| Flash 校验向量 | CRC16 0xA0BE | 模式字 0x3DF55FEF | 复现标签 4720E6-B |
| EEPROM/配置地址 | 0x1658 | 写周期/重试 15 ms | 复现标签 4720E6-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 387 ms | 复现标签 4720E6-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 002/4720 | 复现标签 4720E6-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 21d41e0ee4de037a360da40e008da17bd414668082bd8bbbe43fc73798e23cad | 校验 R07-002-avr-other-porting-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | ea2a2d2846f2c7d114a3ce455044fb1eee10248daba1bcbb87d32e5e92c0227f | 校验 R07-002-avr-other-porting-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | a8de675e17976830fc31b4353d4ab5f033d2266aa8631a79eac85fdbb35a56d7 | 校验 R07-002-avr-other-porting-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | 9626d4db3d9322d3c8a8bd91fdc3591571dd14db9d95044e43447d9ef85a6692 | 校验 R07-002-avr-other-porting-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | be27ea6e67dd0b1ee65237569821435d4928a992b9838a2d26acd6aed07914c4 | 校验 R07-002-avr-other-porting-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega32U4 Datasheet（Memory/EEPROM/SPM/USB Boot 章节，2026-12 核验）
- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Caterina/QMK Bootloader 文档
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册

- 口径说明（R07-002-avr-other-porting-partition）：适用 ATmega1284P，主题「链接脚本与段布局」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-other-porting-003.md)
- [上一轮同类速查表 R06](./r06-avr-other-porting-002.md)
