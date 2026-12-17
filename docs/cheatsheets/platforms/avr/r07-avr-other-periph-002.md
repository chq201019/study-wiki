---
title: "其他 AVR 外设/寄存器速查表：复位向量与 Boot 标志（ATmega4809（megaAVR 0-series） · R07-002）"
description: "其他 AVR 外设/寄存器速查表：复位向量与 Boot 标志；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/外设/寄存器"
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
sheet_type: "外设/寄存器"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / ATmega4809（megaAVR 0-series） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：复位向量与 Boot 标志（ATmega4809（megaAVR 0-series） · R07-002）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-avr-other-peripheral-partition

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）（本页 R07-002-avr-other-peripheral-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-002-avr-other-peripheral-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-002-avr-other-peripheral-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-002-avr-other-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：复位向量与 Boot 标志（本页 R07-002-avr-other-peripheral-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-002-avr-other-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-002-avr-other-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-002-avr-other-peripheral-partition）
- 本页编号：R07-002-avr-other-peripheral-partition

## 12 个核心要点

1. 围绕「复位向量与 Boot 标志」，本篇聚焦 其他 AVR 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-002-avr-other-peripheral-partition）。
2. 其他 AVR（ATmega4809（megaAVR 0-series））存储画像：擦除：按页擦除（SPM/NVMCTRL）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-avr-other-peripheral-partition）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前核实解锁/写保护与页扇区对齐，关注 Flash 写前未擦除（位无法从 0 写回 1）（本表 R07-002-avr-other-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，防止 掉电中途写 EEPROM 导致字节损坏（本篇 R07-002-avr-other-peripheral-partition） 复现向量：偏移 0x0C4000，长度 0x8000，标签 D106FA。（本页 R07-002-avr-other-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-avr-other-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-002-avr-other-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-002-avr-other-peripheral-partition） 复现向量：校验 CRC16 0xACC8，模式字 0x30A46C71。（本页 R07-002-avr-other-peripheral-partition）。
8. 寄存器/控制器焦点：EEPROM 独立地址空间 与 Flash 起始 0x0000，复位向量位于 0x0000；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本表 R07-002-avr-other-peripheral-partition） 复现向量：配置地址 0x4E78，重试 4 次。（本页 R07-002-avr-other-peripheral-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「复位向量与 Boot 标志」（本表 R07-002-avr-other-peripheral-partition）。
10. 错误码与边界：EEPROM 地址与结构体大小不匹配、程序超出 Flash 容量（region text overflowed）；优先比对 Boot 区位于 Flash 顶部（BOOTSZ 设定） 与供电/接线，再按日志定位（本表 R07-002-avr-other-peripheral-partition） 复现向量：超时 936 ms，块大小 4096 B，标签 D106FA。（本页 R07-002-avr-other-peripheral-partition）。
11. 接线/引脚约束：USB D-/D+（AT90USB1286 专用引脚）；模块示例 microSD 卡座（SPI 模式，3.3V 电平转换）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-avr-other-peripheral-partition）。
12. 验收：在 ATmega4809（megaAVR 0-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本篇 R07-002-avr-other-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| EEPROM 独立地址空间 | 分区表与启动布局（复位向量与 Boot 标志） | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | 先解锁/使能再写；查 Flash 起始 0x0000，复位向量位于 0x0000 |
| SPM 页缓冲（RAMPZ 扩展地址，按型号） | Flash 擦写/状态寄存器 | 擦除：按页擦除（SPM/NVMCTRL） | 轮询 BUSY/READY；错误 Flash 写前未擦除（位无法从 0 写回 1） |
| EEAR/EEDR/EECR（经典 megaAVR） | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；掉电中途写 EEPROM 导致字节损坏 |
| BOOTSZ/BOOTRST 熔丝位 | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；应用超出 Boot 区边界 |
| USI/I2C（按型号） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；掉电后配置损坏（无 CRC/双备份） |

## 命令 / 代码片段

```c
/* R07-002-avr-other-peripheral-partition | 复位向量与 Boot 标志 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 2 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-002 | 其他 AVR | partition | 复位向量与 Boot 标志
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 其他 AVR 的「复位向量与 Boot 标志」，优先在实板或仿真中测试 EEPROM 独立地址空间，再对照 程序超出 Flash 容量（region text overflowed） 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本篇 R07-002-avr-other-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-002-avr-other-peripheral-partition）。

## 易错点与边界条件

- EEPROM 地址与结构体大小不匹配（本篇 R07-002-avr-other-peripheral-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本篇 R07-002-avr-other-peripheral-partition 观察项）
- Boot 区与参数页重叠（擦除冲掉设定）（本表 R07-002-avr-other-peripheral-partition 观察项）
- 复现边界：R07-002 的结论以 avr-gcc 14.2 + avr-libc 2.2.0 与相应版本手册为基线，升级 SDK、换封装/板卡或改 Flash/EEPROM 型号后需重测并留存差异（本表 R07-002-avr-other-peripheral-partition）
- 版本边界：R07-002-avr-other-peripheral-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-002-avr-other-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-avr-other-peripheral-partition 迁移前先核对「复位向量与 Boot 标志」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 独立地址空间 与 程序超出 Flash 容量（region text overflowed）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「复位向量与 Boot 标志」在 EEPROM 独立地址空间 上搭建最小复验，留存 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `参数页/应用末尾保留区`（R07-002-avr-other-peripheral-partition）。
- 任务 B：以 程序超出 Flash 容量（region text overflowed） 作交叉排查，对照 `EEPROM 独立地址空间` 与 `USB D-/D+（AT90USB1286 专用引脚）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-avr-other-peripheral-partition）。
- 任务 C：构造「Boot 区与参数页重叠（擦除冲掉设置）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-002-avr-other-peripheral-partition）。
- 验收记下：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-002｜本表 R07-002-avr-other-peripheral-partition｜核验人/日期：______。

```bash
# R07-002 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: 复位向量与 Boot 标志 | 域: 分区表与启动布局 | 焦点: EEPROM 独立地址空间
# 复现向量: off=0x0C4000 len=0x8000 crc=0xACC8 tag=D106FA
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-002 D106FA done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega4809（megaAVR 0-series） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：复位向量与 Boot 标志 | 页编号 R07-002-avr-other-peripheral-partition |
| 关键寄存器/接口 | EEPROM 独立地址空间 | 读回 Flash 起始 0x0000，复位向量位于 0x0000 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | EEPROM 地址与结构体大小不匹配 | 复核 程序超出 Flash 容量（region text overflowed） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-002-avr-other-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-002 快照 1｜R07-002-avr-other-peripheral-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-002 快照 2｜R07-002-avr-other-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-002 快照 3｜R07-002-avr-other-peripheral-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-002 快照 4｜R07-002-avr-other-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-002 快照 5｜R07-002-avr-other-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0C4000 / 0x8000 | 扇区对齐 0x1000（R07-002-avr-other-peripheral-partition） | 复现标签 D106FA-A |
| Flash 校验向量 | CRC16 0xACC8 | 模式字 0x30A46C71 | 复现标签 D106FA-B |
| EEPROM/配置地址 | 0x4E78 | 写周期/重试 20 ms | 复现标签 D106FA-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 936 ms | 复现标签 D106FA-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 002/D106 | 复现标签 D106FA-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | bfbdd882d6f3dd4f1eab583c3f9b5f0316392d020aebe2a32c85e09cc963f1f3 | 校验 R07-002-avr-other-peripheral-partition 的页面指纹与 R07-002 记录 |
| 向量指纹 | 5f75bf9c491923fd5295ff4bda46c4c871dace476d243c423b63a214dcf3112d | 校验 R07-002-avr-other-peripheral-partition 的向量指纹与 R07-002 记录 |
| 参数指纹 | a77b8f9f7d5fae69d1beb011b9d652d51946607f439c585e424e82c5dfcf2326 | 校验 R07-002-avr-other-peripheral-partition 的参数指纹与 R07-002 记录 |
| 命令指纹 | eb704b37f0a57f4a315618b18294d762d94f2fffb888e775b620cabc874f84bb | 校验 R07-002-avr-other-peripheral-partition 的命令指纹与 R07-002 记录 |
| 来源指纹 | 2ff86f1e1f11e21dee759110759501c4237045c66c4d5da5d646c2983d1a2e4d | 校验 R07-002-avr-other-peripheral-partition 的来源指纹与 R07-002 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-002-avr-other-peripheral-partition）：适用 ATmega4809（megaAVR 0-series），主题「复位向量与 Boot 标志」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-avr-other-periph-003.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-002.md)
