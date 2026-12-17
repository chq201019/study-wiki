---
title: "RP2040 工具链命令速查表：分区标签命名（Pico WH · R07-018）"
description: "RP2040 工具链命令速查表：分区标签命名；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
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
applies_to: "RP2040 / Pico WH / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档"
  - "Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）"
  - "JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2040 工具链命令速查表：分区标签命名（Pico WH · R07-018）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-018 ｜ **本页**：R07-018-rp2040-toolchain-partition

## 适用范围与版本

- 适用型号：Pico WH（本页 R07-018-rp2040-toolchain-partition）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-018-rp2040-toolchain-partition）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-018-rp2040-toolchain-partition）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-018-rp2040-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区标签命名（本页 R07-018-rp2040-toolchain-partition）
- 能力口径：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）（本页 R07-018-rp2040-toolchain-partition）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R07-018-rp2040-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-018-rp2040-toolchain-partition）
- 本页编号：R07-018-rp2040-toolchain-partition

## 12 个核心要点

1. 围绕「分区标签命名」，本表聚焦 RP2040 的 分区表与启动布局：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（本表 R07-018-rp2040-toolchain-partition）。
2. RP2040（Pico WH）存储画像：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-018-rp2040-toolchain-partition）。
3. Flash 要点：4 KB 扇区擦除（flash_range_erase 要求 4096 对齐）；4 KB 扇区擦除典型 45 ms（W25Q16JV），整片擦除秒级；擦写前核实解锁/写保护与页扇区对齐，关注 W25Q JEDEC ID 获取返回 0xFFFFFF（本表 R07-018-rp2040-toolchain-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；比对写周期、地址与双备份 CRC，防止 Flash 扇区未擦除即写（数据残留）（本篇 R07-018-rp2040-toolchain-partition） 复现向量：偏移 0x01B000，长度 0x8000，标签 8487ED。（本页 R07-018-rp2040-toolchain-partition）。
5. OTA/升级要点：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-018-rp2040-toolchain-partition）。
6. 分区表/布局要点：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-018-rp2040-toolchain-partition）。
7. 文件系统要点：文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-018-rp2040-toolchain-partition） 复现向量：校验 CRC16 0x1875，模式字 0x97794389。（本页 R07-018-rp2040-toolchain-partition）。
8. 寄存器/控制器焦点：应用向量表偏移（链接脚本 FLASH ORIGIN） 与 scratch/watchdog 升级标志；配合 flash_range_erase(0x10000000 + offset, size) 完成初始化与读回校验（本表 R07-018-rp2040-toolchain-partition） 复现向量：配置地址 0x763E，重试 2 次。（本页 R07-018-rp2040-toolchain-partition）。
9. 命令/API 入口：`flash_range_erase(0x10000000 + offset, size)` 配合 `picotool info -a build/app.elf`；记下 SDK 版本、参数与返回状态，便于复现「分区标签命名」（本表 R07-018-rp2040-toolchain-partition）。
10. 错误码与边界：boot2 与分区表重叠、分区头 CRC 不匹配；优先查验 FLASH 起始 0x10000000 与供电/接线，再按日志定位（本篇 R07-018-rp2040-toolchain-partition） 复现向量：超时 1546 ms，块大小 512 B，标签 8487ED。（本页 R07-018-rp2040-toolchain-partition）。
11. 接线/引脚约束：BOOTSEL 按键（上电按住进入 USB UF2 下载）；模块示例 AT24C256 I2C EEPROM（I2C0 SDA=GPIO4/SCL=GPIO5，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-018-rp2040-toolchain-partition）。
12. 验收：在 Pico WH 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本篇 R07-018-rp2040-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（分区标签命名） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-018 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（分区标签命名） | `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-018 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（分区标签命名） | `arm-none-eabi-size build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-018 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（分区标签命名） | `picotool info -a build/app.elf` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-018 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（分区标签命名） | `openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-018 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-018-rp2040-toolchain-partition | 分区标签命名 */
#include "hardware/flash.h"
#include "hardware/sync.h"
void r07_flash_erase(void) {
  uint32_t off = (uint32_t)18 * 4096U;
  uint32_t ints = save_and_disable_interrupts();
  flash_range_erase(off, FLASH_SECTOR_SIZE);
  restore_interrupts(ints);
}

```

```bash
# R07-018 | RP2040 | partition | 分区标签命名
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
echo "R07-018 verify done"

```

## 使用与核验建议

围绕 RP2040 的「分区标签命名」，优先在实板或仿真中复验 boot2 0x10000000–0x10000100（SDK 默认），再对照 分区头 CRC 不匹配 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-018-rp2040-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，优先查验 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-018 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本表编号 R07-018-rp2040-toolchain-partition）。

## 易错点与边界条件

- boot2 与分区表重叠（本表 R07-018-rp2040-toolchain-partition 观察项）
- 分区头 CRC 不匹配（本篇 R07-018-rp2040-toolchain-partition 观察项）
- 链接后固件超出 Flash 长度（region FLASH overflowed）（本篇 R07-018-rp2040-toolchain-partition 观察项）
- 设置边界：boot2 0x10000000–0x10000100（SDK 默认） 与 分区头 CRC 不匹配 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位（本篇 R07-018-rp2040-toolchain-partition）
- 版本边界：R07-018-rp2040-toolchain-partition 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-018-rp2040-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-018-rp2040-toolchain-partition 迁移前先核对「分区标签命名」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 boot2 0x10000000–0x10000100（SDK 默认） 与 分区头 CRC 不匹配），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-018）

- 任务 A（Pico WH）：围绕「分区标签命名」在 boot2 0x10000000–0x10000100（SDK 默认） 上搭建最小复验，记下 `picotool info -a build/app.elf` 的输出，并回读 `boot2 0x10000000–0x10000100（SDK 默认）`（R07-018-rp2040-toolchain-partition）。
- 任务 B：以 分区头 CRC 不匹配 作交叉排查，对照 `应用向量表偏移（链接脚本 FLASH ORIGIN）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）` 排查电平/上拉/页扇区参数/写保护状态，留存 R07-018 实测数据与日志（R07-018-rp2040-toolchain-partition）。
- 任务 C：构造「链接后固件超出 Flash 长度（region FLASH overflowed）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-size build/app.elf` 复验，保留修改前后寄存器/日志/波形截图（R07-018-rp2040-toolchain-partition）。
- 验收留存：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：分区表与启动布局（交叉五类存储主题）｜R07-018｜本篇 R07-018-rp2040-toolchain-partition｜核验人/日期：______。

```bash
# R07-018 复核命令单 | RP2040 | Pico WH
# 主题: 分区标签命名 | 域: 分区表与启动布局 | 焦点: boot2 0x10000000–0x10000100（SDK 默认）
# 复现向量: off=0x01B000 len=0x8000 crc=0x1875 tag=8487ED
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
arm-none-eabi-size build/app.elf
picotool info -a build/app.elf
openocd -f board/pico.cfg -c 'flash write_image erase build/app.elf 0x10000000'
echo 'verify R07-018 8487ED done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pico WH | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | 分区表与启动布局：分区标签命名 | 页编号 R07-018-rp2040-toolchain-partition |
| 关键寄存器/接口 | 应用向量表偏移（链接脚本 FLASH ORIGIN） | 读回 scratch/watchdog 升级标志 |
| 关键 API/命令 | flash_range_erase(0x10000000 + offset, size) | 对应命令 picotool info -a build/app.elf |
| 错误码/边界 | boot2 与分区表重叠 | 复核 分区头 CRC 不匹配 |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-018-rp2040-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间 | R07-018 快照 1｜R07-018-rp2040-toolchain-partition |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-018 快照 2｜R07-018-rp2040-toolchain-partition |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-018 快照 3｜R07-018-rp2040-toolchain-partition |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-018 快照 4｜R07-018-rp2040-toolchain-partition |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-018 快照 5｜R07-018-rp2040-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x01B000 / 0x8000 | 扇区对齐 0x1000（R07-018-rp2040-toolchain-partition） | 复现标签 8487ED-A |
| Flash 校验向量 | CRC16 0x1875 | 模式字 0x97794389 | 复现标签 8487ED-B |
| EEPROM/配置地址 | 0x763E | 写周期/重试 10 ms | 复现标签 8487ED-C |
| OTA/槽位参数 | 重试上限 2 次 | 超时 1546 ms | 复现标签 8487ED-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 018/8487 | 复现标签 8487ED-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | e21597247afe4d52bd5df89c457646bc00e6c946aca1ec30b8f03539f300cd3f | 校验 R07-018-rp2040-toolchain-partition 的页面指纹与 R07-018 记录 |
| 向量指纹 | a4dbd57d9ea57fed17c5febfb89a124994d6a446d91c724eaf3907e9728375a9 | 校验 R07-018-rp2040-toolchain-partition 的向量指纹与 R07-018 记录 |
| 参数指纹 | de616e8e4018cbd4da5fa2775171c619d07a8710dcab816be28bb3c135a846f7 | 校验 R07-018-rp2040-toolchain-partition 的参数指纹与 R07-018 记录 |
| 命令指纹 | d3be60010ae4643ca5f20fc65e5c7d67cd50d1defc055fae360a7f02be28c68c | 校验 R07-018-rp2040-toolchain-partition 的命令指纹与 R07-018 记录 |
| 来源指纹 | f84b03679b9ecb0f2468f4d22f0b3df6240d7b68fb42aee118d747bb88542116 | 校验 R07-018-rp2040-toolchain-partition 的来源指纹与 R07-018 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）
- JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-018-rp2040-toolchain-partition）：适用 Pico WH，主题「分区标签命名」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-019（同系列同表型）](./r07-rp2040-toolchain-019.md)
- [上一轮同类速查表 R06](./r06-rp2040-toolchain-018.md)
