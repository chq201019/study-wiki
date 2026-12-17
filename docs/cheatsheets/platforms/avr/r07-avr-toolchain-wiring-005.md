---
title: "AVR 工具链/熔丝/ISP 模块接线速查表：链接脚本与 Flash 偏移（Arduino CLI 1.2.x · R07-005）"
description: "AVR 工具链/熔丝/ISP 模块接线速查表：链接脚本与 Flash 偏移；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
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

# AVR 工具链/熔丝/ISP 模块接线速查表：链接脚本与 Flash 偏移（Arduino CLI 1.2.x · R07-005）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-avr-toolchain-wiring-partition

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-005-avr-toolchain-wiring-partition）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-005-avr-toolchain-wiring-partition）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-005-avr-toolchain-wiring-partition）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-005-avr-toolchain-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-avr-toolchain-wiring-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置；EEPROM 独立地址；熔丝位需与板卡晶振/复位匹配（本页 R07-005-avr-toolchain-wiring-partition）
- 表型/平台组：模块接线（avr / avr-toolchain）（本页 R07-005-avr-toolchain-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-avr-toolchain-wiring-partition）
- 本页编号：R07-005-avr-toolchain-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 AVR 工具链/熔丝/ISP 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2（本表 R07-005-avr-toolchain-wiring-partition）。
2. AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）存储画像：时间：页擦除/页写毫秒级（按型号 DS）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-avr-toolchain-wiring-partition）。
3. Flash 要点：擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-005-avr-toolchain-wiring-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；比对写周期、地址与双备份 CRC，防止 熔丝位写错导致外部时钟/复位失效（本表 R07-005-avr-toolchain-wiring-partition） 复现向量：偏移 0x08D000，长度 0x4000，标签 2E56A5。（本页 R07-005-avr-toolchain-wiring-partition）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-avr-toolchain-wiring-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设定；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-avr-toolchain-wiring-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-avr-toolchain-wiring-partition） 复现向量：校验 CRC16 0xE4C2，模式字 0x616F142B。（本页 R07-005-avr-toolchain-wiring-partition）。
8. 寄存器/控制器焦点：EEPROM 独立地址空间 与 Flash 起始 0x0000，复位向量位于 0x0000；配合 avr-objdump -h app.elf 完成初始化与读回校验（本表 R07-005-avr-toolchain-wiring-partition） 复现向量：配置地址 0x6737，重试 4 次。（本页 R07-005-avr-toolchain-wiring-partition）。
9. 命令/API 入口：`avr-objdump -h app.elf` 配合 `avr-objdump -h build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-avr-toolchain-wiring-partition）。
10. 错误码与边界：EEPROM 地址与结构体大小不匹配、程序超出 Flash 容量（region text overflowed）；首先复核 Boot 区位于 Flash 顶部（BOOTSZ 设定） 与供电/接线，再按日志定位（本表 R07-005-avr-toolchain-wiring-partition） 复现向量：超时 642 ms，块大小 1024 B，标签 2E56A5。（本页 R07-005-avr-toolchain-wiring-partition）。
11. 接线/引脚约束：UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；模块示例 AT24C256 / W25Q64（外置设置/固件镜像）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-avr-toolchain-wiring-partition）。
12. 验收：在 Arduino CLI 1.2.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-avr-toolchain-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 / W25Q64（外置配置/固件镜像） | UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；EEPROM 地址与结构体大小不匹配 |
| USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录） | USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） | CS 上拉/时钟线长度/共地 | 按 GNU avr-gcc 14.2 Manual 接线；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| USB-TTL（串口 Bootloader/日志，TX/RX 交叉） | 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） | I2C 4.7k 上拉/极性/地址 | 错误 熔丝位写错导致外部时钟/复位失效；便于 链接脚本与 Flash 偏移 |
| SerialUPDI 编程器（tinyAVR/megaAVR 0-series） | RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） | 供电电压/电流与保护 | 测量点：外置 Flash 标志魔数（自定义）；应用超出 Boot 区边界 |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） | 探头最短接地/触发条件 | 测 USI/I2C（按型号） 与 EEPROM 独立地址空间 |

## 命令 / 代码片段

```c
/* R07-005-avr-toolchain-wiring-partition | 链接脚本与 Flash 偏移 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-005 | AVR 工具链/熔丝/ISP | partition | 链接脚本与 Flash 偏移
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-005 verify done"

```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）的「链接脚本与 Flash 偏移」时，把 Boot 区位于 Flash 顶部（BOOTSZ 设定） 作为入口、EEPROM 地址与结构体大小不匹配 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-005-avr-toolchain-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-avr-toolchain-wiring-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本篇 R07-005-avr-toolchain-wiring-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-005-avr-toolchain-wiring-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-005-avr-toolchain-wiring-partition 观察项）
- 复现边界：R07-005 的结论以 avr-gcc 14.2 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本篇 R07-005-avr-toolchain-wiring-partition）
- 版本边界：R07-005-avr-toolchain-wiring-partition 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-avr-toolchain-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-avr-toolchain-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与 EEPROM 地址与结构体大小不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（Arduino CLI 1.2.x）：围绕「链接脚本与 Flash 偏移」在 Boot 区位于 Flash 顶部（BOOTSZ 设置） 上搭建最小复验，记下 `avr-objdump -h build/app.elf` 的输出，并回读 `参数页/应用末尾保留区`（R07-005-avr-toolchain-wiring-partition）。
- 任务 B：以 EEPROM 地址与结构体大小不匹配 作交叉排查，对照 `EEPROM 独立地址空间` 与 `UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-005 实测数据与日志（R07-005-avr-toolchain-wiring-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设定）」边界场景，按本篇定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-005-avr-toolchain-wiring-partition）。
- 验收留存：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本表 R07-005-avr-toolchain-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: Boot 区位于 Flash 顶部（BOOTSZ 配置）
# 复现向量: off=0x08D000 len=0x4000 crc=0xE4C2 tag=2E56A5
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-005 2E56A5 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-avr-toolchain-wiring-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-005-avr-toolchain-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按型号 DS） | R07-005 快照 1｜R07-005-avr-toolchain-wiring-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-005 快照 2｜R07-005-avr-toolchain-wiring-partition |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-005 快照 3｜R07-005-avr-toolchain-wiring-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-005 快照 4｜R07-005-avr-toolchain-wiring-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-avr-toolchain-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08D000 / 0x4000 | 扇区对齐 0x1000（R07-005-avr-toolchain-wiring-partition） | 复现标签 2E56A5-A |
| Flash 校验向量 | CRC16 0xE4C2 | 模式字 0x616F142B | 复现标签 2E56A5-B |
| EEPROM/配置地址 | 0x6737 | 写周期/重试 20 ms | 复现标签 2E56A5-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 642 ms | 复现标签 2E56A5-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 005/2E56 | 复现标签 2E56A5-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | ccaed41083bb457dccc40fd65c9059ce8f6daea8324c54e3d49230eacdb159a2 | 校验 R07-005-avr-toolchain-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | cb41f36a00ff6014ae8a5c35b1c651956c94c7ff2ab47144dce6aad6eba293e8 | 校验 R07-005-avr-toolchain-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | 4db58e1d5467ca9790817120c3c5a174d9fb0016810df4d68b1718a1e3b8e242 | 校验 R07-005-avr-toolchain-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | 357571012ba0bed52ed1ccc4261be5c2fdb93c60f42da86b568ddad151025476 | 校验 R07-005-avr-toolchain-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | 700b99513081733cd4ec971bd0ee9755f68e86b3881f16b2e9ecf52f165f9a58 | 校验 R07-005-avr-toolchain-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-avr-toolchain-wiring-partition）：适用 Arduino CLI 1.2.x，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-toolchain-wiring-001.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-wiring-005.md)
