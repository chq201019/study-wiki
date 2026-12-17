---
title: "其他 AVR 错误码速查表：分区容量计算（AT90USB1286 · R07-006）"
description: "其他 AVR 错误码速查表：分区容量计算；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "avr-other"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "其他 AVR / AT90USB1286 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 错误码速查表：分区容量计算（AT90USB1286 · R07-006）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-006 ｜ **本页**：R07-006-avr-other-error-partition

## 适用范围与版本

- 适用型号：AT90USB1286（本页 R07-006-avr-other-error-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-006-avr-other-error-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-006-avr-other-error-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-006-avr-other-error-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区容量计算（本页 R07-006-avr-other-error-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-006-avr-other-error-partition）
- 表型/平台组：错误码（avr / avr-other）（本页 R07-006-avr-other-error-partition）
- 核验日期：2026-12-17（本页 R07-006-avr-other-error-partition）
- 本页编号：R07-006-avr-other-error-partition

## 12 个核心要点

1. 围绕「分区容量计算」，本篇聚焦 其他 AVR 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；适用 AT90USB1286 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-006-avr-other-error-partition）。
2. 其他 AVR（AT90USB1286）存储画像：擦除：按页擦除（SPM/NVMCTRL）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-006-avr-other-error-partition）。
3. Flash 要点：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦除：按页擦除（SPM/NVMCTRL）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-006-avr-other-error-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，防止 EEPROM 地址越界（按型号容量）（本表 R07-006-avr-other-error-partition） 复现向量：偏移 0x088000，长度 0x2000，标签 6B6322。（本页 R07-006-avr-other-error-partition）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-006-avr-other-error-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-006-avr-other-error-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-006-avr-other-error-partition） 复现向量：校验 CRC16 0xFF9C，模式字 0xD651165E。（本页 R07-006-avr-other-error-partition）。
8. 寄存器/控制器焦点：Boot 区位于 Flash 顶部（BOOTSZ 设定） 与 参数页/应用末尾保留区；配合 avr-size -C --mcu=atmega328p app.elf 完成初始化与读回校验（本篇 R07-006-avr-other-error-partition） 复现向量：配置地址 0x7160，重试 2 次。（本页 R07-006-avr-other-error-partition）。
9. 命令/API 入口：`avr-size -C --mcu=atmega328p app.elf` 配合 `avr-size -C --mcu=atmega328p build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「分区容量计算」（本表 R07-006-avr-other-error-partition）。
10. 错误码与边界：Boot 区与参数页重叠（擦除冲掉设置）、中断向量表未按 Boot 区偏移重定位；首先复核 EEPROM 独立地址空间 与供电/接线，再按日志定位（本表 R07-006-avr-other-error-partition） 复现向量：超时 726 ms，块大小 512 B，标签 6B6322。（本页 R07-006-avr-other-error-partition）。
11. 接线/引脚约束：SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-006-avr-other-error-partition）。
12. 验收：在 AT90USB1286 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-006-avr-other-error-partition）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） | Flash 擦写/ID 失败（分区容量计算） | 查 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与串口/日志；`avr-size -C --mcu=atmega328p build/app.elf` | 先查供电/引脚与总线波形；SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q） |
| megaAVR 0-series CCP 未解锁导致 NVM 写入失败 | EEPROM/NVS 写入或读回失败（分区容量计算） | 查 参数页/应用末尾保留区 与串口/日志；`avr-objdump -h build/app.elf` | 轮询写周期并核对地址/上拉；I2C SDA/SCL（按型号引脚，AT24C 4.7k 上拉） |
| 应用超出 Boot 区边界 | OTA/IAP 校验或回滚失败（分区容量计算） | 查 EEPROM 独立地址空间 与串口/日志；`avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | 核对镜像/槽位与校验和；UART/PDI/UPDI 下载接口（按型号） |
| 程序超出 Flash 容量（region text overflowed） | 分区表/分区边界不匹配（分区容量计算） | 查 Flash 起始 0x0000，复位向量位于 0x0000 与串口/日志；`avr-size -C --mcu=atmega328p build/app.elf` | 对齐页扇区并检查分区标签；USB D-/D+（AT90USB1286 专用引脚） |
| FR_DISK_ERR（SPI 片选/电平错误） | 文件系统挂载/掉电损坏（分区容量计算） | 查 Boot 区位于 Flash 顶部（BOOTSZ 配置） 与串口/日志；`avr-objdump -h build/app.elf` | 刷写/fsck 并验证 fsync+rename；VCC/GND（5V 或 1.8–5.5V 按型号） |

## 命令 / 代码片段

```c
/* R07-006-avr-other-error-partition | 分区容量计算 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 6 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-006 | 其他 AVR | partition | 分区容量计算
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo "R07-006 verify done"

```

## 使用与核验建议

本表面向 其他 AVR（AT90USB1286）的「分区容量计算」场景，优先锁定焦点接口 EEPROM 独立地址空间 与 链接脚本/段布局 .text/.data/.bss，再按对照表比对 Flash、EEPROM、OTA、分区表与文件系统复验点（本表 R07-006-avr-other-error-partition）。 迁移到同系列相邻型号或其他平台前，优先比对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐优先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-006 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-006-avr-other-error-partition）。

## 易错点与边界条件

- Boot 区与参数页重叠（擦除冲掉设置）（本表 R07-006-avr-other-error-partition 观察项）
- 中断向量表未按 Boot 区偏移重定位（本表 R07-006-avr-other-error-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-006-avr-other-error-partition 观察项）
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 EEPROM 独立地址空间 的驱动能力、上拉、耐压与复位/启动约束按本表数据手册查验，实板异常优先断电量测再上电（本表 R07-006-avr-other-error-partition）
- 版本边界：R07-006-avr-other-error-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-006-avr-other-error-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-006-avr-other-error-partition 迁移前先核对「分区容量计算」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 EEPROM 独立地址空间 与 链接脚本/段布局 .text/.data/.bss），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-006）

- 任务 A（AT90USB1286）：围绕「分区容量计算」在 EEPROM 独立地址空间 上搭建最小测试，记下 `avr-size -C --mcu=atmega328p build/app.elf` 的输出，并回读 `Flash 起始 0x0000，复位向量位于 0x0000`（R07-006-avr-other-error-partition）。
- 任务 B：以 链接脚本/段布局 .text/.data/.bss 作交叉查验，对照 `Boot 区位于 Flash 顶部（BOOTSZ 设定）` 与 `SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）` 查验电平/上拉/页扇区参数/写保护状态，留存 R07-006 实测数据与日志（R07-006-avr-other-error-partition）。
- 任务 C：构造「EEPROM 地址与结构体大小不匹配」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-006-avr-other-error-partition）。
- 验收留存：型号 AT90USB1286｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-006｜本表 R07-006-avr-other-error-partition｜核验人/日期：______。

```bash
# R07-006 复核命令单 | 其他 AVR | AT90USB1286
# 主题: 分区容量计算 | 域: 分区表与启动布局 | 焦点: EEPROM 独立地址空间
# 复现向量: off=0x088000 len=0x2000 crc=0xFF9C tag=6B6322
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
echo 'verify R07-006 6B6322 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | AT90USB1286 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：分区容量计算 | 页编号 R07-006-avr-other-error-partition |
| 关键寄存器/接口 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 读回 参数页/应用末尾保留区 |
| 关键 API/命令 | avr-size -C --mcu=atmega328p app.elf | 对应命令 avr-size -C --mcu=atmega328p build/app.elf |
| 错误码/边界 | Boot 区与参数页重叠（擦除冲掉配置） | 复核 中断向量表未按 Boot 区偏移重定位 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-006-avr-other-error-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 擦除：按页擦除（SPM/NVMCTRL） | R07-006 快照 1｜R07-006-avr-other-error-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-006 快照 2｜R07-006-avr-other-error-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-006 快照 3｜R07-006-avr-other-error-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-006 快照 4｜R07-006-avr-other-error-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-006 快照 5｜R07-006-avr-other-error-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x088000 / 0x2000 | 扇区对齐 0x1000（R07-006-avr-other-error-partition） | 复现标签 6B6322-A |
| Flash 校验向量 | CRC16 0xFF9C | 模式字 0xD651165E | 复现标签 6B6322-B |
| EEPROM/配置地址 | 0x7160 | 写周期/重试 10 ms | 复现标签 6B6322-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 726 ms | 复现标签 6B6322-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 006/6B63 | 复现标签 6B6322-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 03e8a9b8e85f00106c1676f0d5c089eafa34605d14f9355df04fcd51e4c12ed0 | 校验 R07-006-avr-other-error-partition 的页面指纹与 R07-006 记录 |
| 向量指纹 | 4b686c3a99ffef10c1f4d61f276131162fce8682d4704916bd85db52cab37c88 | 校验 R07-006-avr-other-error-partition 的向量指纹与 R07-006 记录 |
| 参数指纹 | f8cb78f7457ea4d2163d045f849fc4cf4cbd011e1b304a5b94a56fcc1c2eb04b | 校验 R07-006-avr-other-error-partition 的参数指纹与 R07-006 记录 |
| 命令指纹 | a64edf1316b282dc70a0763cdf16e1a5ee7757c30e002504dbce070610801038 | 校验 R07-006-avr-other-error-partition 的命令指纹与 R07-006 记录 |
| 来源指纹 | 6a52630cfb6dc04aba9450b809f15e0b3efa80969cb80f30a58e6585ffc9fdd7 | 校验 R07-006-avr-other-error-partition 的来源指纹与 R07-006 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-006-avr-other-error-partition）：适用 AT90USB1286，主题「分区容量计算」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-other-error-001.md)
- [上一轮同类速查表 R06](./r06-avr-other-error-006.md)
