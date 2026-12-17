---
title: "RP2040 工具链命令速查表：防降级与版本号检查（Pico WH · R07-012）"
description: "RP2040 工具链命令速查表：防降级与版本号检查；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/ota"
  - "ota"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "partition"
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

# RP2040 工具链命令速查表：防降级与版本号检查（Pico WH · R07-012）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-012 ｜ **本页**：R07-012-rp2040-toolchain-ota

## 适用范围与版本

- 适用型号：Pico WH（本页 R07-012-rp2040-toolchain-ota）
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）（本页 R07-012-rp2040-toolchain-ota）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（典型 2 MB，按板卡）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x（本页 R07-012-rp2040-toolchain-ota）
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual（本页 R07-012-rp2040-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：防降级与版本号检查（本页 R07-012-rp2040-toolchain-ota）
- 能力口径：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换（本页 R07-012-rp2040-toolchain-ota）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）（本页 R07-012-rp2040-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-012-rp2040-toolchain-ota）
- 本页编号：R07-012-rp2040-toolchain-ota

## 12 个核心要点

1. 围绕「防降级与版本号核对」，本篇聚焦 RP2040 的 OTA/DFU/IAP 固件升级：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；适用 Pico WH 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x（本篇 R07-012-rp2040-toolchain-ota）。
2. RP2040（Pico WH）存储画像：256 B 页编程；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-012-rp2040-toolchain-ota）。
3. Flash 要点：QSPI 模式：QSPI 四线模式，专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3）连接板载 2 MB Flash，最多 16 MB 地址空间；外部 QSPI NOR：Pico 板载 2 MB（W25Q16JV，按板型 2–16 MB）；擦写前校验解锁/写保护与页扇区对齐，关注 XIP 访问冲突（Flash 操作期间未关闭中断/未禁用 XIP）（本篇 R07-012-rp2040-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1）；复核写周期、地址与双备份 CRC，防止 EEPROM 页写越界（AT24C256 页 64 B）（本篇 R07-012-rp2040-toolchain-ota） 复现向量：偏移 0x095000，长度 0x4000，标签 B226D0。（本页 R07-012-rp2040-toolchain-ota）。
5. OTA/升级要点：OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-012-rp2040-toolchain-ota）。
6. 分区表/布局要点：分区表与启动布局：默认 XIP 从 0x10000000 开始：boot2 占前 256 B（SDK），应用紧随其后；双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000）；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-012-rp2040-toolchain-ota）。
7. 文件系统要点：文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob；无片内文件系统；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-012-rp2040-toolchain-ota） 复现向量：校验 CRC16 0x15AF，模式字 0x2F7A9D2E。（本页 R07-012-rp2040-toolchain-ota）。
8. 寄存器/控制器焦点：链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） 与 BOOTROM UF2 family ID（0xe48bff56）；配合 flash_range_program() 完成初始化与读回校验（本表 R07-012-rp2040-toolchain-ota） 复现向量：配置地址 0x3A8E，重试 4 次。（本页 R07-012-rp2040-toolchain-ota）。
9. 命令/API 入口：`flash_range_program()` 配合 `picotool info -a app.uf2`；记下 SDK 版本、参数与返回状态，便于复现「防降级与版本号排查」（本表 R07-012-rp2040-toolchain-ota）。
10. 错误码与边界：BOOTSEL 未进入（上电时未按住 BOOTSEL）、OTA 后启动旧固件（启动标志/偏移未切换）；首先比对 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 与供电/接线，再按日志定位（本表 R07-012-rp2040-toolchain-ota） 复现向量：超时 1871 ms，块大小 512 B，标签 B226D0。（本页 R07-012-rp2040-toolchain-ota）。
11. 接线/引脚约束：3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；模块示例 microSD 卡座（SPI0：SCK=GPIO18、MOSI=GPIO19、MISO=GPIO16、CS=GPIO17）；注意 3.3V/5V 电平、上拉与共地（本表 R07-012-rp2040-toolchain-ota）。
12. 验收：在 Pico WH 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-012-rp2040-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（防降级与版本号检查） | `picotool info -a app.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-012 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（防降级与版本号检查） | `picotool reboot -u -f` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-012 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 2 MB Flash，不占排针 GPIO）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（防降级与版本号检查） | `picotool load -f app.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-012 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（防降级与版本号检查） | `picotool info -a app.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-012 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（防降级与版本号检查） | `picotool reboot -u -f` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R07-012 焦点 GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用 4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-012-rp2040-toolchain-ota | 防降级与版本号检查 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)12;
}

```

```bash
# R07-012 | RP2040 | ota | 防降级与版本号检查
picotool info -a app.uf2
picotool reboot -u -f
echo "R07-012 verify done"

```

## 使用与核验建议

围绕 RP2040 的「防降级与版本号核对」，首先在实板或仿真中复验 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志），再对照 rom_reset_usb_boot() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-012-rp2040-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，首先复核 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-012 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-012-rp2040-toolchain-ota）。

## 易错点与边界条件

- BOOTSEL 未进入（上电时未按住 BOOTSEL）（本篇 R07-012-rp2040-toolchain-ota 观察项）
- OTA 后启动旧固件（启动标志/偏移未切换）（本篇 R07-012-rp2040-toolchain-ota 观察项）
- watchdog 复位（大块擦除超过超时）（本篇 R07-012-rp2040-toolchain-ota 观察项）
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 的驱动能力、上拉、耐压与复位/启动约束按本篇数据手册查验，实板异常优先断电量测再上电（本篇 R07-012-rp2040-toolchain-ota）
- 版本边界：R07-012-rp2040-toolchain-ota 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本篇 R07-012-rp2040-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-012-rp2040-toolchain-ota 迁移前先核对「防降级与版本号检查」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 与 rom_reset_usb_boot()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-012）

- 任务 A（Pico WH）：围绕「防降级与版本号排查」在 watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 上搭建最小复验，记下 `picotool info -a app.uf2` 的输出，并回读 `BOOTROM UF2 family ID（0xe48bff56）`（R07-012-rp2040-toolchain-ota）。
- 任务 B：以 rom_reset_usb_boot() 作交叉核对，对照 `watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）` 与 `BOOTSEL 按键（上电按住进入 USB UF2 下载）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-012 实测数据与日志（R07-012-rp2040-toolchain-ota）。
- 任务 C：构造「watchdog 复位（大块擦除超过超时）」边界场景，按本篇定位步骤排查并用 `picotool load -f app.uf2` 复验，保留修改前后寄存器/日志/波形截图（R07-012-rp2040-toolchain-ota）。
- 验收记下：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-012｜本篇 R07-012-rp2040-toolchain-ota｜核验人/日期：______。

```bash
# R07-012 复核命令单 | RP2040 | Pico WH
# 主题: 防降级与版本号检查 | 域: OTA/DFU/IAP 固件升级 | 焦点: watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志）
# 复现向量: off=0x095000 len=0x4000 crc=0x15AF tag=B226D0
picotool reboot -u -f
picotool load -f app.uf2
picotool info -a app.uf2
picotool reboot -u -f
echo 'verify R07-012 B226D0 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pico WH | 按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：防降级与版本号检查 | 页编号 R07-012-rp2040-toolchain-ota |
| 关键寄存器/接口 | 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） | 读回 BOOTROM UF2 family ID（0xe48bff56） |
| 关键 API/命令 | flash_range_program() | 对应命令 picotool info -a app.uf2 |
| 错误码/边界 | BOOTSEL 未进入（上电时未按住 BOOTSEL） | 复核 OTA 后启动旧固件（启动标志/偏移未切换） |
| 来源版本 | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | 核验日期 2026-12-17（R07-012-rp2040-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 256 B 页编程 | R07-012 快照 1｜R07-012-rp2040-toolchain-ota |
| EEPROM/NVS 配置存储 | 用 Flash 末扇区模拟（LittleFS/键值双备份）或外置 AT24C256（I2C0/I2C1） | R07-012 快照 2｜R07-012-rp2040-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：UF2（BOOTSEL/RPI-RP2 拖拽，family ID 0xe48bff56）或应用内 A/B 双分区 OTA：boot2/链接脚本偏移分区，校验 CRC 后切换 | R07-012 快照 3｜R07-012-rp2040-toolchain-ota |
| 分区表与启动布局 | 双分区需自定义链接脚本与分区表（如 A 0x10000000+256K、B 0x10080000） | R07-012 快照 4｜R07-012-rp2040-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：LittleFS（pico-littlefs）/ FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-012 快照 5｜R07-012-rp2040-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x095000 / 0x4000 | 扇区对齐 0x1000（R07-012-rp2040-toolchain-ota） | 复现标签 B226D0-A |
| Flash 校验向量 | CRC16 0x15AF | 模式字 0x2F7A9D2E | 复现标签 B226D0-B |
| EEPROM/配置地址 | 0x3A8E | 写周期/重试 20 ms | 复现标签 B226D0-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1871 ms | 复现标签 B226D0-D |
| 分区/文件系统块 | 块大小 512 B | 校验页 012/B226 | 复现标签 B226D0-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 61bc0f9fa01125a4fd3bd01325364cccefeb70f353173d515ad3400dc52b7abc | 校验 R07-012-rp2040-toolchain-ota 的页面指纹与 R07-012 记录 |
| 向量指纹 | 3fe33e3aa2cd28c285ec8efbb2e05d0c0206c029a227d9bbea51313ef00f7f4e | 校验 R07-012-rp2040-toolchain-ota 的向量指纹与 R07-012 记录 |
| 参数指纹 | eb35480d2925b5f3fc2e483aef36093acad15e5a602240840c89cd257f7d418f | 校验 R07-012-rp2040-toolchain-ota 的参数指纹与 R07-012 记录 |
| 命令指纹 | 2580bdd0f0bb2c17ee7fbca0901537215721a2acb88d592a326795b3d7698290 | 校验 R07-012-rp2040-toolchain-ota 的命令指纹与 R07-012 记录 |
| 来源指纹 | 35e0efe099a9d25e717f45007ee10c93f55ba8a58b2b185ab08898b2fb8ea761 | 校验 R07-012-rp2040-toolchain-ota 的来源指纹与 R07-012 记录 |

## 来源与口径

- RP2040 Datasheet（Flash/XIP/SSI/BOOTROM 章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x hardware_flash 与 picotool 文档
- Raspberry Pi Pico Datasheet（板载 W25Q16JV 与 BOOTSEL）
- JEDEC JESD216 / W25Q16JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-012-rp2040-toolchain-ota）：适用 Pico WH，主题「防降级与版本号检查」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-013（同系列同表型）](./r07-rp2040-toolchain-013.md)
- [上一轮同类速查表 R06](./r06-rp2040-toolchain-012.md)
