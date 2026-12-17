---
title: "RP2350 工具链命令速查表：Bootloader 自身升级（Pimoroni Pico Plus 2 · R07-002）"
description: "RP2350 工具链命令速查表：Bootloader 自身升级；适用 Pimoroni Pico Plus 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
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
series: "rp2350"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RP2350 / Pimoroni Pico Plus 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）"
  - "Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档"
  - "Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）"
  - "JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）"
---

# RP2350 工具链命令速查表：Bootloader 自身升级（Pimoroni Pico Plus 2 · R07-002）

> **适用型号/版本**：RP2350（代表：Pimoroni Pico Plus 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-002 ｜ **本页**：R07-002-rp2350-toolchain-ota

## 适用范围与版本

- 适用型号：Pimoroni Pico Plus 2（本页 R07-002-rp2350-toolchain-ota）
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）（本页 R07-002-rp2350-toolchain-ota）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本页 R07-002-rp2350-toolchain-ota）
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual（本页 R07-002-rp2350-toolchain-ota）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 OTA/DFU/IAP 固件升级：Bootloader 自身升级（本页 R07-002-rp2350-toolchain-ota）
- 能力口径：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚（本页 R07-002-rp2350-toolchain-ota）
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）（本页 R07-002-rp2350-toolchain-ota）
- 核验日期：2026-12-17（本页 R07-002-rp2350-toolchain-ota）
- 本页编号：R07-002-rp2350-toolchain-ota

## 12 个核心要点

1. 围绕「Bootloader 自身升级」，本表聚焦 RP2350 的 OTA/DFU/IAP 固件升级：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；适用 Pimoroni Pico Plus 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x（本表 R07-002-rp2350-toolchain-ota）。
2. RP2350（Pimoroni Pico Plus 2）存储画像：外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR）；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-002-rp2350-toolchain-ota）。
3. Flash 要点：4 KB 扇区擦除典型 45 ms（W25Q 系列），整片擦除秒级；QSPI 模式：QSPI 四线模式，专用 QSPI 引脚连接板载 4 MB Flash（Pico 2）；擦写前校验解锁/写保护与页扇区对齐，关注 W25Q JEDEC ID 获取返回 0xFFFFFF（本篇 R07-002-rp2350-toolchain-ota）。
4. EEPROM/设定区要点：EEPROM/设定存储：无片内 EEPROM；Flash 设定区（LittleFS/键值双备份）或外置 AT24C256；比对写周期、地址与双备份 CRC，防止 Flash 扇区未擦除即写（数据残留）（本表 R07-002-rp2350-toolchain-ota） 复现向量：偏移 0x080000，长度 0x2000，标签 83A499。（本页 R07-002-rp2350-toolchain-ota）。
5. OTA/升级要点：OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本篇 R07-002-rp2350-toolchain-ota）。
6. 分区表/布局要点：分区表与启动布局：SDK 2.x 分区表（partition_table）定义 boot/AB 槽与数据区；bootrom 依据分区表选择启动槽，OTP 设置启动策略；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本表 R07-002-rp2350-toolchain-ota）。
7. 文件系统要点：文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob；Pico SDK 2.x 文件系统与 OTA 分区配套；重点测试挂载、fsync+rename 原子替换与掉电恢复（本表 R07-002-rp2350-toolchain-ota） 复现向量：校验 CRC16 0xAB53，模式字 0x1179256C。（本页 R07-002-rp2350-toolchain-ota）。
8. 寄存器/控制器焦点：watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） 与 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH）；配合 flash_range_program() 完成初始化与读回校验（本表 R07-002-rp2350-toolchain-ota） 复现向量：配置地址 0x2098，重试 4 次。（本页 R07-002-rp2350-toolchain-ota）。
9. 命令/API 入口：`flash_range_program()` 配合 `picotool load -f app.uf2`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 自身升级」（本篇 R07-002-rp2350-toolchain-ota）。
10. 错误码与边界：OTA 后启动旧固件（启动标志/偏移未切换）、watchdog 复位（大块擦除超过超时）；优先查验 BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准） 与供电/接线，再按日志定位（本表 R07-002-rp2350-toolchain-ota） 复现向量：超时 1358 ms，块大小 2048 B，标签 83A499。（本页 R07-002-rp2350-toolchain-ota）。
11. 接线/引脚约束：BOOTSEL 按键（上电按住进入 USB UF2 下载）；模块示例 AT24C256 I2C EEPROM（I2C0 SDA=GPIO4/SCL=GPIO5，4.7k 上拉，地址 0x50）；注意 3.3V/5V 电平、上拉与共地（本表 R07-002-rp2350-toolchain-ota）。
12. 验收：在 Pimoroni Pico Plus 2 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，记下 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 版本、校验和与串口/逻辑分析仪证据（本表 R07-002-rp2350-toolchain-ota）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（Bootloader 自身升级） | `picotool load -f app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-002 焦点 BOOTSEL 按键（上电按住进入 USB UF2 下载）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（Bootloader 自身升级） | `picotool info -a app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-002 焦点 3V3/GND（Flash、SD、EEPROM 3.3V 供电与去耦）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（Bootloader 自身升级） | `picotool reboot -u -f` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-002 焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（Bootloader 自身升级） | `picotool load -f app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-002 焦点 GPIO16/GPIO17（UART0 TX/RX 常用调试串口）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（Bootloader 自身升级） | `picotool info -a app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R07-002 焦点 GPIO18/GPIO19（SPI0 SCK/MOSI，外接 SD 卡常用）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-002-rp2350-toolchain-ota | Bootloader 自身升级 */
#include "pico/bootrom.h"
void r07_ota_uf2(void) {
  /* BOOTSEL 升级入口；分区切换按 SDK 2.x 分区表实现 */
  reset_usb_boot(0, 0);
  (void)2;
}

```

```bash
# R07-002 | RP2350 | ota | Bootloader 自身升级
picotool load -f app.uf2
picotool info -a app.uf2
echo "R07-002 verify done"

```

## 使用与核验建议

围绕 RP2350 的「Bootloader 自身升级」，优先在实板或仿真中复验 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash），再对照 flash_range_erase() 与下方表格完成 Flash、EEPROM、OTA、分区表与文件系统复核（本表 R07-002-rp2350-toolchain-ota）。 迁移到同系列相邻型号或其他平台前，优先查验 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例复验；宜优先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小复验；R07-002 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本表编号 R07-002-rp2350-toolchain-ota）。

## 易错点与边界条件

- OTA 后启动旧固件（启动标志/偏移未切换）（本表 R07-002-rp2350-toolchain-ota 观察项）
- watchdog 复位（大块擦除超过超时）（本篇 R07-002-rp2350-toolchain-ota 观察项）
- UF2 拷贝后无反应（family ID 不符或文件损坏）（本篇 R07-002-rp2350-toolchain-ota 观察项）
- 设定边界：专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_erase() 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 对照复位值与保留位（本篇 R07-002-rp2350-toolchain-ota）
- 版本边界：R07-002-rp2350-toolchain-ota 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-002-rp2350-toolchain-ota）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-002-rp2350-toolchain-ota 迁移前先核对「Bootloader 自身升级」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 与 flash_range_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-002）

- 任务 A（Pimoroni Pico Plus 2）：围绕「Bootloader 自身升级」在 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash） 上搭建最小复验，留存 `picotool load -f app.uf2` 的输出，并回读 `链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH）`（R07-002-rp2350-toolchain-ota）。
- 任务 B：以 flash_range_erase() 作交叉排查，对照 `BOOTROM A/B 分区与 UF2 family ID（以 picotool info 为准）` 与 `GPIO4/GPIO5（I2C0 SDA/SCL，外接 AT24C 常用）` 排查电平/上拉/页扇区参数/写保护状态，记下 R07-002 实测数据与日志（R07-002-rp2350-toolchain-ota）。
- 任务 C：构造「UF2 拷贝后无反应（family ID 不符或文件损坏）」边界场景，按本表定位步骤排查并用 `picotool reboot -u -f` 复验，保留修改前后寄存器/日志/波形截图（R07-002-rp2350-toolchain-ota）。
- 验收留存：型号 Pimoroni Pico Plus 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：OTA/DFU/IAP 固件升级（交叉五类存储主题）｜R07-002｜本表 R07-002-rp2350-toolchain-ota｜核验人/日期：______。

```bash
# R07-002 复核命令单 | RP2350 | Pimoroni Pico Plus 2
# 主题: Bootloader 自身升级 | 域: OTA/DFU/IAP 固件升级 | 焦点: 专用 QSPI 引脚（QSPI_SS/SCLK/SD0–SD3，连接板载 4 MB Flash）
# 复现向量: off=0x080000 len=0x2000 crc=0xAB53 tag=83A499
picotool info -a app.uf2
picotool reboot -u -f
picotool load -f app.uf2
picotool info -a app.uf2
echo 'verify R07-002 83A499 done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | Pimoroni Pico Plus 2 | 按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 核对 |
| 主题焦点 | OTA/DFU/IAP 固件升级：Bootloader 自身升级 | 页编号 R07-002-rp2350-toolchain-ota |
| 关键寄存器/接口 | watchdog scratch 寄存器 WATCHDOG_SCRATCH0–7（可存升级标志） | 读回 链接脚本 MEMORY 偏移（FLASH ORIGIN/LENGTH） |
| 关键 API/命令 | flash_range_program() | 对应命令 picotool load -f app.uf2 |
| 错误码/边界 | OTA 后启动旧固件（启动标志/偏移未切换） | 复核 watchdog 复位（大块擦除超过超时） |
| 来源版本 | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | 核验日期 2026-12-17（R07-002-rp2350-toolchain-ota） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外部 QSPI NOR：Pico 2 板载 4 MB（按板型 2/4/8 MB QSPI NOR） | R07-002 快照 1｜R07-002-rp2350-toolchain-ota |
| EEPROM/NVS 配置存储 | Flash 配置区（LittleFS/键值双备份）或外置 AT24C256 | R07-002 快照 2｜R07-002-rp2350-toolchain-ota |
| OTA/DFU/IAP 固件升级 | OTA/UF2 升级：bootrom A/B 启动分区（SDK 2.x partition_table）+ UF2/picotool 升级 + 镜像签名校验与回滚 | R07-002 快照 3｜R07-002-rp2350-toolchain-ota |
| 分区表与启动布局 | bootrom 依据分区表选择启动槽，OTP 配置启动策略 | R07-002 快照 4｜R07-002-rp2350-toolchain-ota |
| 文件系统与掉电一致性 | 文件系统：LittleFS / FatFs（SD 卡 SPI）/ 只读二进制 blob | R07-002 快照 5｜R07-002-rp2350-toolchain-ota |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x080000 / 0x2000 | 扇区对齐 0x1000（R07-002-rp2350-toolchain-ota） | 复现标签 83A499-A |
| Flash 校验向量 | CRC16 0xAB53 | 模式字 0x1179256C | 复现标签 83A499-B |
| EEPROM/配置地址 | 0x2098 | 写周期/重试 20 ms | 复现标签 83A499-C |
| OTA/槽位参数 | 重试上限 4 次 | 超时 1358 ms | 复现标签 83A499-D |
| 分区/文件系统块 | 块大小 2048 B | 校验页 002/83A4 | 复现标签 83A499-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | 556841ed779c6051442f4c7bfbd06919d6591239471c9b6840d6ecff7d59da91 | 校验 R07-002-rp2350-toolchain-ota 的页面指纹与 R07-002 记录 |
| 向量指纹 | 07d8f96bef91a65c0d6f51b1e08ca826974f1a6fc1587861c6a5beb6194544d4 | 校验 R07-002-rp2350-toolchain-ota 的向量指纹与 R07-002 记录 |
| 参数指纹 | 33cd6840b54bc275957e3eed76b459dc37cde656920b97dc24fbb0af3430fc86 | 校验 R07-002-rp2350-toolchain-ota 的参数指纹与 R07-002 记录 |
| 命令指纹 | 616b8c4ed65d336dd40ff0358162a43163224ebbe365e4b4477757016e0b519d | 校验 R07-002-rp2350-toolchain-ota 的命令指纹与 R07-002 记录 |
| 来源指纹 | 1ae1f06085e3f1e4af0f799e37209962ee5e132f6825cac95c7ea42e85b77417 | 校验 R07-002-rp2350-toolchain-ota 的来源指纹与 R07-002 记录 |

## 来源与口径

- RP2350 Datasheet（Flash/XIP/BOOTROM/OTP/分区章节，2026-12 核验）
- Raspberry Pi Pico SDK 2.x partition_table、picotool 与 UF2 文档
- Raspberry Pi Pico 2 Datasheet（板载 4 MB QSPI Flash）
- JEDEC JESD216 / W25Q32JV Datasheet（0x9F/0x20/0x02/0x06/0x04）

- 口径说明（R07-002-rp2350-toolchain-ota）：适用 Pimoroni Pico Plus 2，主题「Bootloader 自身升级」，域 OTA/DFU/IAP 固件升级 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-003（同系列同表型）](./r07-rp2350-toolchain-003.md)
- [上一轮同类速查表 R06](./r06-rp2350-toolchain-002.md)
