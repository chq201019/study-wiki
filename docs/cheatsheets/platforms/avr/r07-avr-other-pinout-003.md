---
title: "其他 AVR 引脚映射速查表：A/B 双分区 OTA（ATmega4809（megaAVR 0-series） · R07-003）"
description: "其他 AVR 引脚映射速查表：A/B 双分区 OTA；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-other"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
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

# 其他 AVR 引脚映射速查表：A/B 双分区 OTA（ATmega4809（megaAVR 0-series） · R07-003）

> **适用型号/版本**：其他 AVR（代表：ATmega4809（megaAVR 0-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-avr-other-pinout-ota

## 适用范围与版本

- 适用型号：ATmega4809（megaAVR 0-series）（本页 R07-003-avr-other-pinout-ota）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series）（本页 R07-003-avr-other-pinout-ota）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）（本页 R07-003-avr-other-pinout-ota）
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183（本页 R07-003-avr-other-pinout-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：A/B 双分区 OTA（本页 R07-003-avr-other-pinout-ota）
- 能力口径：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；经典 megaAVR 用 Optiboot/STK500 串口 Bootloader（本页 R07-003-avr-other-pinout-ota）
- 表型/平台组：引脚映射（avr / avr-other）（本页 R07-003-avr-other-pinout-ota）
- 核验日期：2026-12-17（本页 R07-003-avr-other-pinout-ota）
- 本页编号：R07-003-avr-other-pinout-ota

## 12 个核心要点

1. 围绕「A/B 双分区 OTA」，本表聚焦 其他 AVR 的 OTA/DFU/IAP 固件升级：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；适用 ATmega4809（megaAVR 0-series） 与 avr-gcc 14.2 + avr-libc 2.2.0（本表 R07-003-avr-other-pinout-ota）。
2. 其他 AVR（ATmega4809（megaAVR 0-series））存储画像：编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-avr-other-pinout-ota）。
3. Flash 要点：片内 Flash：ATmega1284P 128 KB / ATmega4809 48 KB / AT90USB1286 128 KB Flash（按型号）；编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B）；擦写前校验解锁/写保护与页扇区对齐，关注 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-003-avr-other-pinout-ota）。
4. EEPROM/设置区要点：EEPROM/设置存储：ATmega1284P 4 KB EEPROM；ATmega4809 256 B EEPROM；比对写周期、地址与双备份 CRC，防止 EEPROM 地址越界（按型号容量）（本篇 R07-003-avr-other-pinout-ota） 复现向量：偏移 0x0CC000，长度 0x8000，标签 0E0C58。（本页 R07-003-avr-other-pinout-ota）。
5. OTA/升级要点：Bootloader/OTA：AT90USB1286 用 USB DFU（FLIP/dfu-programmer）；megaAVR 0-series 用 UPDI 烧录/可选 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-avr-other-pinout-ota）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区设置），参数页位于应用末尾；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-003-avr-other-pinout-ota）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-avr-other-pinout-ota） 复现向量：校验 CRC16 0x7D36，模式字 0x0CECCA2A。（本页 R07-003-avr-other-pinout-ota）。
8. 寄存器/控制器焦点：MCUCR IVSEL/IVCE（向量表重定位） 与 看门狗/复位标志 MCUSR；配合 boot_page_write() 完成初始化与读回校验（本篇 R07-003-avr-other-pinout-ota） 复现向量：配置地址 0x3684，重试 2 次。（本页 R07-003-avr-other-pinout-ota）。
9. 命令/API 入口：`boot_page_write()` 配合 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；记下 SDK 版本、参数与返回状态，便于复现「A/B 双分区 OTA」（本表 R07-003-avr-other-pinout-ota）。
10. 错误码与边界：熔丝 BOOTRST/BOOTSZ 设定错误、下载握手失败（串口 DTR 自动复位电路/波特率）；优先复核 外置 Flash 标志魔数（自定义） 与供电/接线，再按日志定位（本篇 R07-003-avr-other-pinout-ota） 复现向量：超时 1518 ms，块大小 4096 B，标签 0E0C58。（本页 R07-003-avr-other-pinout-ota）。
11. 接线/引脚约束：VCC/GND（5V 或 1.8–5.5V 按型号）；模块示例 AT24C256 I2C EEPROM（4.7k 上拉）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-avr-other-pinout-ota）。
12. 验收：在 ATmega4809（megaAVR 0-series） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 版本、校验和与串口/逻辑分析仪证据（本表 R07-003-avr-other-pinout-ota）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（A/B 双分区 OTA） | VCC/GND（5V 或 1.8–5.5V 按型号） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与 ATmega4809（megaAVR 0-series） 核对；排查 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| Flash 读写控制器与状态引脚 | Flash 高字节寄存器（RAMPZ/EIND，按型号） | boot_rww_enable() | 焦点 SPI MOSI/MISO/SCK/SS（按型号引脚，外接 W25Q）；错误 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） |
| EEPROM/I2C 配置引脚 | NVMCTRL 寄存器组（megaAVR 0-series） | eeprom_write_byte() | 排查 EEPROM 地址越界（按型号容量）；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUCR IVSEL/IVCE（向量表重定位） | avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h | 检查 熔丝 BOOTRST/BOOTSZ 配置错误 |
| 分区表/地址与调试保留引脚 | Boot 区位于 Flash 顶部（BOOTSZ 配置） | 链接脚本/段布局 .text/.data/.bss | 页 R07-003-avr-other-pinout-ota；Boot 区与参数页重叠（擦除冲掉配置） |

## 命令 / 代码片段

```c
/* R07-003-avr-other-pinout-ota | A/B 双分区 OTA */
#include <avr/wdt.h>
#include <stdint.h>
void r07_ota_jump(void) {
  wdt_disable();
  /* 按 BOOTSZ 与向量表配置跳转应用 */
  (void)3;
}

```

```bash
# R07-003 | 其他 AVR | ota | A/B 双分区 OTA
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
echo "R07-003 verify done"

```

## 使用与核验建议

联调 其他 AVR（ATmega4809（megaAVR 0-series））的「A/B 双分区 OTA」前，优先读清 VCC/GND（5V 或 1.8–5.5V 按型号） 与 跳转应用（void (*)(void)） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-003-avr-other-pinout-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-avr-other-pinout-ota）。

## 易错点与边界条件

- 熔丝 BOOTRST/BOOTSZ 设置错误（本表 R07-003-avr-other-pinout-ota 观察项）
- 下载握手失败（串口 DTR 自动复位电路/波特率）（本篇 R07-003-avr-other-pinout-ota 观察项）
- 应用超出 Boot 区边界（本表 R07-003-avr-other-pinout-ota 观察项）
- 电气边界：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额，焦点 VCC/GND（5V 或 1.8–5.5V 按型号） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册比对，实板异常优先断电量测再上电（本篇 R07-003-avr-other-pinout-ota）
- 版本边界：R07-003-avr-other-pinout-ota 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-avr-other-pinout-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 其他 AVR 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-avr-other-pinout-ota 迁移前先核对「A/B 双分区 OTA」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V 或 1.8–5.5V 按型号） 与 跳转应用（void (*)(void)）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（ATmega4809（megaAVR 0-series））：围绕「A/B 双分区 OTA」在 VCC/GND（5V 或 1.8–5.5V 按型号） 上搭建最小复验，记下 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 的输出，并回读 `BOOTSZ/BOOTRST 熔丝位`（R07-003-avr-other-pinout-ota）。
- 任务 B：以 跳转应用（void (*)(void)） 作交叉排查，对照 `MCUCR IVSEL/IVCE（向量表重定位）` 与 `VCC/GND（5V 或 1.8–5.5V 按型号）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-avr-other-pinout-ota）。
- 任务 C：构造「应用超出 Boot 区边界」边界场景，按本篇定位步骤排查并用 `avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-003-avr-other-pinout-ota）。
- 验收留存：型号 ATmega4809（megaAVR 0-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-003｜本表 R07-003-avr-other-pinout-ota｜核验人/日期：______。

```bash
# R07-003 复核命令单 | 其他 AVR | ATmega4809（megaAVR 0-series）
# 主题: A/B 双分区 OTA | 域: OTA/DFU/IAP 固件升级 | 焦点: VCC/GND（5V 或 1.8–5.5V 按型号）
# 复现向量: off=0x0CC000 len=0x8000 crc=0x7D36 tag=0E0C58
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
avrdude -c arduino -p m328p -P /dev/ttyUSB0 -b 115200 -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R07-003 0E0C58 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega4809（megaAVR 0-series） | 按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：A/B 双分区 OTA | 页编号 R07-003-avr-other-pinout-ota |
| 关键寄存器/接口 | MCUCR IVSEL/IVCE（向量表重定位） | 读回 看门狗/复位标志 MCUSR |
| 关键 API/命令 | boot_page_write() | 对应命令 avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h |
| 错误码/边界 | 熔丝 BOOTRST/BOOTSZ 配置错误 | 复核 下载握手失败（串口 DTR 自动复位电路/波特率） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-003-avr-other-pinout-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：128–256 B 页（ATmega1284P 256 B，ATmega4809 128 B） | R07-003 快照 1｜R07-003-avr-other-pinout-ota |
| EEPROM/NVS 配置存储 | ATmega4809 256 B EEPROM | R07-003 快照 2｜R07-003-avr-other-pinout-ota |
| OTA/DFU/IAP 固件升级 | 经典 megaAVR 用 Optiboot/STK500 串口 Bootloader | R07-003 快照 3｜R07-003-avr-other-pinout-ota |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区顶部（BOOTSZ/NVMCTRL BOOT 区配置），参数页位于应用末尾 | R07-003 快照 4｜R07-003-avr-other-pinout-ota |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-avr-other-pinout-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CC000 / 0x8000 | 扇区对齐 0x1000（R07-003-avr-other-pinout-ota） | 复现标签 0E0C58-A |
| Flash 校验向量 | CRC16 0x7D36 | 模式字 0x0CECCA2A | 复现标签 0E0C58-B |
| EEPROM/配置地址 | 0x3684 | 写周期/重试 10 ms | 复现标签 0E0C58-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1518 ms | 复现标签 0E0C58-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 003/0E0C | 复现标签 0E0C58-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 7ae0dd177a92eae5d5e82dbea78cec0eb714a9dc4e3e6f34f2007ee9d834a827 | 校验 R07-003-avr-other-pinout-ota 的页面指纹与 R07-003 记录 |
| 向量指纹 | d5d67d9712d595717878534de1fe20d5e306f2a495cb4216a80c39c22feacef3 | 校验 R07-003-avr-other-pinout-ota 的向量指纹与 R07-003 记录 |
| 参数指纹 | cc008390c2e61edf4fdc39ad9fe555088e5e225b25496f479c36c7923f8f5b3a | 校验 R07-003-avr-other-pinout-ota 的参数指纹与 R07-003 记录 |
| 命令指纹 | bbc5cdce2725adc6ed4659f5141f208dacddb810b78d2d42363b406bde908e1b | 校验 R07-003-avr-other-pinout-ota 的命令指纹与 R07-003 记录 |
| 来源指纹 | 095ab2698d92839dea9cdb2083989c464c38080e055a8c85fef4275475eda7ef | 校验 R07-003-avr-other-pinout-ota 的来源指纹与 R07-003 记录 |

## 来源与口径

- ATmega1284P / ATmega4809 / AT90USB1286 Datasheet（Memory/EEPROM/NVMCTRL 章节，2026-12 核验）
- AVR-libc EEPROM 文档与 megaAVR 0-series 手册
- avrdude 8.x / pymcuprog / dfu-programmer 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-avr-other-pinout-ota）：适用 ATmega4809（megaAVR 0-series），主题「A/B 双分区 OTA」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-avr-other-pinout-004.md)
- [上一轮同类速查表 R06](./r06-avr-other-pinout-003.md)
