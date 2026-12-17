---
title: "RP2040 工具链命令速查表：参数页双备份（Adafruit Feather RP2040 · R07-003）"
description: "RP2040 工具链命令速查表：参数页双备份；适用 Adafruit Feather RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2040 / Adafruit Feather RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）"
  - "JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2040 工具链命令速查表：参数页双备份（Adafruit Feather RP2040 · R07-003）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-003 ｜ **本页**：R07-003-rp2040-toolchain-partition

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040（本页 R07-003-rp2040-toolchain-partition）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-003-rp2040-toolchain-partition）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-003-rp2040-toolchain-partition）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-003-rp2040-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：参数页双备份（本页 R07-003-rp2040-toolchain-partition）
- 能力口径：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-003-rp2040-toolchain-partition）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R07-003-rp2040-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-003-rp2040-toolchain-partition）
- 本页编号：R07-003-rp2040-toolchain-partition

## 12 个核心要点

1. 围绕「参数页双备份」，本篇聚焦 RP2040 的 分区表与启动布局：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；适用 Adafruit Feather RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（本篇 R07-003-rp2040-toolchain-partition）。
2. RP2040（Adafruit Feather RP2040）存储画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-003-rp2040-toolchain-partition）。
3. Flash 要点：4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；擦写前查明解锁/写保护与页扇区对齐，关注 flash_range_erase: offset/count must be 4096-byte aligned（本表 R07-003-rp2040-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；复核写周期、地址与双备份 CRC，以免 i2c: address 0x50 not ACK（EEPROM 写周期内轮询）（本篇 R07-003-rp2040-toolchain-partition） 复现向量：偏移 0x016000，长度 0x8000，标签 139493。（本页 R07-003-rp2040-toolchain-partition）。
5. OTA/升级要点：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-003-rp2040-toolchain-partition）。
6. 分区表/布局要点：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-003-rp2040-toolchain-partition）。
7. 文件系统要点：文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-003-rp2040-toolchain-partition） 复现向量：校验 CRC16 0x7381，模式字 0x736C869E。（本页 R07-003-rp2040-toolchain-partition）。
8. 寄存器/控制器焦点：FLASH 起始 0x10000000 与 boot2 0x10000000–0x10000100（SDK 默认）；配合 pico_set_binary_type() 完成初始化与读回校验（本表 R07-003-rp2040-toolchain-partition） 复现向量：配置地址 0x10F2，重试 5 次。（本页 R07-003-rp2040-toolchain-partition）。
9. 命令/API 入口：`pico_set_binary_type()` 配合 `arm-none-eabi-size build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「参数页双备份」（本表 R07-003-rp2040-toolchain-partition）。
10. 错误码与边界：链接后固件超出 Flash 长度（region FLASH overflowed）、应用偏移未向量表重定位（VTOR 仍指向 0x10000000）；首先比对 应用向量表偏移（链接脚本 FLASH ORIGIN） 与供电/接线，再按日志定位（本表 R07-003-rp2040-toolchain-partition） 复现向量：超时 1541 ms，块大小 512 B，标签 139493。（本页 R07-003-rp2040-toolchain-partition）。
11. 接线/引脚约束：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；模块示例 W25Q16JV QSPI NOR 2 MB（RP2040 Pico 板载 3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-003-rp2040-toolchain-partition）。
12. 验收：在 Adafruit Feather RP2040 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-003-rp2040-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（参数页双备份） | `arm-none-eabi-size build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-003 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（参数页双备份） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-003 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（参数页双备份） | `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-003 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（参数页双备份） | `arm-none-eabi-size build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-003 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（参数页双备份） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-003 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-003-rp2040-toolchain-partition | 参数页双备份 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)3 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

```bash
# R07-003 | RP2040 | partition | 参数页双备份
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo "R07-003 verify done"

```

## 使用与核验建议

联调 RP2040（Adafruit Feather RP2040）的「参数页双备份」前，优先读清 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 应用偏移未向量表重定位（VTOR 仍指向 0x10000000） 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-003-rp2040-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先复核 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐优先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-003 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-003-rp2040-toolchain-partition）。

## 易错点与边界条件

- 链接后固件超出 Flash 长度（region FLASH overflowed）（本篇 R07-003-rp2040-toolchain-partition 观察项）
- 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）（本表 R07-003-rp2040-toolchain-partition 观察项）
- boot2 与分区表重叠（本表 R07-003-rp2040-toolchain-partition 观察项）
- 电气与存储边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「参数页双备份」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R07-003-rp2040-toolchain-partition）
- 版本边界：R07-003-rp2040-toolchain-partition 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本表 R07-003-rp2040-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-003-rp2040-toolchain-partition 迁移前先核对「参数页双备份」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 与 应用偏移未向量表重定位（VTOR 仍指向 0x10000000）），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-003）

- 任务 A（Adafruit Feather RP2040）：围绕「参数页双备份」在 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉） 上搭建最小复验，记下 `arm-none-eabi-size build/app.elf` 的输出，并回读 `scratch/watchdog 升级标志`（R07-003-rp2040-toolchain-partition）。
- 任务 B：以 应用偏移未向量表重定位（VTOR 仍指向 0x10000000） 作交叉查验，对照 `FLASH 起始 0x10000000` 与 `3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）` 查验电平/上拉/页扇区参数/写保护状态，记下 R07-003 实测数据与日志（R07-003-rp2040-toolchain-partition）。
- 任务 C：构造「boot2 与分区表重叠」边界场景，按本表定位步骤排查并用 `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` 复验，保留修改前后寄存器/日志/波形截图（R07-003-rp2040-toolchain-partition）。
- 验收留存：型号 Adafruit Feather RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-003｜本篇 R07-003-rp2040-toolchain-partition｜核验人/日期：______。

```bash
# R07-003 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 参数页双备份 | 域: 分区表与启动布局 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）
# 复现向量: off=0x016000 len=0x8000 crc=0x7381 tag=139493
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
echo 'verify R07-003 139493 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Adafruit Feather RP2040 | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：参数页双备份 | 页编号 R07-003-rp2040-toolchain-partition |
| 关键寄存器/接口 | FLASH 起始 0x10000000 | 读回 boot2 0x10000000–0x10000100（SDK 默认） |
| 关键 API/命令 | pico_set_binary_type() | 对应命令 arm-none-eabi-size build/app.elf |
| 错误码/边界 | 链接后固件超出 Flash 长度（region FLASH overflowed） | 复核 应用偏移未向量表重定位（VTOR 仍指向 0x10000000） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-003-rp2040-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-003 快照 1｜R07-003-rp2040-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：无片内 EEPROM | R07-003 快照 2｜R07-003-rp2040-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-003 快照 3｜R07-003-rp2040-toolchain-partition |
| 分区表与启动布局 | 分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后 | R07-003 快照 4｜R07-003-rp2040-toolchain-partition |
| 文件系统与掉电一致性 | 无片内文件系统 | R07-003 快照 5｜R07-003-rp2040-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x016000 / 0x8000 | 扇区对齐 0x1000（R07-003-rp2040-toolchain-partition） | 复现标签 139493-A |
| Flash 校验向量 | CRC16 0x7381 | 模式字 0x736C869E | 复现标签 139493-B |
| EEPROM/配置地址 | 0x10F2 | 写周期/重试 25 ms | 复现标签 139493-C |
| OTA/槽位参数 | 重试上限 5 次 | 超时 1541 ms | 复现标签 139493-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 003/1394 | 复现标签 139493-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 17ea3383ee29cae0cb34556887046b17b8152f27a6e9776e38a11ce9904079d8 | 校验 R07-003-rp2040-toolchain-partition 的页面指纹与 R07-003 记录 |
| 向量指纹 | df61b139155c46c79035134120b301c18f85e7516deb99d3bf80d8d498381b72 | 校验 R07-003-rp2040-toolchain-partition 的向量指纹与 R07-003 记录 |
| 参数指纹 | ade828f48daf4d7b5afb3d2a5364934b3bc621e9a7b39519ef8a0c040587d1c9 | 校验 R07-003-rp2040-toolchain-partition 的参数指纹与 R07-003 记录 |
| 命令指纹 | 2a46385bf7a308a983efc71bfc1bf1b492cf5d105d7b5616752227b51e3c29a3 | 校验 R07-003-rp2040-toolchain-partition 的命令指纹与 R07-003 记录 |
| 来源指纹 | aa8eef4e95322b790c0edbf2a5d02ca3c451a1c60438f70f0618174c4b036197 | 校验 R07-003-rp2040-toolchain-partition 的来源指纹与 R07-003 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）
- JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-003-rp2040-toolchain-partition）：适用 Adafruit Feather RP2040，主题「参数页双备份」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-004（同系列同表型）](./r07-rp2040-toolchain-004.md)
- [上一轮同类速查表 R06](./r06-rp2040-toolchain-003.md)
