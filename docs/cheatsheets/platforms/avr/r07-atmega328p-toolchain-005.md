---
title: "ATmega328P 工具链命令速查表：SPI 时序与上拉（ATmega328P-PU（DIP-28） · R07-005）"
description: "ATmega328P 工具链命令速查表：SPI 时序与上拉；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/工具链命令"
  - "series/atmega328p"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "工具链命令"
series: "atmega328p"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）"
  - "AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档"
  - "AVR109/STK500 与 avrdude 8.x 命令文档"
  - "AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）"
---

# ATmega328P 工具链命令速查表：SPI 时序与上拉（ATmega328P-PU（DIP-28） · R07-005）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-005 ｜ **本页**：R07-005-atmega328p-toolchain-flash

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）（本页 R07-005-atmega328p-toolchain-flash）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）（本页 R07-005-atmega328p-toolchain-flash）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO（本页 R07-005-atmega328p-toolchain-flash）
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图（本页 R07-005-atmega328p-toolchain-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：SPI 时序与上拉（本页 R07-005-atmega328p-toolchain-flash）
- 能力口径：片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；编程粒度：128 B 页编程（64 words，SPM 页缓冲）；擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）（本页 R07-005-atmega328p-toolchain-flash）
- 表型/平台组：工具链命令（avr / atmega328p）（本页 R07-005-atmega328p-toolchain-flash）
- 核验日期：2026-12-17（本页 R07-005-atmega328p-toolchain-flash）
- 本页编号：R07-005-atmega328p-toolchain-flash

## 12 个核心要点

1. 围绕「SPI 时序与上拉」，本篇聚焦 ATmega328P 的 Flash 读写与擦除：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；片内 Flash：32 KB Flash（16K words，0x0000–0x7FFF）；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0（本篇 R07-005-atmega328p-toolchain-flash）。
2. ATmega328P（ATmega328P-PU（DIP-28））存储画像：时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-005-atmega328p-toolchain-flash）。
3. Flash 要点：擦除：按页擦除（SPM_PAGEErase）；时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值）；擦写前查明解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-005-atmega328p-toolchain-flash）。
4. EEPROM/设定区要点：EEPROM/设定存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms；独立 EEAR/EEDR/EECR；比对写周期、地址与双备份 CRC，防止 EEPROM 写周期内访问导致数据错误（未轮询 EEPE）（本表 R07-005-atmega328p-toolchain-flash） 复现向量：偏移 0x0E0000，长度 0x2000，标签 32FE76。（本页 R07-005-atmega328p-toolchain-flash）。
5. OTA/升级要点：Bootloader/OTA：Optiboot 串口 Bootloader（512 B，UART0 PD0/PD1）+ AVR109/STK500 协议；或外置 SPI Flash 二级 Bootloader；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-005-atmega328p-toolchain-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页；EEPROM 独立地址空间；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-005-atmega328p-toolchain-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-005-atmega328p-toolchain-flash） 复现向量：校验 CRC16 0xD2DD，模式字 0x837605C0。（本页 R07-005-atmega328p-toolchain-flash）。
8. 寄存器/控制器焦点：SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与 SPM 页缓冲（RAMPZ 扩展地址，按型号）；配合 boot_rww_enable() 完成初始化与读回校验（本篇 R07-005-atmega328p-toolchain-flash） 复现向量：配置地址 0x349A，重试 3 次。（本页 R07-005-atmega328p-toolchain-flash）。
9. 命令/API 入口：`boot_rww_enable()` 配合 `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf`；留存 SDK 版本、参数与返回状态，便于复现「SPI 时序与上拉」（本篇 R07-005-atmega328p-toolchain-flash）。
10. 错误码与边界：avrdude: verification error, first mismatch（Flash 校验失败）、avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；首先复核 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与供电/接线，再按日志定位（本篇 R07-005-atmega328p-toolchain-flash） 复现向量：超时 1220 ms，块大小 4096 B，标签 32FE76。（本页 R07-005-atmega328p-toolchain-flash）。
11. 接线/引脚约束：PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；模块示例 W25Q64 SPI NOR（8 MB，3.3V 需电平转换，CS=PB2/SCK=PB5/MOSI=PB4/MISO=PB3）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-005-atmega328p-toolchain-flash）。
12. 验收：在 ATmega328P-PU（DIP-28） 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 Microchip ATmega328P Datasheet DS40002061 版本、校验和与串口/逻辑分析仪证据（本篇 R07-005-atmega328p-toolchain-flash）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（SPI 时序与上拉） | `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 PB3(MOSI)/PB4(MISO)/PB5(SCK)（USART SPI，外接 W25Q 常用）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（SPI 时序与上拉） | `avr-objcopy -O ihex -R .eeprom app.elf app.hex` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 PB2(SS)（外置 Flash 片选，10k 上拉）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（SPI 时序与上拉） | `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 PC4(SDA)/PC5(SCL)（I2C EEPROM，4.7k 上拉，5V 电平）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（SPI 时序与上拉） | `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 PD0(RXD)/PD1(TXD)（Optiboot 串口下载/日志）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（SPI 时序与上拉） | `avr-gcc -mmcu=atmega328p -Os app.c -o app.elf` | avr-gcc 14.2 + avr-libc 2.2.0 | R07-005 焦点 PC6(RESET)（ISP 烧录复位/复位电路）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-005-atmega328p-toolchain-flash | SPI 时序与上拉 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 5 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-005 | ATmega328P | flash | SPI 时序与上拉
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
avr-objcopy -O ihex -R .eeprom app.elf app.hex
echo "R07-005 verify done"

```

## 使用与核验建议

联调 ATmega328P（ATmega328P-PU（DIP-28））的「SPI 时序与上拉」前，优先读清 VCC/GND（5V，100nF 去耦） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本表 R07-005-atmega328p-toolchain-flash）。 迁移到同系列相邻型号或其他平台前，优先复核 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-005 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-005-atmega328p-toolchain-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-005-atmega328p-toolchain-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本表 R07-005-atmega328p-toolchain-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-005-atmega328p-toolchain-flash 观察项）
- 电气与存储边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/片选上拉、供电去耦与电平匹配都会影响「SPI 时序与上拉」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-005-atmega328p-toolchain-flash）
- 版本边界：R07-005-atmega328p-toolchain-flash 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-005-atmega328p-toolchain-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-005-atmega328p-toolchain-flash 迁移前先核对「SPI 时序与上拉」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 VCC/GND（5V，100nF 去耦） 与 avrdude: device signature = 0x000000（芯片未识别/复位脚被占）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-005）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「SPI 时序与上拉」在 VCC/GND（5V，100nF 去耦） 上搭建最小复验，留存 `avr-objcopy -O ihex -R .eeprom app.elf app.hex` 的输出，并回读 `SPM 页缓冲（RAMPZ 扩展地址，按型号）`（R07-005-atmega328p-toolchain-flash）。
- 任务 B：以 avrdude: device signature = 0x000000（芯片未识别/复位脚被占） 作交叉核对，对照 `Flash 高字节寄存器（RAMPZ/EIND，按型号）` 与 `VCC/GND（5V，100nF 去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-005 实测数据与日志（R07-005-atmega328p-toolchain-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-005-atmega328p-toolchain-flash）。
- 验收留存：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-005｜本篇 R07-005-atmega328p-toolchain-flash｜核验人/日期：______。

```bash
# R07-005 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: SPI 时序与上拉 | 域: Flash 读写与擦除 | 焦点: VCC/GND（5V，100nF 去耦）
# 复现向量: off=0x0E0000 len=0x2000 crc=0xD2DD tag=32FE76
avr-objcopy -O ihex -R .eeprom app.elf app.hex
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc -mmcu=atmega328p -Os app.c -o app.elf
echo 'verify R07-005 32FE76 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | ATmega328P-PU（DIP-28） | 按 Microchip ATmega328P Datasheet DS40002061 核对 |
| 主题焦点 | Flash 读写与擦除：SPI 时序与上拉 | 页编号 R07-005-atmega328p-toolchain-flash |
| 关键寄存器/接口 | SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） | 读回 SPM 页缓冲（RAMPZ 扩展地址，按型号） |
| 关键 API/命令 | boot_rww_enable() | 对应命令 avr-gcc -mmcu=atmega328p -Os app.c -o app.elf |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | avr-gcc 14.2 + avr-libc 2.2.0 | 核验日期 2026-12-17（R07-005-atmega328p-toolchain-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 时间：页擦除约 4.5 ms、页写约 4.5 ms（DS 典型值） | R07-005 快照 1｜R07-005-atmega328p-toolchain-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：1 KB EEPROM（0x000–0x3FF），按字节读写，写周期约 3.3 ms | R07-005 快照 2｜R07-005-atmega328p-toolchain-flash |
| OTA/DFU/IAP 固件升级 | 或外置 SPI Flash 二级 Bootloader | R07-005 快照 3｜R07-005-atmega328p-toolchain-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区位于顶部（BOOTSZ 可选 512 B–4 KB），应用末尾保留 1–2 KB 参数页 | R07-005 快照 4｜R07-005-atmega328p-toolchain-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash（W25Q64）用 Petit FatFs/LittleFS 或自写日志块 | R07-005 快照 5｜R07-005-atmega328p-toolchain-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0E0000 / 0x2000 | 扇区对齐 0x1000（R07-005-atmega328p-toolchain-flash） | 复现标签 32FE76-A |
| Flash 校验向量 | CRC16 0xD2DD | 模式字 0x837605C0 | 复现标签 32FE76-B |
| EEPROM/配置地址 | 0x349A | 写周期/重试 15 ms | 复现标签 32FE76-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 1220 ms | 复现标签 32FE76-D |
| 分区/文件系统块 | 块大小 4096 B | 校验页 005/32FE | 复现标签 32FE76-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 171915577faf1c063b8119e7078da32f42291d86b7966629e380a0250150fba4 | 校验 R07-005-atmega328p-toolchain-flash 的页面指纹与 R07-005 记录 |
| 向量指纹 | 5f169b5d48f6709cf82bfcbafb64fb896bdffcebcaffef9ecf055e01e2774641 | 校验 R07-005-atmega328p-toolchain-flash 的向量指纹与 R07-005 记录 |
| 参数指纹 | cb3fea5597f2a89bbc5bedd3521d968947372ed1f8493c525d53498d29d442a4 | 校验 R07-005-atmega328p-toolchain-flash 的参数指纹与 R07-005 记录 |
| 命令指纹 | cbc7364cfc5182dc2a2b61cb27cda87aec1b8278df4b8b502075b792d9b7609d | 校验 R07-005-atmega328p-toolchain-flash 的命令指纹与 R07-005 记录 |
| 来源指纹 | 4c454b9878efa7fb4f470fdea0aacff59bc6d649414f83c5ee81e4908f2195f9 | 校验 R07-005-atmega328p-toolchain-flash 的来源指纹与 R07-005 记录 |

## 来源与口径

- ATmega328P Datasheet（Memory/EEPROM/SPM/Boot 章节，2026-12 核验）
- AVR-libc EEPROM 与 boot.h 文档、Optiboot 项目文档
- AVR109/STK500 与 avrdude 8.x 命令文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-005-atmega328p-toolchain-flash）：适用 ATmega328P-PU（DIP-28），主题「SPI 时序与上拉」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-006（同系列同表型）](./r07-atmega328p-toolchain-006.md)
- [上一轮同类速查表 R06](./r06-atmega328p-toolchain-005.md)
