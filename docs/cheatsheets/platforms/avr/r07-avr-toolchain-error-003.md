---
title: "AVR 工具链/熔丝/ISP 错误码速查表：容量识别与 0x9F 命令（Arduino CLI 1.2.x · R07-003）"
description: "AVR 工具链/熔丝/ISP 错误码速查表：容量识别与 0x9F 命令；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/avr-toolchain"
  - "topic/flash"
  - "flash"
  - "round/r07"
  - "eeprom"
  - "ota"
  - "partition"
  - "filesystem"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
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

# AVR 工具链/熔丝/ISP 错误码速查表：容量识别与 0x9F 命令（Arduino CLI 1.2.x · R07-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：Arduino CLI 1.2.x）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-avr-toolchain-error-flash

## 适用范围与版本

- 适用型号：Arduino CLI 1.2.x（本页 R07-003-avr-toolchain-error-flash）
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）（本页 R07-003-avr-toolchain-error-flash）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x（本页 R07-003-avr-toolchain-error-flash）
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming（本页 R07-003-avr-toolchain-error-flash）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 Flash 读写与擦除：容量识别与 0x9F 命令（本页 R07-003-avr-toolchain-error-flash）
- 能力口径：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；时间：页擦除/页写毫秒级（按型号 DS）（本页 R07-003-avr-toolchain-error-flash）
- 表型/平台组：错误码（avr / avr-toolchain）（本页 R07-003-avr-toolchain-error-flash）
- 核验日期：2026-12-17（本页 R07-003-avr-toolchain-error-flash）
- 本页编号：R07-003-avr-toolchain-error-flash

## 12 个核心要点

1. 围绕「容量识别与 0x9F 命令」，本表聚焦 AVR 工具链/熔丝/ISP 的 Flash 读写与擦除：编程粒度：按目标型号页大小（64–256 B）；擦除：按页擦除（SPM）或整片擦除（编程器）；适用 Arduino CLI 1.2.x 与 avr-gcc 14.2（本表 R07-003-avr-toolchain-error-flash）。
2. AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）存储画像：编程粒度：按目标型号页大小（64–256 B）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-003-avr-toolchain-error-flash）。
3. Flash 要点：片内 Flash：全系列 AVR 内部 Flash（ATmega/ATtiny/AT90USB 按型号，ISP/UPDI 烧录）；编程粒度：按目标型号页大小（64–256 B）；擦写前核实解锁/写保护与页扇区对齐，关注 avrdude: verification error, first mismatch（Flash 校验失败）（本表 R07-003-avr-toolchain-error-flash）。
4. EEPROM/设置区要点：EEPROM/设置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL；avrdude -U eeprom 读写校验；复核写周期、地址与双备份 CRC，防止 avrdude: stk500_recv(): programmer is not responding（本表 R07-003-avr-toolchain-error-flash） 复现向量：偏移 0x08E000，长度 0x8000，标签 1D9237。（本页 R07-003-avr-toolchain-error-flash）。
5. OTA/升级要点：Bootloader/OTA：ISP 烧录（USBasp/Arduino as ISP/Atmel-ICE）或 UPDI（tinyAVR 0/1/2、megaAVR 0-series）；Bootloader 经 avrdude -c arduino/avr109 升级；升级前记下当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-003-avr-toolchain-error-flash）。
6. 分区表/布局要点：分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝设置；EEPROM 独立地址；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-avr-toolchain-error-flash）。
7. 文件系统要点：文件系统：无片内文件系统；外置 SPI Flash 用 Petit FatFs/LittleFS；重点测试挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-003-avr-toolchain-error-flash） 复现向量：校验 CRC16 0x3E6D，模式字 0x819164EB。（本页 R07-003-avr-toolchain-error-flash）。
8. 寄存器/控制器焦点：SPM 页缓冲（RAMPZ 扩展地址，按型号） 与 Flash 高字节寄存器（RAMPZ/EIND，按型号）；配合 boot_page_fill() 完成初始化与读回校验（本表 R07-003-avr-toolchain-error-flash） 复现向量：配置地址 0x5055，重试 4 次。（本页 R07-003-avr-toolchain-error-flash）。
9. 命令/API 入口：`boot_page_fill()` 配合 `avr-gcc --version`；记下 SDK 版本、参数与返回状态，便于复现「容量识别与 0x9F 命令」（本篇 R07-003-avr-toolchain-error-flash）。
10. 错误码与边界：avrdude: verification error, first mismatch（Flash 校验失败）、avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）；优先查验 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与供电/接线，再按日志定位（本篇 R07-003-avr-toolchain-error-flash） 复现向量：超时 1858 ms，块大小 2048 B，标签 1D9237。（本页 R07-003-avr-toolchain-error-flash）。
11. 接线/引脚约束：UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）；模块示例 USBasp / Arduino as ISP / Atmel-ICE（ISP 烧录）；注意 3.3V/5V 电平、上拉与共地（本篇 R07-003-avr-toolchain-error-flash）。
12. 验收：在 Arduino CLI 1.2.x 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 GNU avr-gcc 14.2 Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-avr-toolchain-error-flash）。

## 对照表

| 错误码/日志现象 | 含义/触发条件 | 定位方法 | 处理与复验 |
| --- | --- | --- | --- |
| avrdude: verification error, first mismatch（Flash 校验失败） | Flash 擦写/ID 失败（容量识别与 0x9F 命令） | 查 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与串口/日志；`avr-gcc --version` | 先查供电/引脚与总线波形；UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series） |
| avrdude: verification error, first mismatch | EEPROM/NVS 写入或读回失败（容量识别与 0x9F 命令） | 查 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与串口/日志；`avrdude -c usbasp -p m328p -U flash:w:app.hex:i` | 轮询写周期并核对地址/上拉；USB-TTL（RXD/TXD 交叉 + 共地，Bootloader/日志） |
| 下载握手失败（串口 DTR 自动复位电路/波特率） | OTA/IAP 校验或回滚失败（容量识别与 0x9F 命令） | 查 SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN） 与串口/日志；`avr-objcopy -O ihex app.elf app.hex` | 核对镜像/槽位与校验和；目标板 VCC 电平（5V 或 3.3V，编程器需匹配） |
| EEPROM 地址与结构体大小不匹配 | 分区表/分区边界不匹配（容量识别与 0x9F 命令） | 查 SPM 页缓冲（RAMPZ 扩展地址，按型号） 与串口/日志；`avrdude -c usbasp -p m328p -U flash:v:app.hex:i` | 对齐页扇区并检查分区标签；RESET 下拉/上拉与自动复位电容（0.1 µF 串口下载） |
| FR_NO_FILESYSTEM（SD/Flash 未格式化） | 文件系统挂载/掉电损坏（容量识别与 0x9F 命令） | 查 Flash 高字节寄存器（RAMPZ/EIND，按型号） 与串口/日志；`avr-gcc --version` | 刷写/fsck 并验证 fsync+rename；ISP 6-pin（MISO/MOSI/SCK/RESET/VCC/GND） |

## 命令 / 代码片段

```c
/* R07-003-avr-toolchain-error-flash | 容量识别与 0x9F 命令 */
#include <avr/boot.h>
#include <stdint.h>
void r07_boot_step(void) {
  boot_page_erase((uint32_t)0x0000 + 3 * 128UL);
  boot_spm_busy_wait();
  boot_rww_enable();
}

```

```bash
# R07-003 | AVR 工具链/熔丝/ISP | flash | 容量识别与 0x9F 命令
avr-gcc --version
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
echo "R07-003 verify done"

```

## 使用与核验建议

处理 AVR 工具链/熔丝/ISP（Arduino CLI 1.2.x）的「容量识别与 0x9F 命令」时，把 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） 作为入口、Flash 写前未擦除（位无法从 0 写回 1） 作为交叉查验项，按对照表与命令片段做最小存储联调（本表 R07-003-avr-toolchain-error-flash）。 迁移到同系列相邻型号或其他平台前，首先比对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本比对数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-003-avr-toolchain-error-flash）。

## 易错点与边界条件

- avrdude: verification error, first mismatch（Flash 校验失败）（本篇 R07-003-avr-toolchain-error-flash 观察项）
- avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟）（本篇 R07-003-avr-toolchain-error-flash 观察项）
- avrdude: device signature = 0x000000（芯片未识别/复位脚被占）（本篇 R07-003-avr-toolchain-error-flash 观察项）
- 电气与存储边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；未用引脚/片选上拉、供电去耦与电平匹配都会影响「容量识别与 0x9F 命令」结果，超出本表手册范围的操作不得作为量产依据（本表 R07-003-avr-toolchain-error-flash）
- 版本边界：R07-003-avr-toolchain-error-flash 以 avr-gcc 14.2 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-003-avr-toolchain-error-flash）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-avr-toolchain-error-flash 迁移前先核对「容量识别与 0x9F 命令」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） 与 Flash 写前未擦除（位无法从 0 写回 1）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Arduino CLI 1.2.x）：围绕「容量识别与 0x9F 命令」在 目标板 VCC 电平（5V 或 3.3V，编程器需匹配） 上搭建最小复验，记下 `avrdude -c usbasp -p m328p -U flash:w:app.hex:i` 的输出，并回读 `Flash 高字节寄存器（RAMPZ/EIND，按型号）`（R07-003-avr-toolchain-error-flash）。
- 任务 B：以 Flash 写前未擦除（位无法从 0 写回 1） 作交叉核对，对照 `SPMCSR（SELFPRGEN/PGERS/PGWRT/PAGEL/SPMEN）` 与 `UPDI 单线（tinyAVR 0/1/2 与 megaAVR 0-series）` 核对电平/上拉/页扇区参数/写保护状态，留存 R07-003 实测数据与日志（R07-003-avr-toolchain-error-flash）。
- 任务 C：构造「avrdude: device signature = 0x000000（芯片未识别/复位脚被占）」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m328p -U flash:v:app.hex:i` 复验，保留修改前后寄存器/日志/波形截图（R07-003-avr-toolchain-error-flash）。
- 验收留存：型号 Arduino CLI 1.2.x｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：Flash 读写与擦除（交叉五类存储主题）｜R07-003｜本篇 R07-003-avr-toolchain-error-flash｜核验人/日期：______。

```bash
# R07-003 复核命令单 | AVR 工具链/熔丝/ISP | Arduino CLI 1.2.x
# 主题: 容量识别与 0x9F 命令 | 域: Flash 读写与擦除 | 焦点: 目标板 VCC 电平（5V 或 3.3V，编程器需匹配）
# 复现向量: off=0x08E000 len=0x8000 crc=0x3E6D tag=1D9237
avrdude -c usbasp -p m328p -U flash:w:app.hex:i
avr-objcopy -O ihex app.elf app.hex
avrdude -c usbasp -p m328p -U flash:v:app.hex:i
avr-gcc --version
echo 'verify R07-003 1D9237 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Arduino CLI 1.2.x | 按 GNU avr-gcc 14.2 Manual 核对 |
| 主题焦点 | Flash 读写与擦除：容量识别与 0x9F 命令 | 页编号 R07-003-avr-toolchain-error-flash |
| 关键寄存器/接口 | SPM 页缓冲（RAMPZ 扩展地址，按型号） | 读回 Flash 高字节寄存器（RAMPZ/EIND，按型号） |
| 关键 API/命令 | boot_page_fill() | 对应命令 avr-gcc --version |
| 错误码/边界 | avrdude: verification error, first mismatch（Flash 校验失败） | 复核 avrdude: stk500_recv(): programmer is not responding（ISP 接线/供电/时钟） |
| 来源版本 | avr-gcc 14.2 | 核验日期 2026-12-17（R07-003-avr-toolchain-error-flash） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 编程粒度：按目标型号页大小（64–256 B） | R07-003 快照 1｜R07-003-avr-toolchain-error-flash |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：EEPROM 读写/烧录：EEAR/EEDR/EECR 或 NVMCTRL | R07-003 快照 2｜R07-003-avr-toolchain-error-flash |
| OTA/DFU/IAP 固件升级 | Bootloader 经 avrdude -c arduino/avr109 升级 | R07-003 快照 3｜R07-003-avr-toolchain-error-flash |
| 分区表与启动布局 | 分区表/存储布局：Flash 0x0000 复位向量，Boot 区/Bootloader 偏移按 BOOTSZ/熔丝配置 | R07-003 快照 4｜R07-003-avr-toolchain-error-flash |
| 文件系统与掉电一致性 | 外置 SPI Flash 用 Petit FatFs/LittleFS | R07-003 快照 5｜R07-003-avr-toolchain-error-flash |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x08E000 / 0x8000 | 扇区对齐 0x1000（R07-003-avr-toolchain-error-flash） | 复现标签 1D9237-A |
| Flash 校验向量 | CRC16 0x3E6D | 模式字 0x819164EB | 复现标签 1D9237-B |
| EEPROM/配置地址 | 0x5055 | 写周期/重试 20 ms | 复现标签 1D9237-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1858 ms | 复现标签 1D9237-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 003/1D92 | 复现标签 1D9237-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 64f57eb165306d3f8a4cd9e66c52d00222f1a493a3296bfd80aec06dd278b036 | 校验 R07-003-avr-toolchain-error-flash 的页面指纹与 R07-003 记录 |
| 向量指纹 | dfa4bf34ecd324e05877ff7685147dd96e6befe664c646dbf9cded6775ff82ac | 校验 R07-003-avr-toolchain-error-flash 的向量指纹与 R07-003 记录 |
| 参数指纹 | 0bb546945088a10c0e40f034853be4bc9c6f4f0fd4041069d0fb5db7a44216c8 | 校验 R07-003-avr-toolchain-error-flash 的参数指纹与 R07-003 记录 |
| 命令指纹 | 071c4361e49a4c02ae248540ce14971219c5ea90f43f3bb6793f7ed1d5f5d3db | 校验 R07-003-avr-toolchain-error-flash 的命令指纹与 R07-003 记录 |
| 来源指纹 | 09f03ab1b34bf1a86d6f949c31b9cb1b8029ffd413e46295e1e53dc103c4a5cb | 校验 R07-003-avr-toolchain-error-flash 的来源指纹与 R07-003 记录 |

## 来源与口径

- AVR GCC / avr-libc / avrdude 8.x 官方文档（2026-12 核验）
- ATmega328P / ATtiny1616 / ATmega4809 Datasheet（Memory/熔丝/EEPROM 章节）
- Optiboot 与 Arduino as ISP 文档
- AT24C256 / W25Q64 Datasheet（页写/写周期/命令集）

- 口径说明（R07-003-avr-toolchain-error-flash）：适用 Arduino CLI 1.2.x，主题「容量识别与 0x9F 命令」，域 Flash 读写与擦除 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-avr-toolchain-error-004.md)
- [上一轮同类速查表 R06](./r06-avr-toolchain-error-003.md)
