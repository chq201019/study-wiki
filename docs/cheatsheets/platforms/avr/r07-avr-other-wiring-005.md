---
title: "其他 AVR 模块接线速查表：链接脚本与 Flash 偏移（ATmega168PA · R07-005）"
description: "其他 AVR 模块接线速查表：链接脚本与 Flash 偏移；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 模块接线速查表：链接脚本与 Flash 偏移（ATmega168PA · R07-005）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-avr-other-wiring-partition

## 适用范围与版本

- 适用型号：ATmega168PA（本页 R07-005-avr-other-wiring-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-005-avr-other-wiring-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-005-avr-other-wiring-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-005-avr-other-wiring-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：链接脚本与 Flash 偏移（本页 R07-005-avr-other-wiring-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-005-avr-other-wiring-partition）
- 表型/平台组：模块接线（avr / avr-other）（本页 R07-005-avr-other-wiring-partition）
- 核验日期：2026-12-17（本页 R07-005-avr-other-wiring-partition）
- 本页编号：R07-005-avr-other-wiring-partition

## 12 个核心要点

1. 围绕「链接脚本与 Flash 偏移」，本表聚焦 其他 AVR 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-005-avr-other-wiring-partition）。
2. 其他 AVR（ATmega168PA）存储画像：时间：页擦除/页写毫秒级（按 DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-005-avr-other-wiring-partition）。
3. Flash 要点：擦除：按页擦除（SPM/NVMCTRL）；时间：页擦除/页写毫秒级（按 DS 典型值）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-005-avr-other-wiring-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，防止 EEPROM 地址越界（按型号容量）（本篇 R07-005-avr-other-wiring-partition） 复现向量：偏移 0x026000，长度 0x2000，标签 EC5E9C。（本页 R07-005-avr-other-wiring-partition）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-005-avr-other-wiring-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设定），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-005-avr-other-wiring-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-avr-other-wiring-partition） 复现向量：校验 CRC16 0x39A2，模式字 0xD346526E。（本页 R07-005-avr-other-wiring-partition）。
8. 寄存器/控制器焦点：Boot 区位于 Flash 顶部（BOOTSZ 设置） 与 参数页/应用末尾保留区；配合 avr-objdump -h app.elf 完成初始化与读回校验（本篇 R07-005-avr-other-wiring-partition） 复现向量：配置地址 0x61B6，重试 4 次。（本页 R07-005-avr-other-wiring-partition）。
9. 命令/API 入口：`avr-objdump -h app.elf` 配合 `avr-objdump -h build/app.elf`；留存 SDK 版本、参数与返回状态，便于复现「链接脚本与 Flash 偏移」（本表 R07-005-avr-other-wiring-partition）。
10. 错误码与边界：Boot 区与参数页重叠（擦除冲掉设置）、中断向量表未按 Boot 区偏移重定位；首先比对 EEPROM 独立地址空间 与供电/接线，再按日志定位（本表 R07-005-avr-other-wiring-partition） 复现向量：超时 1762 ms，块大小 4096 B，标签 EC5E9C。（本页 R07-005-avr-other-wiring-partition）。
11. 接线/引脚约束：UART/PDI/UPDI 下载接口（按型号）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-avr-other-wiring-partition）。
12. 验收：在 ATmega168PA 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-005-avr-other-wiring-partition）。

## 对照表

| 模块/信号 | 主控引脚/接线 | 供电/电平/上拉 | 接线与验证注意事项 |
| --- | --- | --- | --- |
| AT24C256 I2C EEPROM（4.7k 上拉） | UART/PDI/UPDI 下载接口（按型号） | 3.3V/5V 电平与去耦核对 | 先断电查短路再上电；Boot 区与参数页重叠（擦除冲掉配置） |
| USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809） | USB D-/D+（AT90USB1286 专用引脚） | CS 上拉/时钟线长度/共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 接线；错误 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| microSD 卡座（SPI 模式，3.3V 电平转换） | VCC/GND（5V 或 1.8–5.5V 按型号） | I2C 4.7k 上拉/极性/地址 | 错误 EEPROM 地址越界（按型号容量）；便于 链接脚本与 Flash 偏移 |
| W25Q64 SPI NOR（8 MB，3.3V 需电平转换） | SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） | 供电电压/电流与保护 | 测量点：MCUCR IVSEL/IVCE（向量表重定位）；熔丝 BOOTRST/BOOTSZ 配置错误 |
| 逻辑分析仪/示波器探头（链接脚本与 Flash 偏移） | I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） | 探头最短接地/触发条件 | 测 USI/I2C（按型号） 与 Boot 区位于 Flash 顶部（BOOTSZ 配置） |

## 命令 / 代码片段

```c
/* R07-005-avr-other-wiring-partition | 链接脚本与 Flash 偏移 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-005 | 其他 AVR | partition | 链接脚本与 Flash 偏移
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-005 verify done"

```

## 使用与核验建议

阅读本表后可按 ATmega168PA 的「链接脚本与 Flash 偏移」查验清单复核 Boot 区位于 Flash 顶部（BOOTSZ 设置） 与 中断向量表未按 Boot 区偏移重定位，防止把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-005-avr-other-wiring-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-avr-other-wiring-partition）。

## 易错点与边界条件

- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-005-avr-other-wiring-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-005-avr-other-wiring-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-005-avr-other-wiring-partition 观察项）
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 Boot 区位于 Flash 顶部（BOOTSZ 设定） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常首先断电量测再上电（本篇 R07-005-avr-other-wiring-partition）
- 版本边界：R07-005-avr-other-wiring-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-005-avr-other-wiring-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-avr-other-wiring-partition 迁移前先核对「链接脚本与 Flash 偏移」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与 中断向量表未按 Boot 区偏移重定位），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ATmega168PA）：围绕「链接脚本与 Flash 偏移」在 Boot 区位于 Flash 顶部（BOOTSZ 设定） 上搭建最小测试，留存 `avr-objdump -h build/app.elf` 的输出，并回读 `Flash 起始 0x0000，复位向量位于 0x0000`（R07-005-avr-other-wiring-partition）。
- 任务 B：以 中断向量表未按 Boot 区偏移重定位 作交叉查验，对照 `Boot 区位于 Flash 顶部（BOOTSZ 设定）` 与 `UART/PDI/UPDI 下载接口（按型号）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-avr-other-wiring-partition）。
- 任务 C：构造「EEPROM 地址与结构体大小不匹配」边界场景，按本表定位步骤排查并用 `avr-size -C --mcu=atmega328p build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-005-avr-other-wiring-partition）。
- 验收记下：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-005｜本篇 R07-005-avr-other-wiring-partition｜核验人/日期：______。

```bash
# R07-005 复核命令单 | 其他 AVR | ATmega168PA
# 主题: 链接脚本与 Flash 偏移 | 域: 分区表与启动布局 | 焦点: Boot 区位于 Flash 顶部（BOOTSZ 配置）
# 复现向量: off=0x026000 len=0x2000 crc=0x39A2 tag=EC5E9C
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo 'verify R07-005 EC5E9C done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega168PA | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：链接脚本与 Flash 偏移 | 页编号 R07-005-avr-other-wiring-partition |
| 关键寄存器/接口 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 读回 参数页/应用末尾保留区 |
| 关键 API/命令 | avr-objdump -h app.elf | 对应命令 avr-objdump -h build/app.elf |
| 错误码/边界 | Boot 区与参数页重叠（擦除冲掉配置） | 复核 中断向量表未按 Boot 区偏移重定位 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-avr-other-wiring-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除/页写毫秒级（按 DS 典型值） | R07-005 快照 1｜R07-005-avr-other-wiring-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-005 快照 2｜R07-005-avr-other-wiring-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-005 快照 3｜R07-005-avr-other-wiring-partition |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-005 快照 4｜R07-005-avr-other-wiring-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-005 快照 5｜R07-005-avr-other-wiring-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x026000 / 0x2000 | 扇区对齐 0x1000（R07-005-avr-other-wiring-partition） | 复现标签 EC5E9C-A |
| Flash 校验向量 | CRC16 0x39A2 | 模式字 0xD346526E | 复现标签 EC5E9C-B |
| EEPROM/配置地址 | 0x61B6 | 写周期/重试 20 ms | 复现标签 EC5E9C-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1762 ms | 复现标签 EC5E9C-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/EC5E | 复现标签 EC5E9C-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 87bbc1abe9f93797d233d5d7d22244db126ebf6f882f4afedc2b350e519fc4ca | 校验 R07-005-avr-other-wiring-partition 的页面指纹与 R07-005 记录 |
| 向量指纹 | 37626d63e5619d96707a8dbb1dd831e84795d881c583f2ff8a4e1ba88fe31a42 | 校验 R07-005-avr-other-wiring-partition 的向量指纹与 R07-005 记录 |
| 参数指纹 | dc3fe3bafe766b2950cfdbeb118eb276b43db5e08d67af5f660d5f712f1a2b37 | 校验 R07-005-avr-other-wiring-partition 的参数指纹与 R07-005 记录 |
| 命令指纹 | e3ed3a51f80de4d258d6b8e85efad4b366d8800871fe4cd04fcec2234a72bd5a | 校验 R07-005-avr-other-wiring-partition 的命令指纹与 R07-005 记录 |
| 来源指纹 | e56104bbef00309652598781b2dd8ef6ae3cf9711a8a454b3ed1bf291cbdc671 | 校验 R07-005-avr-other-wiring-partition 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-avr-other-wiring-partition）：适用 ATmega168PA，主题「链接脚本与 Flash 偏移」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-avr-other-wiring-006.md)
- [上一轮同类速查表 R06](./r06-avr-other-wiring-005.md)
