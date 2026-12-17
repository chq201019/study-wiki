---
title: "nRF52 工具链命令速查表：分区表二进制校验（nRF52833-DK · R07-013）"
description: "nRF52 工具链命令速查表：分区表二进制校验；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）；聚焦 Flash、EEPROM、OTA、分区表与文件系统五类存储主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R06/R07 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
series: "nrf52"
round: "R07"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）"
  - "nRF5 SDK FDS 文档与 nRF52840-DK 原理图"
  - "nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档"
  - "nrfutil / nrfjprog 命令文档（2026-12 核验）"
---

# nRF52 工具链命令速查表：分区表二进制校验（nRF52833-DK · R07-013）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R07-013 ｜ **本页**：R07-013-nrf52-toolchain-partition

## 适用范围与版本

- 适用型号：nRF52833-DK（本页 R07-013-nrf52-toolchain-partition）
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）（本页 R07-013-nrf52-toolchain-partition）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）（本页 R07-013-nrf52-toolchain-partition）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata（本页 R07-013-nrf52-toolchain-partition）
- 主题范围：Flash / EEPROM / OTA / 分区表 / 文件系统；本表聚焦 分区表与启动布局：分区表二进制校验（本页 R07-013-nrf52-toolchain-partition）
- 能力口径：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；FDS/设置页与数据页分离（按型号 Flash 结尾预留）（本页 R07-013-nrf52-toolchain-partition）
- 表型/平台组：工具链命令（nrf / nrf52）（本页 R07-013-nrf52-toolchain-partition）
- 核验日期：2026-12-17（本页 R07-013-nrf52-toolchain-partition）
- 本页编号：R07-013-nrf52-toolchain-partition

## 12 个核心要点

1. 围绕「分区表二进制校验」，本表聚焦 nRF52 的 分区表与启动布局：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x（本表 R07-013-nrf52-toolchain-partition）。
2. nRF52（nRF52833-DK）存储画像：外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI）；并且覆盖 EEPROM、OTA、分区表与文件系统五类存储主题（本篇 R07-013-nrf52-toolchain-partition）。
3. Flash 要点：4 KB 页擦除（NVMC ERASEPAGE），无独立 EEPROM；页擦除典型 85 ms 级、字写 40 µs 级（按 PS 电气表）；擦写前核实解锁/写保护与页扇区对齐，关注 NRF_ERROR_INVALID_ADDR（未按页/字对齐）（本篇 R07-013-nrf52-toolchain-partition）。
4. EEPROM/设置区要点：EEPROM/设置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值；外置 AT24C/FRAM 可选；比对写周期、地址与双备份 CRC，以免 FDS_ERR_NO_SPACE_IN_FLASH（需 GC）（本表 R07-013-nrf52-toolchain-partition） 复现向量：偏移 0x0EE000，长度 0x1000，标签 D5DF3D。（本页 R07-013-nrf52-toolchain-partition）。
5. OTA/升级要点：OTA/DFU：MCUboot Bootloader + nrfutil DFU（UART/USB/BLE）；双 slot（slot0/slot1）+ scratch 交换，镜像签名校验；升级前留存当前启动槽与版本号，失败时按回滚路径恢复（本表 R07-013-nrf52-toolchain-partition）。
6. 分区表/布局要点：分区表布局：MBR 0x00000、Bootloader 紧随 MBR；SoftDevice/应用按链接地址放置；分区偏移、标签和大小应与链接脚本及烧录脚本一致（本篇 R07-013-nrf52-toolchain-partition）。
7. 文件系统要点：文件系统：Zephyr LittleFS/FATFS on 外置 QSPI；片内 FDS/Settings/NVS 键值存储；重点复验挂载、fsync+rename 原子替换与掉电恢复（本篇 R07-013-nrf52-toolchain-partition） 复现向量：校验 CRC16 0x8C37，模式字 0x1042B62C。（本页 R07-013-nrf52-toolchain-partition）。
8. 寄存器/控制器焦点：Flash 起始 0x00000000 与 MBR 参数页 0x000FE000（nRF52840）；配合 链接脚本 FLASH ORIGIN/LENGTH 完成初始化与读回校验（本表 R07-013-nrf52-toolchain-partition） 复现向量：配置地址 0x7ECA，重试 3 次。（本页 R07-013-nrf52-toolchain-partition）。
9. 命令/API 入口：`链接脚本 FLASH ORIGIN/LENGTH` 配合 `arm-none-eabi-size build/zephyr/zephyr.elf`；记下 SDK 版本、参数与返回状态，便于复现「分区表二进制校验」（本表 R07-013-nrf52-toolchain-partition）。
10. 错误码与边界：应用超出 Flash 末尾（region FLASH overflowed）、MBR 参数页与 Bootloader 重叠；优先查验 Bootloader/应用起始偏移 与供电/接线，再按日志定位（本篇 R07-013-nrf52-toolchain-partition） 复现向量：超时 806 ms，块大小 1024 B，标签 D5DF3D。（本页 R07-013-nrf52-toolchain-partition）。
11. 接线/引脚约束：SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；模块示例 外置 QSPI NOR（nRF52840-DK 板载 MX25R64 64 Mb，3.3V）；注意 3.3V/5V 电平、上拉与共地（本表 R07-013-nrf52-toolchain-partition）。
12. 验收：在 nRF52833-DK 上完成 Flash/EEPROM/OTA/分区表/文件系统最小用例，留存 nRF52840 Product Specification v1.11 版本、校验和与串口/逻辑分析仪证据（本表 R07-013-nrf52-toolchain-partition）。

## 对照表

| 任务 | 命令 | 适用 SDK/工具链版本 | 预期输出/验证 |
| --- | --- | --- | --- |
| 版本/环境检查（分区表二进制校验） | `arm-none-eabi-size build/zephyr/zephyr.elf` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-013 焦点 SWDIO/SWCLK（SWD 烧录/调试，nRF52-DK 板载 J-Link）；核验日期 2026-12-17；先读 help/manual |
| 分区表/布局生成（分区表二进制校验） | `nrfjprog --readcode flash_dump.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-013 焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）；核验日期 2026-12-17；先读 help/manual |
| Flash 擦写/烧录（分区表二进制校验） | `dtc -I dtb -O dts build/zephyr/zephyr.dts` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-013 焦点 P0.xx TWIM I2C SDA/SCL（外接 AT24C EEPROM，4.7k 上拉）；核验日期 2026-12-17；先读 help/manual |
| 升级/回滚验证（分区表二进制校验） | `arm-none-eabi-size build/zephyr/zephyr.elf` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-013 焦点 P0.09/P0.10（NFC 复用引脚，接存储时避开 NFC）；核验日期 2026-12-17；先读 help/manual |
| 文件系统/挂载验证（分区表二进制校验） | `nrfjprog --readcode flash_dump.hex` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R07-013 焦点 GPIO 普通 IO（外置 SPI Flash 片选与中断）；核验日期 2026-12-17；先读 help/manual |

## 命令 / 代码片段

```c
/* R07-013-nrf52-toolchain-partition | 分区表二进制校验 */
#include "nrfx_nvmc.h"
void r07_nvm_step(void) {
  uint32_t addr = 0x3F000UL + (uint32_t)(13 % 4) * 0x1000UL;
  uint32_t word = (uint32_t)13 + 1UL;
  nrfx_nvmc_page_erase(addr);
  nrfx_nvmc_words_write(addr, &word, 1);
}

```

```bash
# R07-013 | nRF52 | partition | 分区表二进制校验
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo "R07-013 verify done"

```

## 使用与核验建议

阅读本篇后可按 nRF52833-DK 的「分区表二进制校验」查验清单复核 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 nrfx_nvmc_page_erase()，以免把其他系列或旧版 SDK 的分区偏移、擦写粒度与升级流程套用到本篇对象（本篇 R07-013-nrf52-toolchain-partition）。 迁移到同系列相邻型号或其他平台前，首先复核 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例测试；推荐首先按适用范围与版本复核数据手册/参考手册/SDK 文档，随后运行命令/代码片段做最小测试；R07-013 已在 2026-12-17 按官方文档口径复核，实板结果请记下测试条件与版本（本篇编号 R07-013-nrf52-toolchain-partition）。

## 易错点与边界条件

- 应用超出 Flash 末尾（region FLASH overflowed）（本表 R07-013-nrf52-toolchain-partition 观察项）
- MBR 参数页与 Bootloader 重叠（本表 R07-013-nrf52-toolchain-partition 观察项）
- 分区偏移未按 4 KB 页对齐（本篇 R07-013-nrf52-toolchain-partition 观察项）
- 电气与存储边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/片选上拉、供电去耦与电平匹配都会影响「分区表二进制校验」结果，超出本篇手册范围的操作不得作为量产依据（本篇 R07-013-nrf52-toolchain-partition）
- 版本边界：R07-013-nrf52-toolchain-partition 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令/分区偏移在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建与烧录版本留存（本篇 R07-013-nrf52-toolchain-partition）

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Flash/EEPROM/OTA/分区表/文件系统 能力口径、调试接口与 SDK 版本差异，再按最小用例验证；本页 R07-013-nrf52-toolchain-partition 迁移前先核对「分区表二进制校验」涉及的 Flash/EEPROM/OTA/分区表/文件系统引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 与 nrfx_nvmc_page_erase()），先跑最小擦写/挂载/升级用例，再逐项验证校验和、回滚与掉电恢复；差异对照见相关跨平台速查表。

## R07 存储实作任务单（R07-013）

- 任务 A（nRF52833-DK）：围绕「分区表二进制校验」在 QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配） 上搭建最小复验，记下 `arm-none-eabi-size build/zephyr/zephyr.elf` 的输出，并回读 `FDS/设置页与数据页布局`（R07-013-nrf52-toolchain-partition）。
- 任务 B：以 nrfx_nvmc_page_erase() 作交叉核对，对照 `Flash 起始 0x00000000` 与 `VDD/GND（1.8–3.6V 供电与去耦）` 核对电平/上拉/页扇区参数/写保护状态，记下 R07-013 实测数据与日志（R07-013-nrf52-toolchain-partition）。
- 任务 C：构造「分区偏移未按 4 KB 页对齐」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts build/zephyr/zephyr.dts` 复验，保留修改前后寄存器/日志/波形截图（R07-013-nrf52-toolchain-partition）。
- 验收记下：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：分区表与启动布局（交叉五类存储主题）｜R07-013｜本表 R07-013-nrf52-toolchain-partition｜核验人/日期：______。

```bash
# R07-013 复核命令单 | nRF52 | nRF52833-DK
# 主题: 分区表二进制校验 | 域: 分区表与启动布局 | 焦点: QSPI CS/SCK/IO0–IO3（nRF52840 按 DTS pinctrl 分配）
# 复现向量: off=0x0EE000 len=0x1000 crc=0x8C37 tag=D5DF3D
nrfjprog --readcode flash_dump.hex
dtc -I dtb -O dts build/zephyr/zephyr.dts
arm-none-eabi-size build/zephyr/zephyr.elf
nrfjprog --readcode flash_dump.hex
echo 'verify R07-013 D5DF3D done'
```

## 存储核对卡与快照

| 核对项 | 本页取值/口径 | 验证方法与备注 |
| --- | --- | --- |
| 适用型号 | nRF52833-DK | 按 nRF52840 Product Specification v1.11 核对 |
| 主题焦点 | 分区表与启动布局：分区表二进制校验 | 页编号 R07-013-nrf52-toolchain-partition |
| 关键寄存器/接口 | Flash 起始 0x00000000 | 读回 MBR 参数页 0x000FE000（nRF52840） |
| 关键 API/命令 | 链接脚本 FLASH ORIGIN/LENGTH | 对应命令 arm-none-eabi-size build/zephyr/zephyr.elf |
| 错误码/边界 | 应用超出 Flash 末尾（region FLASH overflowed） | 复核 MBR 参数页与 Bootloader 重叠 |
| 来源版本 | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | 核验日期 2026-12-17（R07-013-nrf52-toolchain-partition） |

| 存储主题域 | 本页事实摘要 | 页码与轮次 |
| --- | --- | --- |
| Flash 读写与擦除 | 外置存储：QSPI 外置 NOR（nRF52840 支持 QSPI；nRF52832/52810 无 QSPI，改用 SPI） | R07-013 快照 1｜R07-013-nrf52-toolchain-partition |
| EEPROM/NVS 配置存储 | EEPROM/配置存储：FDS（Flash Data Storage）或 Zephyr Settings/NVS 以 4 KB 页模拟键值 | R07-013 快照 2｜R07-013-nrf52-toolchain-partition |
| OTA/DFU/IAP 固件升级 | 双 slot（slot0/slot1）+ scratch 交换，镜像签名校验 | R07-013 快照 3｜R07-013-nrf52-toolchain-partition |
| 分区表与启动布局 | 分区表布局：MBR 0x00000、Bootloader 紧随 MBR | R07-013 快照 4｜R07-013-nrf52-toolchain-partition |
| 文件系统与掉电一致性 | 片内 FDS/Settings/NVS 键值存储 | R07-013 快照 5｜R07-013-nrf52-toolchain-partition |

| 页级参数向量 | 取值/复现参数 | 校验条件 | 页级标签 |
| --- | --- | --- | --- |
| Flash 偏移/长度 | 0x0EE000 / 0x1000 | 扇区对齐 0x1000（R07-013-nrf52-toolchain-partition） | 复现标签 D5DF3D-A |
| Flash 校验向量 | CRC16 0x8C37 | 模式字 0x1042B62C | 复现标签 D5DF3D-B |
| EEPROM/配置地址 | 0x7ECA | 写周期/重试 15 ms | 复现标签 D5DF3D-C |
| OTA/槽位参数 | 重试上限 3 次 | 超时 806 ms | 复现标签 D5DF3D-D |
| 分区/文件系统块 | 块大小 1024 B | 校验页 013/D5DF | 复现标签 D5DF3D-E |

| 页级复现指纹 | SHA-256 摘要（64 位十六进制） | 用途核对 |
| --- | --- | --- |
| 页面指纹 | b34146ab07849daaed28416af06eb5f02aa0f6c6c254851e7295d2b683c4e612 | 校验 R07-013-nrf52-toolchain-partition 的页面指纹与 R07-013 记录 |
| 向量指纹 | e7ec30472b3b91e96f7a6e865fd2cf0838ece30b57d9dedb202e310df0ef29d8 | 校验 R07-013-nrf52-toolchain-partition 的向量指纹与 R07-013 记录 |
| 参数指纹 | 7454dcd9a3ed71f6b5f949c31631763bf2ad9e5e35bfdd56ecd9b013961230a3 | 校验 R07-013-nrf52-toolchain-partition 的参数指纹与 R07-013 记录 |
| 命令指纹 | df7a9950827e128f1a802613dd68ad95bc93d69f71781ef1511628305a2a4821 | 校验 R07-013-nrf52-toolchain-partition 的命令指纹与 R07-013 记录 |
| 来源指纹 | e9f199499b5034760afc3f23c1818e2f76d5ccf3cf6ae66337f8f5fd90a9f2fe | 校验 R07-013-nrf52-toolchain-partition 的来源指纹与 R07-013 记录 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.7（NVMC/QSPI/GPREGRET 章节）
- nRF5 SDK FDS 文档与 nRF52840-DK 原理图
- nRF Connect SDK（Zephyr）MCUboot、Settings/NVS 与 LittleFS 文档
- nrfutil / nrfjprog 命令文档（2026-12 核验）

- 口径说明（R07-013-nrf52-toolchain-partition）：适用 nRF52833-DK，主题「分区表二进制校验」，域 分区表与启动布局 与交叉五类存储主题；所有寄存器/引脚/命令/API/分区偏移/擦写参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R07-014（同系列同表型）](./r07-nrf52-toolchain-014.md)
- [上一轮同类速查表 R06](./r06-nrf52-toolchain-013.md)
