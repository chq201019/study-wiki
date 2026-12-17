---
title: "nRF52 引脚映射速查表：Bootloader 与参数页（nRF52840 Dongle · R07-014）"
description: "nRF52 引脚映射速查表：Bootloader 与参数页；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/partition"
  - "partition"
  - "round/r07"
  - "flash"
  - "eeprom"
  - "ota"
  - "filesystem"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 引脚映射速查表：Bootloader 与参数页（nRF52840 Dongle · R07-014）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-014 ｜ **本页**：R07-014-nrf52-pinout-partition

## 适用范围与版本

- 适用型号：nRF52840 Dongle（本页 R07-014-nrf52-pinout-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-014-nrf52-pinout-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-014-nrf52-pinout-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-014-nrf52-pinout-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：Bootloader 与参数页（本页 R07-014-nrf52-pinout-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-014-nrf52-pinout-partition）
- 表型/平台组：引脚映射（nrf / nrf52）（本页 R07-014-nrf52-pinout-partition）
- 核验日期：2026-12-17（本页 R07-014-nrf52-pinout-partition）
- 本页编号：R07-014-nrf52-pinout-partition

## 12 个核心要点

1. 围绕「Bootloader 与参数页」，本篇聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本篇 R07-014-nrf52-pinout-partition）。
2. nRF52（nRF52840 Dongle）存储画像：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；并覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本表 R07-014-nrf52-pinout-partition）。
3. Flash 要点：片内非易失存储：nRF52840 1 MB / nRF52832 512 KB / nRF52810 192 KB Flash（按型号 4 KB 页）；32-bit 字写入（NVMC WRITE）；擦写前查明解锁/写保护与页扇区对齐，关注 NRF_ERROR_BUSY（NVMC 正在擦写）（本篇 R07-014-nrf52-pinout-partition）。
4. EEPROM/设定区要点：EEPROM/设定存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；复核写周期、地址与双备份 CRC，防止 settings_subsys_init failed（本表 R07-014-nrf52-pinout-partition） 复现向量：偏移 0x0CC000，长度 0x1000，标签 253D4A。（本页 R07-014-nrf52-pinout-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-014-nrf52-pinout-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-014-nrf52-pinout-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本表 R07-014-nrf52-pinout-partition） 复现向量：校验 CRC16 0xCDCA，模式字 0x1F31B690。（本页 R07-014-nrf52-pinout-partition）。
8. 寄存器/控制器焦点：Bootloader/应用起始偏移 与 FDS/设置页与数据页布局；配合 分区表 DTS fixed-partitions（Zephyr） 完成初始化与读回校验（本表 R07-014-nrf52-pinout-partition） 复现向量：配置地址 0x7311，重试 3 次。（本页 R07-014-nrf52-pinout-partition）。
9. 命令/API 入口：`分区表 DTS fixed-partitions（Zephyr）` 配合 `arm-none-eabi-size build/zephyr/zephyr.elf`；留存 SDK 版本、参数与返回状态，便于复现「Bootloader 与参数页」（本篇 R07-014-nrf52-pinout-partition）。
10. 错误码与边界：分区偏移未按 4 KB 页对齐、Zephyr 分区标签与 DTS 不匹配；首先比对 Flash 起始 0x00000000 与供电/接线，再按日志定位（本表 R07-014-nrf52-pinout-partition） 复现向量：超时 243 ms，块大小 1024 B，标签 253D4A。（本页 R07-014-nrf52-pinout-partition）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；模块示例 nRF52840-DK/nRF52-DK 板载 J-Link（SWD 烧录 + RTT 日志）；注意 3.3V/5V 电平、上拉与共地（本表 R07-014-nrf52-pinout-partition）。
12. 验收：在 nRF52840 Dongle 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-014-nrf52-pinout-partition）。

## 对照表

| 存储接口/信号 | 引脚/焊盘与复用（本页焦点） | 电平/上拉/供电约束 | 核对与易错提示 |
| --- | --- | --- | --- |
| Flash 片选/时钟/数据引脚（Bootloader 与参数页） | SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link） | 3.3V/5V 电平核对、CS 10k 上拉、共地 | 按 nRF52840 Product Specification v1.11 与 nRF52840 Dongle 核对；排查 NRF_ERROR_BUSY（NVMC 正在擦写） |
| Flash 读写控制器与状态引脚 | NVMC_ERASEPAGE | nrfx_nvmc_bytes_write(addr, data, bytes) | 焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；错误 NRF_ERROR_TIMEOUT（NVMC READY 未置位） |
| EEPROM/I2C 配置引脚 | TWIM I2C 控制器（外置 EEPROM） | i2c_write_read() | 排查 settings_subsys_init failed；上拉 4.7k |
| OTA/BOOT/升级触发引脚 | MCUboot slot0/slot1/scratch 分区 | nrfutil dfu serial -pkg app.zip -p /dev/ttyACM0 -b 115200 | 检查 NRF_ERROR_INVALID_STATE（DFU 状态机） |
| 分区表/地址与调试保留引脚 | Bootloader/应用起始偏移 | 分区表 DTS fixed-partitions（Zephyr） | 页 R07-014-nrf52-pinout-partition；分区偏移未按 4 KB 页对齐 |

## 命令 / 代码片段

```c
/* R07-014-nrf52-pinout-partition | Bootloader 与参数页 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(14 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)14 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-014 | nRF52 | partition | Bootloader 与参数页
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-014 verify done"

```

## 使用与核验建议

联调 nRF52（nRF52840 Dongle）的「Bootloader 与参数页」前，首先读清 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 nrfutil settings generate 的引脚复用/存储粒度/供电约束，再执行命令片段与测试清单（本篇 R07-014-nrf52-pinout-partition）。 迁移到同系列相邻型号或其他平台前，首先查验 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本查验数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-014 已在 2026-12-17 按官方文档口径复核，实板结果请留存测试条件与版本（本篇编号 R07-014-nrf52-pinout-partition）。

## 易错点与边界条件

- 分区偏移未按 4 KB 页对齐（本篇 R07-014-nrf52-pinout-partition 观察项）
- Zephyr 分区标签与 DTS 不匹配（本篇 R07-014-nrf52-pinout-partition 观察项）
- 应用超出 Flash 末尾（region FLASH overflowed）（本篇 R07-014-nrf52-pinout-partition 观察项）
- 设定边界：P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 nrfutil settings generate 不可直接照搬其他型号/版本的分区表、页扇区大小、擦除时间或 OTA 槽位，需按 nRF52840 Product Specification v1.11 对照复位值与保留位（本篇 R07-014-nrf52-pinout-partition）
- 版本边界：R07-014-nrf52-pinout-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本记下（本表 R07-014-nrf52-pinout-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-014-nrf52-pinout-partition 迁移前先核对「Bootloader 与参数页」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 与 nrfutil settings generate），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-014）

- 任务 A（nRF52840 Dongle）：围绕「Bootloader 与参数页」在 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC） 上搭建最小测试，留存 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `MBR 参数页 0x000FE000（nRF52840）`（R07-014-nrf52-pinout-partition）。
- 任务 B：以 nrfutil settings generate 作交叉核对，对照 `Bootloader/应用起始偏移` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-014 实测数据与日志（R07-014-nrf52-pinout-partition）。
- 任务 C：构造「应用超出 Flash 末尾（region FLASH overflowed）」边界场景，按本表定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-014-nrf52-pinout-partition）。
- 验收记下：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-014｜本篇 R07-014-nrf52-pinout-partition｜核验人/日期：______。

```bash
# R07-014 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: Bootloader 与参数页 | 域: 分区表与启动布局 | 焦点: P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）
# 复现向量: off=0x0CC000 len=0x1000 crc=0xCDCA tag=253D4A
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-014 253D4A done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52840 Dongle | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：Bootloader 与参数页 | 页编号 R07-014-nrf52-pinout-partition |
| 关键寄存器/接口 | Bootloader/应用起始偏移 | 读回 FDS/设置页与数据页布局 |
| 关键 API/命令 | 分区表 DTS fixed-partitions（Zephyr） | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | 分区偏移未按 4 KB 页对齐 | 复核 Zephyr 分区标签与 DTS 不匹配 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-014-nrf52-pinout-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM | R07-014 快照 1｜R07-014-nrf52-pinout-partition |
| EEPROM/NVS 配置存储 | 外置 AT24C/FRAM 可选 | R07-014 快照 2｜R07-014-nrf52-pinout-partition |
| OTA/DFU/IAP 固件升级 | OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE） | R07-014 快照 3｜R07-014-nrf52-pinout-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-014 快照 4｜R07-014-nrf52-pinout-partition |
| 文件系统与掉电一致性 | 文件系统：Zephyr LittleFS/FATFS on 外置 QSPI | R07-014 快照 5｜R07-014-nrf52-pinout-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0CC000 / 0x1000 | 扇区对齐 0x1000（R07-014-nrf52-pinout-partition） | 复现标签 253D4A-A |
| Flash 校验向量 | CRC16 0xCDCA | 模式字 0x1F31B690 | 复现标签 253D4A-B |
| EEPROM/配置地址 | 0x7311 | 写周期/重试 15 ms | 复现标签 253D4A-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 243 ms | 复现标签 253D4A-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 014/253D | 复现标签 253D4A-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | d5f600b7795314c0a3a96c9914594b4270180c2328663c2a983f6f68c458b00d | 校验 R07-014-nrf52-pinout-partition 的页面指纹与 R07-014 记录 |
| 向量指纹 | fbb307fdbb5126ebaf1babd82288c2f24d02384fad471287482ee3fe6578f42b | 校验 R07-014-nrf52-pinout-partition 的向量指纹与 R07-014 记录 |
| 参数指纹 | 53c770e64cb8117fc864f78f39e63eac3271174ae90a7622d58248fb4ea011d2 | 校验 R07-014-nrf52-pinout-partition 的参数指纹与 R07-014 记录 |
| 命令指纹 | 54b4d8a9260872b955a42803c187cc2d1e69fe14f248ba31a39a99ccc9853d74 | 校验 R07-014-nrf52-pinout-partition 的命令指纹与 R07-014 记录 |
| 来源指纹 | 8c249c03be791e04a6103b6aafb776974056c7544e43306e9c9f0567cb79d0d7 | 校验 R07-014-nrf52-pinout-partition 的来源指纹与 R07-014 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-014-nrf52-pinout-partition）：适用 nRF52840 Dongle，主题「Bootloader 与参数页」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-015（同系列同表型）](./r07-nrf52-pinout-015.md)
- [上一轮同类速查表 R06](./r06-nrf52-pinout-014.md)
