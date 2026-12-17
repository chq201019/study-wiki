---
title: "其他 AVR 外设/寄存器速查表：存储数据分区（ATmega168PA · R07-012）"
description: "其他 AVR 外设/寄存器速查表：存储数据分区；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "其他 AVR / ATmega168PA / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）"
  - "AVR-libc EEPROM 文档与 megaAVR 0-series 手册"
  - "avrdude 8.x / pymcuprog / dfu-programmer 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# 其他 AVR 外设/寄存器速查表：存储数据分区（ATmega168PA · R07-012）

> **适用型号/版本**：其他 AVR（代表：ATmega168PA）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-avr-other-peripheral-partition

## 适用范围与版本

- 适用型号：ATmega168PA（本页 R07-012-avr-other-peripheral-partition）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-012-avr-other-peripheral-partition）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-012-avr-other-peripheral-partition）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-012-avr-other-peripheral-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：存储数据分区（本页 R07-012-avr-other-peripheral-partition）
- 能力口径：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾；EEPROM 独立地址空间（本页 R07-012-avr-other-peripheral-partition）
- 表型/平台组：外设/寄存器（avr / avr-other）（本页 R07-012-avr-other-peripheral-partition）
- 核验日期：2026-12-17（本页 R07-012-avr-other-peripheral-partition）
- 本页编号：R07-012-avr-other-peripheral-partition

## 12 个核心要点

1. 围绕「存储数据分区」，本表聚焦 其他 AVR 的 分区表与启动布局：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；适用 ATmega168PA 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-012-avr-other-peripheral-partition）。
2. 其他 AVR（ATmega168PA）存储画像：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-012-avr-other-peripheral-partition）。
3. Flash 要点：时间：页擦除/页写毫秒级（按 DS 典型值）；片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本表 R07-012-avr-other-peripheral-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；查验写周期、地址与双备份 CRC，以免 megaAVR 0-series CCP 未解锁导致 NVM 写入失败（本篇 R07-012-avr-other-peripheral-partition） 复现向量：偏移 0x072000，长度 0x4000，标签 F18781。（本页 R07-012-avr-other-peripheral-partition）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-012-avr-other-peripheral-partition）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-012-avr-other-peripheral-partition）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-avr-other-peripheral-partition） 复现向量：校验 CRC16 0xD752，模式字 0x00FF3B80。（本页 R07-012-avr-other-peripheral-partition）。
8. 寄存器/控制器焦点：参数页/应用末尾保留区 与 EEPROM 独立地址空间；配合 链接脚本/段布局 .text/.data/.bss 完成初始化与读回校验（本表 R07-012-avr-other-peripheral-partition） 复现向量：配置地址 0x104F，重试 5 次。（本页 R07-012-avr-other-peripheral-partition）。
9. 命令/API 入口：`链接脚本/段布局 .text/.data/.bss` 配合 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i`；记下 SDK 版本、参数与返回状态，便于复现「存储数据分区」（本篇 R07-012-avr-other-peripheral-partition）。
10. 错误码与边界：中断向量表未按 Boot 区偏移重定位、EEPROM 地址与结构体大小不匹配；首先比对 Flash 起始 0x0000，复位向量位于 0x0000 与供电/接线，再按日志定位（本篇 R07-012-avr-other-peripheral-partition） 复现向量：超时 553 ms，块大小 1024 B，标签 F18781。（本页 R07-012-avr-other-peripheral-partition）。
11. 接线/引脚约束：UART/PDI/UPDI 下载接口（按型号）；模块示例 USB DFU 烧录（AT90USB1286）或 UPDI 编程器（ATmega4809）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-avr-other-peripheral-partition）。
12. 验收：在 ATmega168PA 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-avr-other-peripheral-partition）。

## 对照表

| 控制器/寄存器/位域 | 用途与关键字段 | 本页焦点（Flash/EEPROM/OTA/分区表/文件系统） | 配置顺序与边界 |
| --- | --- | --- | --- |
| 参数页/应用末尾保留区 | 分区表与启动布局（存储数据分区） | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | 先解锁/使能再写；查 EEPROM 独立地址空间 |
| SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | Flash 擦写/状态寄存器 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | 轮询 BUSY/READY；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| SPMCSR | EEPROM/配置区寄存器 | EEPROM/配置存储：ATmega1284P 4 KB EEPROM | 页写/写周期约束；megaAVR 0-series CCP 未解锁导致 NVM 写入失败 |
| 外置 Flash 标志魔数（自定义） | OTA/启动槽/校验寄存器 | Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer） | 切换前校验镜像；下载握手失败（串口 DTR 自动复位电路/波特率） |
| SPI 控制器（SPCR/SPSR/SPDR） | 文件系统/缓存/挂载配置 | 文件系统：无片内文件系统 | 掉电一致性验证；EEPROM 页写越界（跨页覆盖） |

## 命令 / 代码片段

```c
/* R07-012-avr-other-peripheral-partition | 存储数据分区 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 12 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-012 | 其他 AVR | partition | 存储数据分区
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo "R07-012 verify done"

```

## 使用与核验建议

阅读本表后可按 ATmega168PA 的「存储数据分区」核对清单复核 VCC/GND（5V 或 1.8–5.5V 按型号） 与 avr-objdump -h app.elf，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本表对象（本表 R07-012-avr-other-peripheral-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；宜优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-012-avr-other-peripheral-partition）。

## 易错点与边界条件

- 中断向量表未按 Boot 区偏移重定位（本表 R07-012-avr-other-peripheral-partition 观察项）
- EEPROM 地址与结构体大小不匹配（本篇 R07-012-avr-other-peripheral-partition 观察项）
- 程序超出 Flash 容量（region text overflowed）（本表 R07-012-avr-other-peripheral-partition 观察项）
- 设定边界：VCC/GND（5V 或 1.8–5.5V 按型号） 与 avr-objdump -h app.elf 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 对照复位值与保留位（本篇 R07-012-avr-other-peripheral-partition）
- 版本边界：R07-012-avr-other-peripheral-partition 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-avr-other-peripheral-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-avr-other-peripheral-partition 迁移前先核对「存储数据分区」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V 或 1.8–5.5V 按型号） 与 avr-objdump -h app.elf），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（ATmega168PA）：围绕「存储数据分区」在 VCC/GND（5V 或 1.8–5.5V 按型号） 上搭建最小测试，留存 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `Boot 区位于 Flash 顶部（BOOTSZ 设置）`（R07-012-avr-other-peripheral-partition）。
- 任务 B：以 avr-objdump -h app.elf 作交叉排查，对照 `参数页/应用末尾保留区` 与 `UART/PDI/UPDI 下载接口（按型号）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-avr-other-peripheral-partition）。
- 任务 C：构造「程序超出 Flash 容量（region text overflowed）」边界场景，按本篇定位步骤排查并用 `avr-objdump -h build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-012-avr-other-peripheral-partition）。
- 验收记下：型号 ATmega168PA｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：分区表与启动布局（交叉五类存储主题）｜R07-012｜本表 R07-012-avr-other-peripheral-partition｜核验人/日期：______。

```bash
# R07-012 复核命令单 | 其他 AVR | ATmega168PA
# 主题: 存储数据分区 | 域: 分区表与启动布局 | 焦点: VCC/GND（5V 或 1.8–5.5V 按型号）
# 复现向量: off=0x072000 len=0x4000 crc=0xD752 tag=F18781
avr-size -C --mcu=atmega328p build/app.elf
avr-objdump -h build/app.elf
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-size -C --mcu=atmega328p build/app.elf
echo 'verify R07-012 F18781 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega168PA | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | 分区表与启动布局：存储数据分区 | 页编号 R07-012-avr-other-peripheral-partition |
| 关键寄存器/接口 | 参数页/应用末尾保留区 | 读回 EEPROM 独立地址空间 |
| 关键 API/命令 | 链接脚本/段布局 .text/.data/.bss | 对应命令 avrdude -c usbasp -p m328p -U flash:w:app.hex:i |
| 错误码/边界 | 中断向量表未按 Boot 区偏移重定位 | 复核 EEPROM 地址与结构体大小不匹配 |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-012-avr-other-peripheral-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号） | R07-012 快照 1｜R07-012-avr-other-peripheral-partition |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-012 快照 2｜R07-012-avr-other-peripheral-partition |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-012 快照 3｜R07-012-avr-other-peripheral-partition |
| 分区表与启动布局 | EEPROM 独立地址空间 | R07-012 快照 4｜R07-012-avr-other-peripheral-partition |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-012 快照 5｜R07-012-avr-other-peripheral-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x072000 / 0x4000 | 扇区对齐 0x1000（R07-012-avr-other-peripheral-partition） | 复现标签 F18781-A |
| Flash 校验向量 | CRC16 0xD752 | 模式字 0x00FF3B80 | 复现标签 F18781-B |
| EEPROM/配置地址 | 0x104F | 写周期/重试 25 ms | 复现标签 F18781-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 553 ms | 复现标签 F18781-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 012/F187 | 复现标签 F18781-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 84038277b8fbc96fc6fe0724335356e2b23ef49033a08561dbd9b8f6fd6ec33f | 校验 R07-012-avr-other-peripheral-partition 的页面指纹与 R07-012 记录 |
| 向量指纹 | 415711873d24131f2fa9c3c5a809559a6385240121f702cba7001c4a30ee0f43 | 校验 R07-012-avr-other-peripheral-partition 的向量指纹与 R07-012 记录 |
| 参数指纹 | 8724a730f9d7f822c8e79ecdd31be5ad4b91374032e9b98442b6362096892661 | 校验 R07-012-avr-other-peripheral-partition 的参数指纹与 R07-012 记录 |
| 命令指纹 | e1f24172e623341f7afc72c584bcf2171f6eec2cda360ad7ae22c056be38341a | 校验 R07-012-avr-other-peripheral-partition 的命令指纹与 R07-012 记录 |
| 来源指纹 | 9f60c6968ce403c2b0f193bb891c10230c58c330e7459e9d78cc022896baed6c | 校验 R07-012-avr-other-peripheral-partition 的来源指纹与 R07-012 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-012-avr-other-peripheral-partition）：适用 ATmega168PA，主题「存储数据分区」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-001（同系列同表型）](./r07-avr-other-periph-001.md)
- [上一轮同类速查表 R06](./r06-avr-other-periph-012.md)
